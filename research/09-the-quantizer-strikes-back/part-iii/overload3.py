"""Overload from actual Standard and Intense interpolation and a moving research PEQ."""
from runtime3 import *
from pathlib import Path
from scipy import signal
import os
def main():
    init_large()
    research=P.parent.parent
    compat=research/'arithmetic_vi'
    if not compat.exists():
        compat=next(research.rglob('common_vi.py')).parent
    sys.path.insert(0,str(compat))
    import common_vi as vi
    from external import eq
    x=np.tile([.99,.99,-.99,-.99],2048)
    rows=[]
    for profile in ['Standard','Intense']:
        z=vi.render(x,profile,16,'outside')
        for moving in [False,True]:
            source=np.ascontiguousarray(np.stack([z,-.25*z],axis=1))
            if moving:
                # Part I caches the exact moving PEQ. Keep the scratch library source in its own directory.
                eq()(ptr(source),len(source),768000)
            # Add a gain release in the middle with long unclipped history afterward.
            source[len(source)//2:]*=.2
            for name,fs,b,s in policies(True):
                if fs!=768000 or name not in ('deep','lowgain','bounded18n32'):continue
                for pad in [0,3.1]:
                    xx=source*10**(-pad/20);q=Quant(s,b,4,seed=421); y,_=q.process(xx)
                    twin=xx.copy();twin[:,0]=0
                    yc,_=Quant(s,b,4,seed=421).process(twin)
                    rr=sum(residual(np.clip(xx,-1,1-2.**(1-b)),y,b));mid=len(rr)//2
                    fir=signal.firwin(8193,20000,fs=fs,window=('kaiser',39))
                    filt=signal.oaconvolve(rr[:,0],fir,mode='same')
                    rows.append(dict(profile=profile,moving=moving,policy=name,bits=b,pad_db=pad,frames=len(xx),incoming_peak=max(abs(xx).flat),
                        clips=q.stats()[0],faults=q.stats()[1],right_changed=int(sum(yc[:,1]!=y[:,1])),
                        beyond_clip_ref_peak=max(abs(rr).flat),peak_projected_around_release=max(abs(filt[mid-4096:mid+4096])),
                        after_release_stationary=measure(xx[mid:],y[mid:],fs,b)['audible']))
    save('intersample-overload.csv',rows)
if __name__=='__main__':main()
