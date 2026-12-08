"""Measured native outputs, prior MPFR attribution and off-grid timing estimators."""
from families import *
from reference import lab
from functools import lru_cache
fn=ct.CDLL(str(T/'kernel.so')).run
fn.argtypes=[ct.c_int,ct.c_int,A,A,A,ct.c_int];fn.restype=None
@lru_cache(None)
def data(k,b,a,f):return subsets(design(k,b,a),f)
def render(x,k,b,a,f):
    n=len(x);hist=x[(np.arange(k+n)-k//2)%n];st=np.stack([hist,-hist],axis=1)
    y=np.empty((n*f,2));fn(f,k,st,lanes(data(k,b,a,f)[4],f),y,n)
    assert np.array_equal(x.view('u8'),y[::f,0].view('u8')) and np.array_equal(y[:,0],-y[:,1])
    return y[:,0].copy()
@lru_cache(None)
def folds(k,b,a,f,L):
    h,q,hi,lo,c=data(k,b,a,f);delta=(hi-h)+lo
    out=[]
    for u,v in [(h,q),(np.zeros_like(h),delta)]:
        raw=np.zeros(16*k+1);tail=raw.copy();raw[::16//f]=u;tail[::16//f]=v
        folded=np.empty((16,L,4));lab.folded(k,L,raw,tail,folded);out.append(folded)
    return out
def attribution(y,h,l,k,b,a,f,L):
    full=np.zeros_like(h);full[::16//f]=y;x=h[::16].copy();xl=l[::16].copy()
    ix=np.arange(len(y),dtype=np.int32)[::max(1,len(y)//192)]
    # Vary the polyphase branch; a pure stride of f would only measure copied inputs.
    ix=np.unique(np.minimum(ix+np.arange(len(ix))%f,len(y)-1)).astype(np.int32)
    i16=np.ascontiguousarray(ix*(16//f),dtype=np.int32)
    raw,delta=folds(k,b,a,f,L);v=np.empty((len(ix),4));p=v.copy()
    lab.attribute(k,L,raw,x,xl,h,l,full,len(ix),i16,v)
    lab.attribute(k,L,delta,x,np.zeros_like(x),h,l,full,len(ix),i16,p)
    pack=-p[:,1];total=(full[i16]-h[i16])-l[i16]
    stages=[v[:,0],v[:,1],v[:,2],pack,v[:,3]-pack,total]
    assert np.max(abs(sum(stages[:-1])-total))<max(1e-28,2e-14*max(abs(total)))
    return dict(zip(('finite','coefficient','input','packing','arithmetic','total'),stages))
def run():
    rows=[];parts=[];dith=[];checks=[]
    for label,cut,k,b,a in profiles():
        for f in FACTORS:
            x=np.array([0.,-0.,1.,-1.,2**-1022,-2**-1022]);render(x,k,b,a,f)
        shapes=[('asymmetric',20000),('pair',5000),('background',5000),('edge-rich',21500),('edge-burst',21500),('edge-burst',23500)]
        # Include the last occupied line just inside each proposed preserved band.
        for _,fraction,*_ in profiles():
            item=('edge-rich',int(24000*fraction//500)*500)
            if item not in shapes:shapes.append(item)
        for shape,bw in shapes:
            s=lab.Signal(shape,bw);features=s.features()
            for off in sorted(set(range(0,256,16))|{7,44,255}):
                h,l=s.grid(16*s.L,off);x=h[::16].copy()
                for f in FACTORS:
                    y=render(x,k,b,a,f);ideal=h[::16//f];low=l[::16//f]
                    e=(y-ideal)-low;r=lab.Residual(e,s.L)
                    vals=lab.temporal(s,features,off,r)
                    info=dict(profile=label,factor=f,shape=shape,band_hz=bw,shift256=off,within_own=int(bw<=24000*cut))
                    rows.append(dict(**info,peak=max(abs(e)),rms=np.sqrt(np.mean(e*e)),derivative=max(abs(fft.irfft(fft.rfft(e)*1j*r.w)))*48000,peak_input_frames=vals['peak_s']*48000,**vals))
                    if off==44:
                        for stage,v in attribution(y,h,l,k,b,a,f,s.L).items():
                            parts.append(dict(**info,stage=stage,points=len(v),peak=max(abs(v)),rms=np.sqrt(np.mean(v*v))))
                        base=render(x,4096,36.,0.,f)
                        for seed in (31,733):
                            rng=np.random.default_rng(seed);noise=rng.random(len(y))-rng.random(len(y))
                            code=lambda z:np.clip(np.floor(z*(2**23)+noise+.5),-2**23,2**23-1).astype('i4')
                            cy=code(y);ci=code(ideal)
                            dith.append(dict(**info,seed=seed,samples=len(y),different_vs_ideal=np.count_nonzero(cy!=ci),different_vs_base=np.count_nonzero(cy!=code(base)),quant_rms=np.sqrt(np.mean(((cy/2**23-ideal)-low)**2))))
        table('transients',rows);table('attribution',parts);table('dither',dith)
if __name__=='__main__':run()
