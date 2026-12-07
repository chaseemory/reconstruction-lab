"""Actual FP64 native renders, MPFR stage attribution, and shared-dither comparisons."""
from finalists import *
import lab
import ctypes as ct
from functools import lru_cache
from scipy import fft
from itertools import product
from collections import defaultdict
low=ct.CDLL(str(T/'low.so')).contour_low
low.argtypes=[ct.c_size_t,ct.c_size_t,lab.F,lab.F,lab.F];low.restype=None
high=ct.CDLL(str(T/'high.so')).contour_high
high.argtypes=[ct.c_int,lab.F,lab.F,lab.F,ct.c_int];high.restype=None
quant=ct.CDLL(str(lab.CACHE/'quant.so')).quant24
quant.argtypes=[lab.F,lab.I,ct.c_size_t,ct.c_size_t,ct.c_size_t];quant.restype=None
def codes(y,skip):
    z=np.empty(len(y),np.int32);quant(np.ascontiguousarray(y),z,len(y),0,skip);return z
@lru_cache(None)
def panel(f,b,mode):
    compact=np.fromfile(T/(name(f,b)+'-'+mode+'.packed'),'<f8').reshape(K//2,f-1)
    if f==4:return compact
    if f==2:
        z=np.zeros((K//2,3));z[:,-1]=compact[:,-1];return z
    z=np.zeros((K//2,f));z[:,:f//2-1]=compact[:,:-1:2]/2
    z[:,f//2:-1]=compact[:,1:-1:2]/2;z[:,f//2-1]=compact[:,-1];return z
def render(f,b,mode,x):
    n=len(x);history=x[(np.arange(K+n)-K//2)%n]
    stereo=np.stack([history,-history],axis=1);y=np.empty((n*f,2))
    if f<=4:low(f,n,stereo,panel(f,b,mode),y)
    else:high(f,stereo,panel(f,b,mode),y,n)
    assert np.all(y[:,0]==-y[:,1]);y=y[:,0].copy()
    assert np.array_equal(y[::f].view('u8'),x.view('u8'))
    return y
@lru_cache(None)
def folds(f,b,L,mode):
    h=np.zeros(16*K+1);t=h.copy()
    if mode=='raw':
        h[::16//f]=taps(b,f);t[::16//f]=taps(b,f,True)
    else:t[::16//f]=np.load(T/(name(f,b)+'-'+mode+'-delta.npy'))
    folded=np.empty((16,L,4));lab.folded(K,L,h,t,folded);return folded
def attribution(f,b,mode,h,l,y,ix):
    L=len(h)//16;xh=h[::16].copy();xl=l[::16].copy();iy=np.zeros_like(h);iy[::16//f]=y
    indices=np.ascontiguousarray(ix*(16//f),np.int32);v=np.empty((len(ix),4))
    lab.attribute(K,L,folds(f,b,L,'raw'),xh,xl,h,l,iy,len(ix),indices,v)
    z=np.zeros_like(xh);pack=np.empty_like(v)
    lab.attribute(K,L,folds(f,b,L,mode),xh,z,h,l,iy,len(ix),indices,pack)
    packing=-pack[:,1];total=(y[ix]-h[indices])-l[indices]
    stages=[v[:,0],v[:,1],v[:,2],packing,v[:,3]-packing,total]
    assert max(abs(sum(stages[:-1])-total))<max(5e-29,5e-15*max(abs(total)))
    return stages
def main():
    sel=candidates();runs=[];attr=[];dith=[]
    for shape,bw,offsets in [('asymmetric',23500,range(0,256,8)),('pair',5000,[0,8,16,44,128]),('background',5000,[0,16,44]),('edge-rich',23500,[0,44,128]),('edge-burst',23900,range(0,256,16)),('edge-burst',23990,[0,44,64,128])]:
        s=lab.Signal(shape,bw);feat=s.features()
        for off in sorted(set(offsets)|{44}):
            h,l=s.grid(16*s.L,off);x=h[::16].copy()
            for f,choices in sel.items():
                hs,ls=h[::16//f],l[::16//f];base=render(f,36,'direct',x)
                proposal=render(f,choices['deploy'],'rounded',x)
                if bw<=23500 and off==44:
                    if f==16:assert np.array_equal(base,lab.render(K,x,'neon'))
                    # The old 16x kernel shares all phase lanes with the compact layouts.
                    other=lab.render(K,x,'neon')[::16//f];assert np.array_equal(base,other)
                for b in sorted(set(choices.values())):
                  for mode in ['direct','rounded'] if f!=2 else ['direct']:
                    y=render(f,b,mode,x);e=(y-hs)-ls;r=lab.Residual(e,s.L)
                    t=lab.temporal(s,feat,off,r);ident=dict(factor=f,beta=b,mode=mode,shape=shape,bw=bw,shift=off)
                    runs.append(dict(**ident,peak=max(abs(e)),rms=np.sqrt(np.mean(e**2)),max_delta_vs_36_direct=max(abs(y-base)),max_delta_vs_proposal=max(abs(y-proposal)),derivative_grid=max(abs(fft.irfft(fft.rfft(e)*1j*r.w)))*48000,**t))
                    if off==44:
                        indices=np.arange(len(y),dtype=int) if s.L==96 else np.arange(len(y)//2-32,len(y)//2+48)
                        parts=attribution(f,b,mode,h,l,y,indices)
                        for label,v in zip(['finite','coefficient','input','packing','arithmetic','total'],parts):
                            attr.append(dict(**ident,stage=label,points=len(indices),peak=max(abs(v)),rms=np.sqrt(np.mean(v*v))))
                        for skip in [0,31,733,10007]:
                            code=codes(y,skip);ref=codes(base,skip)
                            dith.append(dict(**ident,skip=skip,samples=len(y),different_codes_vs_36_direct=np.count_nonzero(code!=ref),different_codes_vs_proposal=np.count_nonzero(code!=codes(proposal,skip)),different_codes_vs_ideal=np.count_nonzero(code!=codes(hs,skip)),quant_rms=np.sqrt(np.mean(((code/2**23-hs)-ls)**2))))
        print(shape,bw,flush=True)
    keys=list(dict.fromkeys(k for r in runs for k in r))
    table('transients',[{k:r.get(k,'') for k in keys} for r in runs]);table('attribution',attr);table('dither',dith)
if __name__=='__main__':main()
