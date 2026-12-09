"""Residual-domain Fourier observations and geometry-anchored feature correspondence."""
from functools import lru_cache
import numpy as np
from scipy import fft, optimize
from fixtures import transfer, projected

LABELS=('peak','minimum','rise0','fall0','slope','peak2')
WAVE=('rms','relative','peak','mean','abs50','abs95','abs99','M0','M2','M4','pre_peak','post_peak','pre_energy','post_energy','pre_far','pre_near','post_near','post_far','cross')
TIME=('shift_s','linear_s','conditioning','reference_frame','radius_frames','status','roots','newton_error_frames')
def geometry(s,view,fs):
    p=projected(s,view,fs)
    if p is None:return None,[]
    # Use the historical exact roots and pick a corresponding neighboring trough.
    if p.name=='tone':
        span=p.L/int(p.bins[0]); phase=np.angle(p.c[0])
        crest=(-phase/(2*np.pi)*span) % span
        crest+=round((p.L/2-crest)/span)*span
        feat={'peak':(crest,1,0),'rise0':(crest-span/4,0,0),'fall0':(crest+span/4,0,0),'slope':(crest-span/4,2,0)}
    else:
        feat=p.features()
    peak=float(feat['peak'][0]);span=48000/p.band
    from scipy.optimize import brentq
    t=peak+np.linspace(.0001,2*span,161)
    v=np.array([p.val(k,1) for k in t]);hits=np.flatnonzero((v[:-1]<0)&(v[1:]>=0))
    if len(hits):
        a=hits[0];feat['minimum']=(brentq(lambda z:p.val(z,1),t[a],t[a+1]),1,0)
    anchors=[]
    for j,name in enumerate(LABELS):
        if name not in feat:continue
        root,m,_=feat[name];anchor=float(root)
        ac=p.c*np.exp(1j*p.omega*anchor)*(1j*p.omega)**m
        den=np.real(ac@(1j*p.omega));bound=np.sum(abs(ac)*p.omega**2)
        rad=min(.18*span,abs(den)/(2*max(1e-300,bound)))
        if rad>0:anchors.append((j,anchor % p.L,m,ac,den,rad))
    return p,anchors

def series(x):
    z=fft.rfft(x,axis=-1)/x.shape[-1];z[...,1:-1]*=2
    return z
def real_series(z,n):return fft.irfft(z*n*np.r_[1,np.full(z.shape[-1]-2,.5),1],n=n,axis=-1)
def jets_periodic(z,w,location,m):
    # Nyquist has one real cosine, including between samples.
    phase=np.exp(1j*w*location)*(1j*w)**m
    return np.stack([np.real(z@(phase*(1j*w)**j)) for j in range(5)],axis=1)
@lru_cache(None)
def interpolation_weights(u,m):
    # Exact Taylor interpolation of a local degree-19 polynomial on integer sample nodes.
    from math import factorial
    nodes=np.arange(-9,11);result=[]
    for i in nodes:
        other=nodes[nodes!=i]
        poly=np.polynomial.polynomial.polyfromroots(other-u)/np.prod((i-other).astype(float))
        result.append(poly[m]*factorial(m)*16**m)
    return np.array(result)
def actual_delta(d,ac,si,rv):
    return np.real(ac@np.expm1(1j*si*d))+rv(d)
def shifts(z,w,xc,pr,anchors,off,fs,interior=False,origin=0):
    count=len(z);out=np.full((count,len(LABELS),len(TIME)),np.nan)
    out[:,:,5]=3 # reference missing in this projection
    if pr is None:return out
    for k,t,m,ac,den,r in anchors:
        loc=t+off/256
        if interior:
            idx=int(np.floor(loc*16));u=loc*16-idx
            around=xc[:,origin+idx+np.arange(-9,11)]
            jets=np.column_stack([around@interpolation_weights(u,m+j) for j in range(4)])
        else:jets=jets_periodic(z,w,loc,m)
        a=pr.omega
        lin=-jets[:,0]/den
        # Gate on global residual bounds for Fourier records. For interior smooth
        # records use the same Fourier bound on the entire extended projection.
        norms=abs(z)@np.column_stack([w**m,w**(m+1)])
        unamb=(norms[:,0]<.5*r*abs(den))&(norms[:,1]<.5*abs(den))
        # Taylor evaluation of the residual near the exact reference root. Switch
        # to the original Fourier series for displacements large on the output lattice.
        delta=lin.copy();active=unamb&(abs(lin)*max(w)<.002)
        for _ in range(3):
            d=delta[active]
            if not len(d):break
            v=np.real(np.expm1(1j*d[:,None]*a)@ac)
            dv=np.real(np.exp(1j*d[:,None]*a)@(ac*1j*a))
            j=jets[active]
            val=v+j[:,0]+d*(j[:,1]+d*(j[:,2]/2+d*j[:,3]/6))
            delta[active]-=val/(dv+j[:,1]+d*(j[:,2]+d*j[:,3]/2))
        status=np.zeros(count);roots=np.ones(count)
        rem=abs(z)@(w**(m+4))*abs(delta)**4/(24*max(.5*abs(den),1e-300))
        for row in np.flatnonzero(~active):
            phase=np.exp(1j*w*(loc+origin/16))*(1j*w)**m
            zz=z[row]*phase
            def fun(d):return actual_delta(d,ac,a,lambda y:np.real(zz@np.exp(1j*w*y)))
            # Reference-defined isolating interval. Retain all crossings including opposite orientation.
            # When a uniqueness bound fails, certify sign-changing and root-free subintervals by derivative bounds.
            rr=[];unresolved=False;visited=0
            second=np.sum(abs(ac)*a*a)+np.sum(abs(zz)*w*w)
            def isolate(left,right,fl,fr,depth):
                nonlocal unresolved,visited
                visited+=1
                if visited>256:
                    unresolved=True
                    return
                mid=(left+right)/2;half=(right-left)/2
                slope=np.real((ac*1j*a)@np.exp(1j*a*mid)+(zz*1j*w)@np.exp(1j*w*mid))
                if abs(slope)>second*half:
                    if (fl<0)!=(fr<0):rr.append(optimize.brentq(fun,left,right,xtol=1e-30,rtol=1e-15))
                    return
                fm=fun(mid)
                if abs(fm)>abs(slope)*half+second*half**2/2:return
                if depth>=22:unresolved=True;return
                isolate(left,mid,fl,fm,depth+1);isolate(mid,right,fm,fr,depth+1)
            isolate(-r,r,fun(-r),fun(r),0);roots[row]=len(rr)
            if len(rr)==1 and not unresolved:
                slope=np.real((ac*1j*a)@np.exp(1j*a*rr[0])+(zz*1j*w)@np.exp(1j*w*rr[0]))
                if slope*den>0:delta[row]=rr[0];rem[row]=np.nan
                else:delta[row]=np.nan;status[row]=5
            else:delta[row]=np.nan;status[row]=4 if unresolved else (2 if rr else 1)
        out[:,k]=np.column_stack([delta/(fs/16),lin/(fs/16),np.full(count,den),np.full(count,loc),np.full(count,r),status,roots,rem])
    return out
def waves(x,z,w,fs,reference_rms,split,cross):
    n=x.shape[-1];rw=np.ones(z.shape[-1])*.5;rw[0]=1
    # For the continuous real Nyquist cosine, its contribution is half its squared amplitude.
    power=abs(z)**2*rw;moment=power@np.column_stack([(w*fs/16)**(2*j) for j in range(3)])
    ax=abs(x);rms=np.sqrt(np.mean(x*x,axis=1));q=np.quantile(ax,[.5,.95,.99],axis=1)
    split=max(2,min(n-2,split));pre=x[:,:split];post=x[:,split:]
    regions=(pre[:,:max(1,split-64)],pre[:,-64:],post[:,:64],post[:,min(64,len(post[0])-1):])
    return np.column_stack((rms,rms/reference_rms if reference_rms else np.full(len(x),np.nan),ax.max(1),x.mean(1),*q,moment,*[abs(v).max(1) for v in (pre,post)],*[np.sum(v*v,axis=1)/fs for v in (pre,post)],*[np.sqrt((v*v).mean(1)) for v in regions],cross))
