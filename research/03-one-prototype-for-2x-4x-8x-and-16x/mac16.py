"""Retest the original 16× Accelerate backend and shared native phase samples."""
from transients import *
def main():
    selection=candidates()[16];rows=[];shared=[]
    for b in sorted(set(selection.values())):
        hbank=taps(b,16);ptr=lab.loadbank(str(T/(stem(b)+'.pack')).encode(),hbank)
        for shape,bw in [('asymmetric',23500),('pair',5000),('edge-burst',23900),('edge-burst',23990)]:
            s=lab.Signal(shape,bw);feat=s.features();h,l=s.grid(16*s.L,44);x=h[::16].copy()
            history=x[(np.arange(K+len(x))-K//2)%len(x)];stereo=np.stack([history,-history],axis=1)
            y=np.empty((len(h),2));lab.renderbank(ptr,0,stereo,y,s.L);y=y[:,0].copy()
            assert np.array_equal(y[::16].view('u8'),x.view('u8'))
            e=(y-h)-l;ix=np.arange(len(h),dtype=np.int32) if s.L==96 else np.arange(len(h)//2-32,len(h)//2+48,dtype=np.int32)
            a=np.empty((len(ix),4))
            lab.attribute(K,s.L,folds(16,b,s.L,'raw'),x,l[::16].copy(),h,l,y,len(ix),ix,a)
            t=lab.temporal(s,feat,44,lab.Residual(e,s.L))
            rows.append(dict(beta=b,shape=shape,bw=bw,peak=max(abs(e)),rms=np.sqrt(np.mean(e*e)),peak_s=t['peak_s'],oracle_points=len(ix),arithmetic_peak=max(abs(a[:,3]))))
            if b in (36,selection['deploy']):
                mode='direct' if b==36 else 'rounded';sixteen=render(16,b,mode,x)
                for f in F:
                    v=render(f,b,mode,x)
                    count=np.count_nonzero(sixteen[::16//f].view('u8')!=v.view('u8'))
                    assert count==0
                    shared.append(dict(beta=b,packing=mode,shape=shape,bw=bw,factor=f,samples=len(v),different_bits=count))
    table('accelerate16',rows);table('shared-runtime-phases',shared)
if __name__=='__main__':main()
