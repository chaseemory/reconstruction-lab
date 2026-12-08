from banks import *
import ctypes as ct
P=ct.c_void_p;I=ct.c_int
def build_native():
    subprocess.run(['clang++','-O3','-std=c++17','-ffp-contract=off','-mcpu=apple-m1','-dynamiclib',D/'native.cpp','-framework','Accelerate','-I/opt/homebrew/include','-o',T/'build-kernels.so'],check=True)
    (T/'build-kernels.so').replace(T/'kernels.so')
@lru_cache(1)
def lib():
    a=ct.CDLL(str(T/'kernels.so'));a.new_work.restype=P;a.free_work.argtypes=[P]
    a.digits.argtypes=[P]+[I]*10+[P]*4
    a.scalar.argtypes=[I]*6+[P]*3;a.floating.argtypes=[I]*3+[P]*3
    a.intphase.argtypes=[I]*8+[P]*3;a.ddvector.argtypes=a.floating.argtypes
    return a
def ptr(a):return a.ctypes.data if a is not None else None
RADIX=19
def limbs(a,bits,radix=RADIX):
    n=(bits+radix-1)//radix
    out=np.empty(a.shape+(n,),float);v=a.copy();base=1<<radix
    for j in range(n-1):
        d=(v+base//2)%base-base//2;out[...,j]=d;v=(v-d)>>radix
    out[...,-1]=v
    assert np.max(abs(out))<=base//2
    return out
def dd(a):
    hi=np.ldexp(np.asarray(a,float),-S);nums=np.array([int(x.as_integer_ratio()[0])<<(S-(x.as_integer_ratio()[1].bit_length()-1)) if x else 0 for x in hi.flat],object).reshape(a.shape)
    return np.stack([hi,np.ldexp(np.asarray(a-nums,float),-S)],axis=-1)
def undd(y):
    def dy(v):
        n,d=float(v).as_integer_ratio();return rn(n,d.bit_length()-1-S)
    return np.array([dy(a)+dy(b) for a,b in y.reshape(-1,2)],object).reshape(y.shape[:-1])
def panels(k,b,f,form,bits):
    h=coeff(k,b,f,form,bits);p=np.zeros((k//2,f),object)
    for j in range(k//2):
        for t in range(1,f//2+1):
            l=h[j*f+t];r=h[(j+1)*f-t];p[j,2*t-2]=(l+r)//2;p[j,2*t-1]=(r-l)//2
    return h,p
@lru_cache(64)
def cpanel(k,b,f,method,cb):
    h,p=panels(k,b,f,'dd' if method in ('dd','ddv') else 'fixed',53 if method in ('dd','ddv') else cb)
    if method in ('dd','ddv'):return dd(p)
    if method=='intphase':
        a=h[:-1].reshape(k,f).copy();a[:,0]=0
        return np.ascontiguousarray(limbs(a>>(S-cb+1),cb,25).transpose(2,0,1),dtype='i4')
    if method=='scalar':return np.asarray(p>>(S-cb+1),dtype=np.int64)
    if method.startswith('fast'):
        radix=21 if k>3500 else 22
        a=limbs(h[:-1].reshape(k,f)[:,1:]>>(S-cb+1),cb,radix).copy(order='C')
        # All magnitude sums below 2^53. Every FMA partial is integral and exact,
        # including a reordered reduction and every partial sum within the panel.
        assert np.max(abs(a).sum(axis=0))*2**(radix-1)<=2**53
        return a
    return limbs(h[:-1].reshape(k,f)[:,1:]>>(S-cb+1),cb).copy(order='C')
class Native:
    def __init__(self,k,b,f,method,xb,cb,ob,x):
        self.k,self.f,self.method,self.xb,self.cb,self.ob=k,f,method,xb,cb,ob
        self.c=cpanel(k,b,f,method,cb)
        z=x if x.ndim==2 else np.stack([x,-x],axis=1)
        self.x=dd(z) if method in ('dd','ddv') else np.asarray(z>>(S-xb+1),'i8') if method=='scalar' else limbs(z>>(S-xb+1),xb)
        self.radix=21 if k>3500 else 22
        if method.startswith('fast'):self.x=limbs(z>>(S-xb+1),xb,self.radix)
        if method=='intphase':self.x=np.asarray(limbs(z>>(S-xb+1),xb,25),'i4')
        self.work=lib().new_work()
    def __del__(self):
        if hasattr(self,'work'):lib().free_work(self.work)
    def run(self,n,x=None,out=None,exact=None):
        x=self.x if x is None else x
        if out is None:out=np.empty((n*self.f,2,2),float if self.method in ('dd','ddv') else 'u8')
        if self.method in ('dd','ddv'):(lib().floating if self.method=='dd' else lib().ddvector)(self.k,self.f,n,ptr(x),ptr(self.c),ptr(out))
        elif self.method=='intphase':lib().intphase(self.k,self.f,n,x.shape[-1],self.c.shape[0],self.xb,self.cb,self.ob,ptr(x),ptr(self.c),ptr(out))
        elif self.method=='scalar':lib().scalar(self.k,self.f,n,self.xb,self.cb,self.ob,ptr(x),ptr(self.c),ptr(out))
        else:lib().digits(self.work,{'gemm':0,'neon':1,'tile':2,'fast':2,'fastB':3,'fastC':4,'fastA':5}[self.method],self.k,self.f,n,x.shape[-1],self.c.shape[-1],self.radix if self.method.startswith('fast') else RADIX,self.xb,self.cb,self.ob,ptr(x),ptr(self.c),ptr(out),ptr(exact))
        return out
def integers(words):
    a=words.astype(object)
    a[...,-1]=words[...,-1].view('i8').astype(object)
    return sum(a[...,i]<<(64*i) for i in range(a.shape[-1]))
if __name__=='__main__':build_native()
