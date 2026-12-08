"""Separate representation experiment. Round dense coefficients first, then round mirrored sums."""
from common_vi import *
import verify
def main():
    k,b,cut=PROFILES['Standard'];raw,master,tail=tr.design(k,b)
    alternate=master.copy().reshape(-1,16);idx=np.arange(k//2)*16
    for p in range(1,8):
        u,v=raw[idx+16-p],raw[idx+p]
        alternate[:,p-1]=(u+v)*.5;alternate[:,p+7]=(u-v)*.5
    alternate=alternate.ravel()
    ds=(raw,alternate,tail)
    old=verify.design;verify.design=lambda *args:ds
    try:rows=verify.audit(k,b,0.,cut,330,64)
    finally:verify.design=old
    for r in rows:
        f=r['factor'];h,_,_,_,c=tr.subsets(ds,f)
        assert np.array_equal(h,raw[::16//f]) and np.array_equal(h,h[::-1]) and h[f*k//2]==1 and np.count_nonzero(h[::f])==1
        r['changed_packed_words']=int(np.count_nonzero(c!=tr.subsets((raw,master,tail),f)[4]))
    save('alternate-packed-bounds.csv',rows)
    probes=[]
    for sh,hz,off in [('background',5000,160),('asymmetric',20000,160),('edge-rich',23500,44),('pair',5000,48)]:
        s=lab.Signal(sh,hz);hi,lo=s.grid(16*s.L,off);x=hi[::16].copy()
        history=x[(np.arange(s.L+k)-k//2)%s.L];st=np.stack([history,-history],axis=1)
        for label,src in [('direct',(raw,master,tail)),('rounded-dense',ds)]:
            y=np.empty((16*s.L,2));native()(0,16,k,st,tr.lanes(tr.subsets(src,16)[4],16),y,s.L)
            assert np.array_equal(y[::16,0].view('u8'),x.view('u8'))
            e=(y[:,0]-hi)-lo
            probes.append(dict(shape=sh,hz=hz,off=off,packing=label,rms=np.sqrt(np.mean(e*e)),**lab.temporal(s,s.features(),off,lab.Residual(e,s.L))))
    save('alternate-packed-probes.csv',probes)
if __name__=='__main__':main()
