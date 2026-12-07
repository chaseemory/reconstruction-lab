"""Cross-check overlap-save results and full-track limiter against independent stream paths."""
import json,math,os,subprocess,sys,tempfile
from pathlib import Path
import numpy as np
from survey import HERE,PREVIOUS,PADS
from limiter import limiter_reduction
def main(renderer,packed):
    rng=np.random.default_rng(671)
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for rate in [44100,48000]:
            x=rng.normal(0,.74,(4*12288+137,2))
            x[1000:1250,0]=1.;x[-1]=[-1.,1.]
            for factor,mode in [(4,'full'),(2,'full2')]:
                measured=json.loads(subprocess.run([renderer,mode,str(rate),PREVIOUS/'coefficients/L4-N16385-B36.f64'],input=x.tobytes(),capture_output=True,check=True).stdout)
                for row in measured:
                    name=row['profile']
                    eq=subprocess.run([renderer,name,str(rate)],input=x.tobytes(),capture_output=True,check=True)
                    (tmp/'in').write_bytes(eq.stdout)
                    subprocess.run([packed,'stream',PREVIOUS/('coefficients/L2-N8193-B36.f64' if factor==2 else 'coefficients/L4-N16385-B36.f64'),str(factor),('s4' if factor==2 else 'sd4'),tmp/'in','7,1,32,13,5',tmp/'out'],env=dict(os.environ,CONTOUR_PQ=str(PREVIOUS/'coefficients/L4-N16385-B36.pq2')),check=True)
                    y=np.fromfile(tmp/'out','<f8').reshape(-1,2)
                    peak=abs(y).max(axis=1)
                    dif=abs(float(max(peak))-row['peak'])
                    assert len(y)==row['sink_frames'] and dif<2e-14
                    for n,pad in enumerate(PADS):
                        mask=abs(y)>(1+1e-12)*10**(pad/20)
                        mask_frames=np.any(mask,axis=1)
                        edges=np.diff(np.r_[False,mask_frames,False].astype(int))
                        lengths=np.where(edges==-1)[0]-np.where(edges==1)[0]
                        assert row['levels'][n]==dict(frames=int(mask_frames.sum()),samples=int(mask.sum()),runs=int(len(lengths)),longest=int(max(lengths,default=0)))
                    reduction=limiter_reduction(peak,factor*rate); gain=10**(-reduction/20)
                    stats=row['limiter']; energy=(y*y).sum(axis=1); delta=1-gain
                    assert stats['reduced']==sum(reduction>.1) and stats['over']==0
                    assert abs(stats['peak']-max(peak*gain))<2e-14
                    assert np.allclose([stats['input_energy'],stats['delta_cross'],stats['delta_energy']], [sum(energy),energy@delta,energy@(delta*delta)],rtol=2e-12,atol=1e-14)
                    rows.append(dict(rate=rate,factor=factor,profile=name,source_frames=len(x),sink_peak_difference=dif,checked_pads=4,limiter_duty_frames=stats['reduced']))
    (HERE/'verification.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main(*sys.argv[1:])
