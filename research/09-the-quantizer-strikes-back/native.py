from design import *
import os,subprocess,ctypes as ct,hashlib
W=Path(os.getenv('IX_TMP','/tmp/quantizer-ix'));W.mkdir(exist_ok=True,parents=True)
P=ct.c_void_p;I=ct.c_int
def ptr(x):return x.ctypes.data if x is not None else None
@functools.cache
def lib():
    out=W/'kernel.so'
    subprocess.run(['clang++','-O3','-std=c++17','-ffp-contract=off','-mcpu=native','-shared','-fPIC',D/'kernel.cpp','-o',out],check=True)
    l=ct.CDLL(str(out));l.create.argtypes=[P,I,I,I,I,ct.c_uint64,ct.c_double];l.create.restype=P
    l.run.argtypes=[P,P,P,I,P];l.stats.argtypes=[P,P];l.destroy.argtypes=[P];l.reset.argtypes=[P]
    l.state_bytes.restype=ct.c_size_t
    return l
class Quant:
    def __init__(self,s,b,mode=0,q=48,seed=12345,amp=1.):
        self.lib=lib();self.p=self.lib.create(ptr(np.ascontiguousarray(s,dtype=float)),len(s),b,mode,q,seed,amp)
        assert self.p
    def process(self,x,trace=False):
        x=np.ascontiguousarray(x,dtype=float);assert x.ndim==2 and x.shape[1]==2
        y=np.empty(x.shape,'i4');t=np.zeros((*x.shape,3)) if trace else None
        self.lib.run(self.p,ptr(x),ptr(y),len(x),ptr(t));return y,t
    def stats(self):
        a=np.zeros(4);self.lib.stats(self.p,ptr(a));return a
    def __del__(self):
        if getattr(self,'p',None):self.lib.destroy(self.p)
def getchoices():return json.loads((D/'selected.json').read_text())
def residual(x,y,b):
    # Center the input exactly at a nearby integer. Error-free TwoSum returns
    # the exact dyadic delivered residual as two binary64 limbs.
    scaled=np.ldexp(x,b-1);base=np.rint(scaled);a=y-base;t=base-scaled
    hi=a+t;z=hi-a;lo=(a-(hi-z))+(t-z)
    return np.ldexp(hi,1-b),np.ldexp(lo,1-b)
if __name__=='__main__':print(lib().state_bytes())
