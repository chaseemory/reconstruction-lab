"""Check the maximum full-track peak in every profile with the actual 4x kernel."""
import json,os,sys,subprocess,tempfile
from pathlib import Path
import numpy as np
from survey import HERE,PREVIOUS,PROFILES,PADS

def main(src,renderer,packed):
    rows=[json.loads(l) for l in (HERE/'full.jsonl').open()]
    assert len(rows)==455
    cases=[max((r for r in rows if r['profile']==p),key=lambda r:r['peak']) for p in PROFILES]
    if not any(r['rate']==48000 for r in cases):
        cases.append(max((r for r in rows if r['rate']==48000 and r['profile']=='flat'),key=lambda r:r['peak']))
    results=[]
    for r in cases:
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp)
            with (Path(src)/f"{r['id']:03d}.raw").open('rb') as inp,(tmp/'eq').open('wb') as out:
                subprocess.run([renderer,r['profile'],str(r['rate'])],stdin=inp,stdout=out,stderr=subprocess.PIPE,check=True)
            subprocess.run([packed,'stream',PREVIOUS/'coefficients/L4-N16385-B36.f64','4','sd4',tmp/'eq','32',tmp/'out'],check=True,
                           env=dict(os.environ,CONTOUR_PQ=str(PREVIOUS/'coefficients/L4-N16385-B36.pq2')))
            y=np.memmap(tmp/'out',mode='r',dtype='<f8').reshape(-1,2)
            assert len(y)==r['sink_frames']
            top=0.;counts=np.zeros(4,dtype='int64')
            for j in range(0,len(y),100000):
                m=abs(y[j:j+100000]).max(axis=1); top=max(top,float(max(m)))
                counts+=[np.count_nonzero(m>(1+1e-12)*10**(p/20)) for p in PADS]
            assert abs(top-r['peak'])<2e-14 and counts.tolist()==[v['frames'] for v in r['levels']]
            results.append(dict(id=r['id'],profile=r['profile'],rate=r['rate'],peak_delta=abs(top-r['peak']),over_frames=counts.tolist()))
            del y
    (HERE/'worst-tracks-verified.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__': main(*sys.argv[1:])
