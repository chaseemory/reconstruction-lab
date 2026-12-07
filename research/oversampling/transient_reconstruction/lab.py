"""Independent Fourier synthesis, periodic direct FIR rendering and reference metrics."""
import ctypes as ct
import math
from functools import lru_cache
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy import optimize

from setup import D,CACHE,KS
mp.mp.dps=80
lib=ct.CDLL(str(CACHE/'native.so'))
F=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
I=np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS')
def bind(name,args,result=None):
    fn=getattr(lib,name);fn.argtypes=args;fn.restype=result;return fn
ci=ct.c_int
synth=bind('synth',[ci,ci,ci,ci,I,F,F,F])
folded=bind('folded',[ci,ci,F,F,F])
attribute=bind('attribute',[ci,ci,F,F,F,F,F,F,ci,I,F])
lines=bind('lines',[ci,ci,F,F])
loadbank=bind('load_bank',[ct.c_char_p,F],ct.c_void_p)
renderbank=bind('render_bank',[ct.c_void_p,ci,F,F,ci])
SR=48000; OS=16
SHAPES=['pulse','fejer','asymmetric','multitone','pair','quiet','background','percussion','edge-rich']
BANDS=[5000,10000,15000,20000,22000,23500]
def limbs(x):
    v=float(x);return [v,float(x-mp.mpf(v))]
class Signal:
    def __init__(self,shape,band):
        self.name=shape; self.band=band
        if shape=='edge-burst':
            fs=[band-j*500 for j in range(7)]
            # Exact requested upper line, equal phase at the center.
            self.L=SR//math.gcd(SR,math.gcd(*fs))
            raw={f*self.L//SR:mp.mpf(v) for f,v in zip(fs,[11,8,6,4,3,2,1])}
        else:
            self.L=96;n=band//500;assert n*500==band
            raw={}
            for j in range(n+1):
                u=mp.mpf(j)/n
                taper=(1+mp.cos(mp.pi*u))/2+mp.mpf('.035')
                phase=mp.mpf(0)
                if shape=='fejer': a=1 if j==0 else 2*(1-mp.mpf(j)/(n+1))
                elif shape=='asymmetric':a=taper;phase=mp.mpf('2.3')*u*u
                elif shape=='multitone':a=1 if j in {1,n//3,n//2,n-2,n} else 0
                elif shape=='pair':a=taper*(mp.expj(2*mp.pi*j/self.L*mp.mpf('1.0')*SR/band)+mp.mpf('.82')*mp.expj(-2*mp.pi*j/self.L*mp.mpf('1.0')*SR/band))
                elif shape=='background':a=taper+(mp.mpf('0.17')*n*mp.expj(mp.mpf('1.1')) if j==3 else 0)
                elif shape=='percussion':
                    a=(mp.exp(-((u-mp.mpf('.38'))/mp.mpf('.19'))**2)+mp.mpf('.45')*mp.exp(-((u-mp.mpf('.86'))/mp.mpf('.13'))**2))
                    phase=mp.mpf('3.1')*u**2-mp.mpf('1.8')*u
                elif shape=='edge-rich':a=taper+(n*mp.mpf('.65') if j==n else 0)
                else:a=taper
                if j==0 and shape!='fejer':a=0
                if a:raw[j]=a*mp.expj(phase)
        scale=mp.mpf('.00008') if shape=='quiet' else mp.mpf('.8')
        norm=sum(abs(a) for a in raw.values())
        self.bins=np.array(list(raw),np.int32)
        self.mp_c=[a*scale/norm*(-1)**int(j) for j,a in raw.items()]
        self.c=np.array([complex(a) for a in self.mp_c])
        self.parts=np.array([limbs(mp.re(a))+limbs(mp.im(a)) for a in self.mp_c])
        self.omega=2*np.pi*self.bins/self.L
        self.omp=[2*mp.pi*int(b)/self.L for b in self.bins]
        assert int(max(self.bins))*SR==band*self.L
    def grid(self,size,off):
        h=np.empty(size);l=np.empty(size)
        synth(self.L,size,off,len(self.bins),self.bins,self.parts,h,l)
        return h,l
    def mval(self,t,order=0):
        return mp.re(sum(c*(1j*w)**order*mp.expj(w*t) for c,w in zip(self.mp_c,self.omp)))
    def val(self,t,order=0):
        return float(np.real(np.sum(self.c*(1j*self.omega)**order*np.exp(1j*self.omega*t))))
    def features(self):
        # Find reference features in the main lobe, then refine the anchors at 80 digits.
        center=self.L/2;span=SR/self.band
        grid=center+np.linspace(-3*span,3*span,481)
        def roots(order,level=0):
            values=np.array([self.val(t,order)-level for t in grid])
            hits=[]
            for i in np.flatnonzero((values[:-1]<0)!=(values[1:]<0)):
                t=optimize.brentq(lambda t:self.val(t,order)-level,grid[i],grid[i+1],xtol=1e-14)
                if not hits or abs(hits[-1]-t)>1e-7:hits.append(t)
            return hits
        peaks=[t for t in roots(1) if self.val(t,2)<0]
        if self.name=='pair':peak=min(peaks,key=lambda t:abs(t-(center-span)))
        else:peak=min(peaks,key=lambda t:abs(t-center)) if self.name=='edge-burst' else max(peaks,key=lambda t:self.val(t))
        def refine(t,m,target=0):
            return mp.findroot(lambda z:self.mval(z,m)-target,mp.mpf(t),df=lambda z:self.mval(z,m+1),solver='newton',tol=mp.mpf('1e-65'),verify=False)
        peak_mp=refine(peak,1); amp=self.mval(peak_mp)
        feats={'peak':(peak_mp,1,0.)}
        if self.name=='pair':
            after=[t for t in peaks if t>peak+.7*span]
            if after:feats['peak2']=(refine(max(after,key=lambda t:self.val(t)),1),1,0.)
        for frac in [0.,.1,.5,.9]:
            if self.name=='fejer' and frac==0:continue
            target=mp.mpf(str(frac))*amp
            rs=roots(0,float(target))
            for side,opts in [('rise',[t for t in rs if t<peak-1e-5 and self.val(t,1)>0]),('fall',[t for t in rs if t>peak+1e-5 and self.val(t,1)<0])]:
                if opts:
                    t=max(opts) if side=='rise' else min(opts)
                    if abs(t-peak)<2*span:feats[side+str(int(100*frac))]=(refine(t,0,target),0,frac)
        sl=[t for t in roots(2) if t<peak and peak-t<span and self.val(t,3)<0]
        if sl:feats['slope']=(refine(max(sl,key=lambda t:self.val(t,1)),2),2,0.)
        return feats
@lru_cache(None)
def bank(k):
    prefix=CACHE/f'k{k}'
    h=np.fromfile(prefix.with_suffix('.f64'),'<f8');tail=np.fromfile(prefix.with_suffix('.tail'),'<f8')
    assert len(h)==16*k+1 and np.array_equal(h,h[::-1])
    ptr=loadbank(str(prefix.with_suffix('.bank')).encode(),h)
    return h,tail,ptr
@lru_cache(None)
def folding(k,L):
    h,t,_=bank(k);f=np.empty((16,L,4));folded(k,L,h,t,f);return f
def render(k,x,kernel):
    L=len(x);return run_history(k,x[(np.arange(k+L)-k//2)%L],L,kernel)
def run_history(k,history,L,kernel):
    # Distinct, exactly sign-related lanes; the left lane is the published trace.
    stereo=np.stack([history,-history],axis=1);y=np.empty((16*L,2))
    renderbank(bank(k)[2],int(kernel=='neon'),stereo,y,L)
    assert np.array_equal(y[::16,0].view('u8'),stereo[k//2:k//2+L,0].view('u8'))
    assert np.isfinite(y).all() and np.all(y[:,0]==-y[:,1])
    return y[:,0].copy()

class Residual:
    def __init__(self,e,L):
        self.L=L;self.z=np.fft.rfft(e)/len(e);self.z[1:-1]*=2
        self.w=2*np.pi*np.arange(len(self.z))/L
        self.norm=[float(np.dot(abs(self.z),self.w**m)) for m in range(4)]
    def anchored(self,t):
        return self.z*np.exp(1j*self.w*t)
def temporal(s,features,off,res):
    """Certified local root gates; solve for the displacement, never subtract two nearby times."""
    data={};peak_delta=0.; timing={}
    for key,(anchor,m,frac) in features.items():
        t=float(anchor); w=s.omega
        a=s.c*np.exp(1j*w*t)
        z=res.anchored(t+off/256)
        power=(1j*w)**m;zr=z*(1j*res.w)**m
        slope=float(np.real(np.sum(a*power*1j*w)))
        high=float(np.dot(abs(s.c),w**(m+2)))
        radius=min(.18*SR/s.band,abs(slope)/(2*max(high,1e-300)))
        lower=abs(slope)-radius*high
        target=frac*peak_delta if frac else 0.
        initial=float(np.real(zr.sum()))-target
        gate=lower>res.norm[m+1] and res.norm[m]+abs(target)<radius*lower
        bound=(res.norm[m]+abs(target))/max(lower,1e-300)
        d=0.
        if gate:
            for _ in range(12):
                err=float(np.real(np.sum(a*power*np.expm1(1j*w*d))+np.sum(zr*np.exp(1j*res.w*d))))-target
                deriv=float(np.real(np.sum(a*power*1j*w*np.exp(1j*w*d))+np.sum(zr*1j*res.w*np.exp(1j*res.w*d))))
                step=err/deriv;d-=step
                if abs(step)<max(1e-35,abs(d)*1e-13):break
            if abs(d)>radius:gate=False
        if not gate:d=np.nan
        if key=='peak':
            peak_delta=float(np.real(np.sum(a*np.expm1(1j*w*d))+np.sum(z*np.exp(1j*res.w*d)))) if gate else np.nan
            data['peak_amplitude_error']=peak_delta
        if key=='slope' and gate:
            data['max_rising_slope_error_per_s']=SR*float(np.real(np.sum(a*1j*w*np.expm1(1j*w*d))+np.sum(z*1j*res.w*np.exp(1j*res.w*d))))
        timing[key]=d
        data[key+'_s']=d/SR
        if key in ('rise0','peak'):
            data[key+'_linear_s']=-initial/slope/SR
            data[key+'_bound_s']=bound/SR if gate else np.nan
    for key,hi,lo in [('fwhm','fall50','rise50'),('rise_time','rise90','rise10'),('decay_time','fall10','fall90'),('pair_separation','peak2','peak')]:
        data[key+'_s']=(timing.get(hi,np.nan)-timing.get(lo,np.nan))/SR
    return data
