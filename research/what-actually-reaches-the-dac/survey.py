"""Render the anonymous original excerpts and run the full-track fixed-pad survey."""
import argparse
import csv
import json
import os
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
PREVIOUS=HERE.parent/'01-from-pre-echo-to-a-pi-filter/review-follow-up'
PROFILES=('flat','tonal','corrective','corrective_eq','mild_cut')
PADS=(0,1,2,3)
def catalog(folder):
    original={int(r['id']):r for r in csv.DictReader((PREVIOUS/'program-peaks.csv').open())}
    files=sorted(p for p in folder.rglob('*') if p.suffix.lower() in ('.m4a','.mp3','.flac','.wav','.aif','.aiff'))
    assert len(files)==len(original)==91
    return [(i,p,original[i]) for i,p in enumerate(files,1)]

def run_track(item,args):
    i,p,old=item
    rate=int(old['rate'])
    source=args.temp/'source'/f'{i:03d}.raw'
    if args.action=='excerpts':
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',p,'-map','0:a:0','-f','f64le',source],check=True)
        meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=sample_rate,channels,duration,codec_name','-of','json',p]))['streams'][0]
        assert int(meta['channels'])==2 and int(meta['sample_rate'])==rate and meta['codec_name']==old['codec']
        src=np.memmap(source,mode='r',dtype='<f8').reshape(-1,2)
        center=round(float(meta['duration'])*rate/3)
        # A full second of real preceding audio settles the EQ, in addition to the FIR history.
        begin=max(0,center-rate-4096)
        end=min(len(src),center+10*rate+4096)
        segment=src[begin:end]
        assert end>=center+10*rate
        rows=[]
        with tempfile.TemporaryDirectory(dir=args.temp) as t:
            t=Path(t)
            for name in PROFILES:
                result=subprocess.run([args.renderer,name,str(rate)],input=segment.tobytes(),capture_output=True,check=True)
                y=np.frombuffer(result.stdout,'<f8').reshape(-1,2)
                if name=='flat': assert np.array_equal(y,segment)
                y.tofile(t/'in')
                subprocess.run([args.packed,'stream',PREVIOUS/'coefficients/L4-N16385-B36.f64','4','sd4',t/'in','32',t/'out'],check=True,
                        env=dict(os.environ,CONTOUR_PQ=str(PREVIOUS/'coefficients/L4-N16385-B36.pq2')))
                delay_in=2048
                start=4*(center-begin+delay_in)
                v=np.memmap(t/'out',mode='r',dtype='<f8').reshape(-1,2)[start:start+40*rate]
                dst=args.temp/name/f'{i:03d}.npy'
                with dst.with_suffix('.partial').open('wb') as f:np.save(f,v)
                dst.with_suffix('.partial').replace(dst)
                maxes=np.max(abs(v),axis=1)
                rows.append(dict(id=i,profile=name,rate=rate,preamp_db=float(result.stderr),source_frames=len(src),
                            start_frame=center,excerpt_frames=len(v),peak=float(max(maxes)),
                            **{f'over_{pad}':int(np.count_nonzero(maxes>10**(pad/20)*(1+1e-12))) for pad in PADS}))
                del v
        return rows
    with source.open('rb') as f:
        proc=subprocess.run([args.renderer,args.action,str(rate),PREVIOUS/'coefficients/L4-N16385-B36.f64'],stdin=f,capture_output=True,check=True)
    rows=json.loads(proc.stdout)
    return [dict(id=i,rate=rate,**row) for row in rows]

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('action',choices=('excerpts','full','full2'))
    ap.add_argument('folder',type=Path)
    ap.add_argument('temp',type=Path)
    ap.add_argument('renderer',type=Path)
    ap.add_argument('--packed',type=Path)
    ap.add_argument('--output',type=Path)
    ap.add_argument('--jobs',type=int,default=3)
    args=ap.parse_args()
    for sub in (*PROFILES,'source'): (args.temp/sub).mkdir(parents=True,exist_ok=True)
    files=catalog(args.folder)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool, (args.output or HERE/(args.action+'.jsonl')).open('w',buffering=1) as output:
        for rows in pool.map(lambda row:run_track(row,args),files):
            for row in rows:output.write(json.dumps(row)+'\n')
