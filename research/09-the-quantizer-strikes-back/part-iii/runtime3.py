from stability import *
from measure import stimulus,measure,residual,psd,bands
from native import Quant as HistoricalQuant, ptr
import ctypes as ct
import subprocess
import tempfile
import time
from functools import lru_cache
T=tempfile.gettempdir()
class Quant(HistoricalQuant):
    def __init__(self,s,*args,**kwargs):
        # The native ABI takes a raw address. Keep its contiguous owner live during create.
        self.coefficients=np.ascontiguousarray(s,dtype=float)
        super().__init__(self.coefficients,*args,**kwargs)

@lru_cache(None)
def wide():
    so=T+'/quantizer-iii-extended.so'
    subprocess.run(['c++','-O3','-std=c++17','-ffp-contract=off','-shared','-fPIC',str(P/'extended.cpp'),'-o',so],check=True)
    lib=ct.CDLL(so)
    lib.extended.argtypes=[ct.c_void_p,ct.c_int,*[ct.c_void_p]*4,ct.c_int,ct.c_int,ct.c_uint64,ct.c_int]
    return lib
def extended(s,x,b,seed,mode,low=None):
    scaled=np.ldexp(x,b-1);base=np.rint(scaled);frac=scaled-base
    if low is None:low=np.zeros_like(frac)
    return encoded(s,base,frac,low,b,seed,mode)
def encoded(s,base,frac,low,b,seed,mode):
    base,frac,low=[np.ascontiguousarray(v,dtype=float) for v in (base,frac,low)]
    y=np.empty(base.shape,'i4');s=np.ascontiguousarray(s)
    rc=wide().extended(ptr(s),len(s),ptr(base),ptr(frac),ptr(low),ptr(y),len(base),b,seed,mode)
    return y,rc
def candidates():
    yield from policies(False)
    for r in json.loads((P/'shelves.json').read_text())+json.loads((P/'bounded.json').read_text()):
        for b in (24,32):yield r['policy'],r['fs'],b,np.array(r['sos'])
def init_large():
    # Exactly the chapter kernel, with a larger static bound for high-order experiments.
    import native, os
    from pathlib import Path
    import tempfile
    root=Path(tempfile.mkdtemp(prefix='ix3-kernel-'))
    (root/'kernel.cpp').write_text((P.parent/'kernel.cpp').read_text().replace('max_sections = 16','max_sections = 96'))
    native.D=root;native.W=root
def main():
    init_large(); rows=[]; downstream=[];inject=[]
    for name,fs,b,s in candidates():
        if not len(s):continue
        for method in ['original','balanced','reverse']:
            a=ordering(s,method,fs)
            x=stimulus('multitone',2**17,fs,b)
            for seed in [17,31,97]:
                modes=['split']+(['sum','last2','double-double'] if name.startswith(('shelf','bounded')) and method=='original' and seed==17 else [])
                for mode in modes:
                    st=time.thread_time()
                    if mode=='split':
                        q=Quant(a,b,4,seed=seed); y,_=q.process(x);resets=q.stats()[0]
                    else:y,resets=extended(a,x,b,seed,{'sum':1,'last2':2,'double-double':0}[mode])
                    cpu=time.thread_time()-st
                    h,l=residual(x,y,b); f,p=psd(h,l,fs)
                    rows.append(dict(policy=name,fs=fs,bits=b,ordering=method,mode=mode,seed=seed,
                        resets=resets,cpu_seconds=cpu,frames=len(x),**bands(f,p),peak_abs=max(abs(h).max(axis=0))))
                    if method=='original' and mode=='split' and seed==17:
                        for tag,e in [('shaped',h+l),('unshaped',sum(residual(x,Quant([],b,seed=seed).process(x)[0],b)))]:
                            for cutoff in [40000,80000,120000]:
                                for order in [2,4]:
                                    fc=1/(1+(f/cutoff)**(2*order))
                                    ff,pp=psd(e,np.zeros_like(e),fs)
                                    downstream.append(dict(policy=name,fs=fs,bits=b,tag=tag,cutoff=cutoff,order=order,
                                        total_dbfs=10*np.log10(sum(pp*fc)*f[1])))
                            # f(x)=x+.001x^2+.0001x^3; algebraically cancel baseline.
                            for part,v in [('signal_noise',(.002*x+.0003*x*x)*e),('noise_noise',(.001+.0003*x)*e**2+.0001*e**3)]:
                                ff,pp=psd(v,np.zeros_like(v),fs)
                                inject.append(dict(policy=name,fs=fs,bits=b,tag=tag,part=part,**bands(ff,pp)))
        print(name,fs,b,flush=True)
        save('arithmetic.csv',rows);save('downstream-linear.csv',downstream);save('downstream-imd.csv',inject)
if __name__=='__main__':main()
