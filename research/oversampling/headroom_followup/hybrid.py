"""Screen a 2 dB pad followed by the same limiter on all tracks that still cross."""
from pathlib import Path
import json,sys,tempfile,subprocess,os,math
import numpy as np
from survey import HERE,PREVIOUS

def main(src,renderer,packed):
    rows=[json.loads(l) for l in (HERE/'full.jsonl').open()]
    assert len(rows)==455
    results=[]
    for r in rows:
        if not r['levels'][2]['frames']: continue
        rate=4*r['rate'];block=round(rate*.001);pad=10**(-2/20)
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp)
            with (Path(src)/f"{r['id']:03d}.raw").open('rb') as i,(tmp/'eq').open('wb') as o:
                subprocess.run([renderer,r['profile'],str(r['rate'])],stdin=i,stdout=o,stderr=subprocess.PIPE,check=True)
            subprocess.run([packed,'stream',PREVIOUS/'coefficients/L4-N16385-B36.f64','4','sd4',tmp/'eq','32',tmp/'out'],check=True,env=dict(os.environ,CONTOUR_PQ=str(PREVIOUS/'coefficients/L4-N16385-B36.pq2')))
            y=np.memmap(tmp/'out','<f8','r').reshape(-1,2)
            n=len(y); assert n==r['sink_frames']
            starts=np.arange(0,n,block);lengths=np.minimum(block,n-starts)
            caps=np.empty(len(starts))
            for b in range(0,len(starts),4096):
                z=pad*np.max(abs(y[b*block:min(n,(b+4096)*block)]),axis=1)
                caps[b:b+4096]=np.maximum.reduceat(z,np.arange(0,len(z),block))
            assert abs(float(caps.max())-r['peak']*pad)<2e-14
            cap_db=20*np.log10(np.maximum(1,caps))
            edges=np.maximum(np.r_[cap_db[0],cap_db],np.r_[cap_db,cap_db[-1]])
            for j,sz in enumerate(lengths):
                edges[j+1]=max(edges[j+1],edges[j]-20*sz/rate)
            active=np.flatnonzero(np.maximum(edges[1:],edges[:-1])>0)
            reduced=0; peak_out=float(caps[cap_db==0].max(initial=0))
            for j in active:
                sz=lengths[j]
                gr=edges[j]+(edges[j+1]-edges[j])*np.arange(sz)/sz
                reduced+=int(sum(gr>.1))
                peak=np.max(abs(y[starts[j]:starts[j]+sz]),axis=1)
                peak_out=max(peak_out,float(max(peak*pad*10**(-gr/20))))
            assert peak_out<=1+1e-12
            results.append(dict(id=r['id'],profile=r['profile'],rate=rate,reduced_frames=reduced,max_dynamic_gr_db=float(edges.max()),over_output=0))
            del y
    (HERE/'hybrid-2db.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__': main(*sys.argv[1:])
