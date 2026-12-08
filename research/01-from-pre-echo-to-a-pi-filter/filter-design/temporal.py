"""Probe the delay-aligned baseband and image residuals using an MPFR transfer grid."""
import json
import numpy as np
from scipy import fft,signal,optimize
from validate import lib,ctypes,ev,P,ROOT
from sweep import prototype,spectrum,DB
arr=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
grid=lib.error_grid
grid.argtypes=[arr,ctypes.c_size_t,ctypes.c_size_t,ctypes.c_int,arr]
grid.restype=ctypes.c_int
db=lambda v:20*np.log10(max(v,1e-300))
def matched():
    l=2; edge=.22; hi=.28
    def peaks(h):
        r=spectrum(h,l,65536); f=np.arange(len(r))/65536
        return np.max(abs(r[f<=edge]-1)),np.max(abs(r[f>=hi]))
    designs=[]
    for remez_n in (85,141):
        eq=l*signal.remez(remez_n,[0,edge,hi,.5],[1,0],fs=1,grid_density=64)
        ep,es=peaks(eq)
        best=None
        for n in range(remez_n-8,remez_n+77,4):
            # Choose the window attaining the same ripple and image spec.
            def obj(beta):
                pe,se=peaks(prototype(np.kaiser(n,beta),l))
                return max(abs(np.log(pe/ep)),abs(np.log(se/es)))
            scan=np.arange(5,17,.25); j=np.argmin([obj(b) for b in scan])
            result=optimize.minimize_scalar(obj,bounds=(scan[j]-.25,scan[j]+.25),method='bounded')
            if best is None or result.fun<best[0]:best=(result.fun,n,result.x)
        _,n,beta=best
        designs.extend([(f'remez-{remez_n}',eq,l,edge),(f'kaiser-{n}-{beta:.8f}',prototype(np.kaiser(n,beta),l),l,edge),
                        (f'equal-length-{remez_n}',prototype(np.kaiser(remez_n,beta),l),l,edge)])
    return designs
def run():
    rows=[]
    designs=matched()
    for v in json.loads((P/'manifest.json').read_text()):
        h=np.fromfile(P/(v['name']+'.f64'),'<f8')
        designs.append((v['name'],h,v['l'],.5/v['l']-(11.5 if v['beta']>=33 else 10.25)/(len(h)-1)))
    alternate = np.fromfile(P/'L4-N16385-B36.f64','<f8')
    designs.append(('L4-N16385-B36',alternate,4,.125-11.5/16384))
    for name,h,l,edge in designs:
        size=1<<max(14,(len(h)*4-1).bit_length())
        er=np.empty(size//2+1)
        assert grid(h,len(h),size,l,er)
        ny=size//(2*l); f=np.arange(len(er))/size
        for k in (0,int(edge*size),ny+4,size//2):
            assert abs(er[k]-ev(h,len(h),l,f[k],int(k<=ny)))<2e-24
        # Scale the probe in seconds at input rate 48 kHz. At output its first
        # deep sidelobes occur around 20 kHz. Project it when testing passband alone.
        fs=48000*l
        m=round(.00027*fs)|1
        pulse=signal.windows.chebwin(m,140)
        x=spectrum(pulse,1,size)
        for stimulus in ('cheb140-pass','cheb140-full','flat-pass','lowpass-transient'):
            X=x.copy() if 'cheb' in stimulus else np.ones(len(er))
            X[f>(.5/l if stimulus.endswith('full') else edge)]=0
            if stimulus=='lowpass-transient':X*=np.exp(-(f/(.12/l))**2)
            X[ny]=0 # Limit at Nyquist has a phase-dependent degeneracy.
            ideal=fft.irfft(X);scale=max(abs(ideal))
            X/=scale;ideal/=scale
            base=X*er
            bins=np.arange(len(er))
            folded=abs((bins+ny)%(2*ny)-ny)
            residual=base.copy()
            residual[ny+1:]=X[folded[ny+1:]]*er[ny+1:]
            def metrics(R):
                t=fft.fftshift(fft.irfft(R));lag=np.abs(np.arange(size)-size//2)
                outer=lag>m//2
                if not np.any(t):return {}
                peak=np.argmax(np.where(outer,abs(t),0)); power=t*t
                energy=np.cumsum(np.bincount(lag,weights=power))
                return dict(outer_db=db(abs(t[peak])),lag_ms=lag[peak]*1000/fs,
                            pre_db=db(max(abs(t[:size//2-m//2]))),post_db=db(max(abs(t[size//2+m//2+1:]))),
                            relative_energy_db=db(np.linalg.norm(t)/np.linalg.norm(ideal)),
                            energy50_ms=float(np.searchsorted(energy,energy[-1]*.5)*1000/fs),
                            energy95_ms=float(np.searchsorted(energy,energy[-1]*.95)*1000/fs))
            rows.append(dict(name=name,n=len(h),l=l,stimulus=stimulus,fs=fs,size=size,
                             ripple_db=DB*max(abs(er[f<=edge])),stop_db=db(max(abs(er[f>=(1/l-edge)]))),
                             baseband=metrics(base),all_images=metrics(residual)))
        (ROOT/'temporal.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':run()
