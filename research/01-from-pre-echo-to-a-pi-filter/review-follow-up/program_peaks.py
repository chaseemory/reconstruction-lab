"""Native-rate, stereo 4x peak survey. Archive numerical results only."""
import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import numpy as np
from scipy.signal import oaconvolve

D = Path(__file__).resolve().parent

def main(folder, binary=None):
    checks=[]
    files = sorted(p for p in Path(folder).rglob('*') if p.suffix.lower() in ('.m4a','.mp3','.flac','.wav','.aif','.aiff'))
    h = np.fromfile(D/'coefficients/L4-N16385-B36.f64','<f8')
    with (D/'program-peaks.csv').open('w',buffering=1) as f:
        w = csv.writer(f)
        w.writerow(['id','codec','rate','start_seconds','frames','source_peak','sink_peak','source_over_frames','sink_over_frames','new_over_source_intervals'])
        for i,p in enumerate(files,1):
            probe = json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_name,sample_rate,channels,duration','-of','json',p]))['streams'][0]
            rate=int(probe['sample_rate'])
            if rate not in (44100,48000) or int(probe['channels']) != 2: continue
            k = (len(h)-1)//4
            start = max(0.,float(probe['duration'])/3- k/rate)
            raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(start),'-i',p,'-map','0:a:0','-t',str(10+2*k/rate),'-f','f64le','-'])
            x = np.frombuffer(raw,'<f8').reshape(-1,2)
            first=k; end=min(first+10*rate,len(x)-k)
            if end <= first: continue
            src=x[first:end]
            exact_over=np.max(abs(src),axis=1)>1
            any_over=np.zeros(len(src),bool)
            sink_over=0
            peak=0.
            actual=None
            if binary and (i in (1,40,90) or probe['codec_name']=='mp3'):
                with tempfile.TemporaryDirectory() as tmp:
                    tmp=Path(tmp)
                    x.tofile(tmp/'input')
                    subprocess.run([binary,'stream',D/'coefficients/L4-N16385-B36.f64','4','s4',tmp/'input',
                                    '32',tmp/'output'],check=True)
                    output=np.fromfile(tmp/'output','<f8').reshape(-1,2)
                actual=output[4*(first+k//2):4*(end+k//2)]
                max_diff=0.
            for phase in range(4):
                out=src if phase==0 else oaconvolve(x,h[phase::4,None],axes=0)[first+k//2:end+k//2]
                # Very small FFT roundoff is immaterial to the survey.
                if actual is not None:
                    max_diff=max(max_diff,float(np.max(abs(out-actual[phase::4]))))
                maxima=np.max(abs(out),axis=1)
                over=maxima>1+1e-12
                sink_over+=np.count_nonzero(over)
                any_over|=over
                peak=max(peak,np.max(maxima))
            if actual is not None:
                assert max_diff < 2e-14 and np.count_nonzero(np.max(abs(actual),axis=1)>1+1e-12)==sink_over
                checks.append(dict(id=i,max_abs_stream_difference=max_diff,over_frames=int(sink_over)))
            w.writerow([i,probe['codec_name'],rate,round(start+k/rate,3),len(src),float(np.max(abs(src))),peak,
                        np.count_nonzero(exact_over),sink_over,np.count_nonzero(any_over & ~exact_over)])
    if binary: (D/'program-peaks-verified.json').write_text(json.dumps(checks,indent=2)+'\n')
if __name__=='__main__': main(*sys.argv[1:])
