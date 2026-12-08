"""Native renderers, signal-independent alignment and periodic common lattice."""
import csv, functools, hashlib, json, os, subprocess, sys
from pathlib import Path
from dataclasses import dataclass
import numpy as np
from scipy import signal, fft, optimize
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'07-beyond-binary64'))
import common7 as ref
from dither import lattice
from metrics import spectral
W=Path(os.environ.get('VIII_TMP','/tmp/ordinary-db'));W.mkdir(exist_ok=True,parents=True)
def save(file,rows):
    rows=list(rows)
    with (D/file).open('w') as io:
        w=csv.DictWriter(io,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def read(file):
    with (D/file).open() as io:return list(csv.DictReader(io))
def db(a):
    with np.errstate(divide='ignore'):return 20*np.log10(np.abs(a))
def rms(a):return np.sqrt(np.mean(np.abs(a)**2))
@dataclass
class Filter:
    name:str
    f:int
    h:np.ndarray
    delay:float  # native output samples
    pb:float
    sb:float
    source:str
def fir(n,cut,beta):return signal.firwin(n,cut,fs=8,window=('kaiser',beta))*8
def minimum(h):return signal.minimum_phase(h,half=False,n_fft=1<<19)
def sox(x,fs,f):
    x=np.asarray(x,dtype='<f8')
    assert x.ndim==1 and max(abs(x))<1
    arg=['sox','-D','-R','-t','f64','-L','-r',str(fs),'-c','1','-','-t','f64','-L','-r',str(fs*f),'-c','1','-','rate','-v','-L','-b','95',str(fs*f)]
    run=subprocess.run(arg,input=x.tobytes(),capture_output=True,check=True)
    if b'clip' in run.stderr.lower():raise ArithmeticError(run.stderr)
    y=np.frombuffer(run.stdout,'<f8');assert len(y)==f*len(x)
    return y
@functools.lru_cache(1)
def banks():
    models=[]
    def add(name,h,pb,sb,source,linear=True):
        d=(len(h)-1)/2 if linear else np.dot(h,np.arange(len(h)))/sum(h)
        models.append(Filter(name,8,h,d,pb,sb,source))
    # Length fixes the delay. The weights choose how much of the allowable
    # deviation to place in each band of this nonunique design.
    sharp=signal.remez(473,[0,.45,.55,4],[1,0],weight=[1,190],fs=8,grid_density=48)*8
    sharp*=8/np.sum(sharp)
    first=signal.firwin(161,.4925,fs=2,window=('kaiser',12.5))*2
    second=signal.firwin(241,1.,fs=8,window=('kaiser',16))*4
    sharp_alt=signal.upfirdn(second,first,up=4)
    n=95; beta=9.5
    cut=optimize.brentq(lambda c:abs(signal.freqz(fir(n,c,beta),worN=[.44],fs=8)[1][0])/8-10**(-3/20),.44,.65)
    slow=fir(n,cut,beta)
    add('sharp-L',np.pad(sharp,(31,31)),.45,.55,'ESS fast envelope')
    add('sharp-M',minimum(sharp),.45,.55,'matched sharp phase control',False)
    add('slow-L',slow,.44,.75,'ESS slow knee')
    add('slow-M',minimum(slow),.44,.75,'matched slow phase control',False)
    add('sharp-K',sharp_alt,.45,.55,'sharp window uncertainty control')
    ti=signal.remez(727,[0,.454,.546,4],[1,0],weight=[1,4],fs=8,grid_density=20)*8
    ti*=8/np.sum(ti)
    add('precise-L',np.pad(ti,(77,77)),.454,.546,'TI sharp envelope')
    with np.load(D/'sox-stages.npz') as stages:
        h=signal.upfirdn(stages['second'],stages['first'],up=4)
    models.append(Filter('SoX',16,h,(len(h)-1)/2,.475,.5,'installed SoX VHQ'))
    raw=ref.vi.bank('Standard',16)[0]
    models.append(Filter('Standard',16,raw,(len(raw)-1)//2,.9809/2,1-.9809/2,'qualified packed FP64'))
    return {m.name:m for m in models}
def lift(x,f,delay):
    n=len(x);m=n*16//f
    if delay==int(delay) and f==16:return np.roll(x,-int(delay))
    z=fft.rfft(x)
    if m!=n and n%2==0:z[-1]*=.5
    z*=np.exp(2j*np.pi*np.arange(len(z))*delay/n)
    return fft.irfft(z,n=m)*(m/n)
def native(m,x,fs=48000):
    if m.name=='Standard':
        k=1236;hist=x[(np.arange(k+len(x))-k//2)%len(x)]
        st=np.stack([hist,-hist],axis=1);y=np.empty((16*len(x),2))
        ref.vi.native()(0,16,k,st,ref.vi.bank('Standard',16)[4],y,len(x))
        return y[:,0].copy() # production kernel already centered
    if m.name=='SoX':
        n=len(x);pad=1024
        z=sox(x[np.arange(-pad,n+pad)%n],fs,16)
        return z[16*pad:16*(pad+n)] # rate effect compensates its latency
    pad=(len(m.h)+m.f-1)//m.f
    return signal.upfirdn(m.h,x[np.arange(-pad,len(x))%len(x)],up=m.f)[pad*m.f:(pad+len(x))*m.f]
def render(m,x,fs=48000,alt=0.):
    y=native(m,x,fs)
    return lift(y,m.f,(0 if m.name in ('Standard','SoX') else m.delay)+alt*m.f)
def test():
    for m in banks().values():
        z=fft.rfft(m.h,1<<18)/m.f;f=np.arange(len(z))*m.f/(1<<18)
        print(m.name,len(m.h),round(m.delay/m.f,3),db(max(abs(abs(z[f<=m.pb])-1))),db(max(abs(z[f>=m.sb]))))
if __name__=='__main__':test()
