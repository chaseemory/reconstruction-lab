"""Shared reference lattice. Values are signed Python integers in units of 2**-224 FS."""
from pathlib import Path
from functools import lru_cache
import sys, os, math, csv, json, gzip
import numpy as np
D=Path(__file__).resolve().parent
R=D.parent
sys.path.insert(0,str(R/'06-why-accurate-samples-can-shift-a-transient'))
import common_vi as vi
from trials import OLD,OFF,signal
from metrics import spectral
from exact_vi import cycle as _integer_cycle
def cycle(x,h):
    if min(x)==max(x):return [x[0]*sum(h)]*len(x)
    if min(h)==max(h):return [h[0]*sum(x)]*len(x)
    return _integer_cycle(x,h)
mp,lab=vi.mp,vi.lab
S=224
T=Path(os.environ.get('VII_TMP','/tmp/reconstruction-vii'))
T.mkdir(exist_ok=True,parents=True)
def save(name,rows):
    rows=list(rows)
    if not rows:return
    with (D/name).open('w') as stream:
        wr=csv.DictWriter(stream,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n')
        wr.writeheader();wr.writerows(rows)
def db(x):
    return 20*math.log10(x) if x>0 else -math.inf
def rn(x,d):
    if d<=0:return x<<(-d)
    q,r=divmod(x,1<<d);half=1<<(d-1)
    return q+int(r>half or (r==half and q%2))
def quant(x,fmt,n):
    if fmt=='fixed':
        q=rn(x,S-n+1)
        if not -(1<<(n-1))<=q<(1<<(n-1)):raise OverflowError((q,n))
        return q<<(S-n+1)
    step=max(0,abs(x).bit_length()-n)
    h=rn(x,step)<<step
    return h if fmt!='dd' else h+quant(x-h,'float',53)
def rounded(a,fmt,n):
    return np.fromiter((quant(int(v),fmt,n) for v in a.flat),dtype=object,count=a.size).reshape(a.shape)
@lru_cache(4)
def cosine(n):
    # Exact quadrant and half-wave symmetries, including analytical zeros.
    assert n%4==0
    with mp.workprec(320):
        w=2*mp.pi/n;z=mp.expj(w);val=mp.mpc(1)
        q=[]
        for j in range(n//4):
            q.append(int(mp.nint(mp.re(val)*2**S)));val*=z
        q.append(0)
    return np.array(q+[-v for v in q[-2:0:-1]]+[-v for v in q]+q[-2:0:-1],object)
@lru_cache(20)
def sig(sh,bw,profile='Standard'):
    return signal(sh,bw,profile)
@lru_cache(20)
def features(sh,bw,profile='Standard'):
    return sig(sh,bw,profile).features()
def grid(s,off,f=16):
    n=s.L*f;theta=cosine(n);i=np.arange(n,dtype=np.int64);acc=np.zeros(n,object)
    with mp.workprec(300):
        for j,amp in zip(s.bins,s.mp_c):
            j=int(j);z=amp*mp.expj(-2*mp.pi*j*off/(256*s.L))
            a=int(mp.nint(z.real*2**S));b=int(mp.nint(z.imag*2**S))
            idx=(i*j)%n
            acc+=a*theta[idx]-b*theta[(idx-n//4)%n]
    return np.array([rn(v,S) for v in acc],object)
def residual(y,ys,x,xs=S):
    sc=max(ys,xs);vals=(y<<(sc-ys))-(x<<(sc-xs))
    return np.ldexp(np.asarray(vals,dtype=float),-sc)
def measure(s,feat,off,e):
    vals,r=spectral(s,e);z=lab.temporal(s,feat,off,r)
    keep=['wave_rms','wave_peak','relative_rms','d1_relative','d2_relative','d3_relative','d0_image_fraction','d1_image_fraction','d2_image_fraction','lag1','spur_fraction','spur_hz']
    return {**{k:vals[k] for k in keep},**{k:v for k,v in vals.items() if k.startswith('phase')},**{k:v for k,v in z.items() if 'bound' not in k and 'linear' not in k}}
