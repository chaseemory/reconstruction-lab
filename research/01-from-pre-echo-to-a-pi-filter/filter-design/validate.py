"""Validate candidate series. Input frequency is in cycles per output sample."""
from pathlib import Path
import ctypes,json,math,os
import numpy as np
from scipy import fft,optimize,signal
from sweep import ROOT,spectrum,prototype,DB
P=ROOT/'coefficients'
lib=ctypes.CDLL(os.environ.get('CONTOUR_RESPONSE_LIB', '/tmp/contour-os-response.so'))
ev=lib.error_at
ev.argtypes=[np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS'),ctypes.c_size_t,ctypes.c_int,ctypes.c_double,ctypes.c_int]
ev.restype=ctypes.c_double
def run(row):
    n,l=row['n'],row['l']
    h=np.fromfile(P/(row['name']+'.f64'),'<f8')
    tail=np.fromfile(P/(row['name']+'.tail'),'<f8')
    assert np.array_equal(h,h[::-1]) and np.array_equal(h[::l],np.eye(1,len(h[::l]),n//(2*l))[0])
    # At the rounding floor even a good FP64 FFT cannot rank extrema.
    # Evaluate signed residuals before the passband subtraction loses bits.
    deep = row['beta'] >= 33
    size=(64 if deep else 256)*(n-1)
    if deep:
        from temporal import grid
        error=np.empty(size//2+1)
        assert grid(h,n,size,l,error)
    else:
        error=spectrum(h,l,size)
        error[:size//(2*l)+1]-=1
    f=np.arange(len(error))/size
    ny=.5/l
    width=(11.5 if deep else 10.25)/(n-1)
    low,high=ny-width,ny+width
    def evalat(z,t):return ev(h,n,l,float(z),t)
    def peaks(mask,t):
        idx=np.flatnonzero(mask)
        exact=[]
        for sign in (-1,1):
            v=sign*error[idx]
            local=signal.find_peaks(v)[0]
            for j in local[np.argsort(v[local])[-8:]]:
                k=idx[j]
                # Refinement over a full lobe because ties in binary64 screening can shift peaks.
                radius=5 if deep else 60
                first=max(idx[0],k-radius);last=min(idx[-1],k+radius)
                while not mask[first]: first+=1
                while not mask[last]: last-=1
                a=f[first];b=f[last]
                res=optimize.minimize_scalar(lambda z:-sign*evalat(z,t),bounds=(a,b),method='bounded',
                                             options={'xatol':1e-15})
                exact.append((res.x,evalat(res.x,t)))
        exact.extend((f[k],evalat(f[k],t)) for k in (idx[0],idx[-1]))
        return sorted(exact,key=lambda p:p[1])
    pb=peaks(f<=low,1)
    sb=peaks(f>=high,0)
    nearimage=np.abs((f+ny)%(1/l)-ny)<=low
    im=peaks((f>=high)&nearimage,0)
    pa=max([pb[0],pb[-1]],key=lambda p:abs(p[1]))
    st=max([sb[0],sb[-1]],key=lambda p:abs(p[1]))
    # All images of an analytic input tone f0 at f0+j/L, folded for real even H.
    transition=[]
    for rel in (0,.1,.25,.5,.75,.9,.99,1):
        freq=low+rel*width
        gains=[evalat(abs((freq+j/l+.5)%1-.5),0) for j in range(l)]
        desired=evalat(freq,1)
        transition.append(dict(t=rel,desired_gain=gains[0],images=gains[1:],residual=math.hypot(desired,*gains[1:])))
    fp64=prototype(np.kaiser(n,row['beta']),l)
    return dict(**row,pass_edge=low,stop_edge=high,pass_extremum=pa,stop_extremum=st,
                ripple_db=abs(DB*np.log1p(pa[1])),pp_db=DB*(np.log1p(pb[-1][1])-np.log1p(pb[0][1])),
                attenuation_db=-20*np.log10(abs(st[1])),pb_image_db=20*np.log10(max(abs(im[0][1]),abs(im[-1][1]))),
                math_pass_at_rounded_extremum=pa[1]+ev(tail,n,l,pa[0],0),
                math_stop_at_rounded_extremum=st[1]+ev(tail,n,l,st[0],0),
                plain_generation_l1_response_bound=float(abs(h-fp64).sum()/l),
                stop_avg_power=float(np.mean(error[f>=high]**2)),transition=transition)
if __name__=='__main__':
    rows=[]
    for row in json.loads((P/'manifest.json').read_text()):
        rows.append(run(row))
        (ROOT/'verified.json').write_text(json.dumps(rows,indent=2)+'\n')
