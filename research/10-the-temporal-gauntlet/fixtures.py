"""Matched historical signals, reference lines, and the archived outside-in renderer."""
from paths import *
from functools import lru_cache
import copy, csv, json
import numpy as np
from scipy import special
from trials import signal as historical, OLD, OFF
import common_vi as vi
from runtime3 import Quant, init_large
from native import residual
from banks import candidates

@lru_cache(None)
def packed():
    a=np.fromfile(V/'banks/9808/L16.packed','<f8').reshape(-1,15)
    return vi.tr.lanes(a,16)
def standard(x):
    k=1236
    a=x[(np.arange(k+len(x))-k//2)%len(x)]
    y=np.empty((len(x)*16,2))
    vi.native()(0,16,k,np.column_stack((a,-a)),packed(),y,len(x))
    assert np.array_equal(y[::16,0].view('u8'),x.view('u8'))
    return y[:,0].copy()
def jobs():
    combos={(s,b):set(OFF) for s in vi.lab.SHAPES for b in vi.lab.BANDS}
    for key in OLD:combos[key]=set(OFF)
    for sh in ('pulse','asymmetric','pair','edge-rich'):combos[sh,23500].update(range(0,256,2))
    for i,b in enumerate((15500,20500,1000,19500),1):combos[f'hold{i}',b]=set(OFF)
    combos['exact-edge',0]={0,7,16,44,64,128,191,255}
    for bw in (23800,23900):combos['edge-burst',bw]={0,44,128}
    for b in (500,5000,18000,23500):combos['tone',b]={0,7,44,128,255}
    for level in ('tone-quiet','tone-mid'):
        combos[level,5000]={0,7,44,128,255}
    return combos
def is_history(sh,b,o):return ((sh,b) in OLD and o in OFF) or sh=='exact-edge'
def protected_case(sh,b,off):
    return is_history(sh,b,off) or sh.startswith('hold') or off==44
def stimulus(sh,b):
    if not sh.startswith('tone'):return historical(sh,b,'Standard')
    s=historical('pulse',b,'Standard');s.name='tone'
    s.bins=s.bins[-1:].copy();s.mp_c=[vi.mp.mpf({'tone':'.65','tone-mid':'.0065','tone-quiet':'.000065'}[sh])*(-1)**int(s.bins[0])]
    s.omega=s.omega[-1:];s.omp=s.omp[-1:];s.c=np.array(s.mp_c,dtype=complex)
    s.parts=np.array([[float(s.mp_c[0]),float(s.mp_c[0]-float(s.mp_c[0])),0.,0.]])
    return s
def transfer(view,f,fs):
    if view=='full':return np.ones_like(f)
    if view.startswith('lp'):
        fc,n={'lp40':(40000,2),'lp55':(55000,3),'lp120':(120000,4)}[view]
        poles=np.exp(1j*np.pi*(2*np.arange(n)+1+n)/(2*n))
        return np.prod([-p/(1j*f/fc-p) for p in poles],axis=0)
    edge=20000 if 'audio' in view else fs/32
    if view.startswith('protected'):
        return np.where(f<edge,.5*special.erfc((f-edge+600)/(60*np.sqrt(2))),0.)
    if view.startswith('interior'):return .5*special.erfc((f-edge)/(450*np.sqrt(2)))
    return (f<=edge+1e-8).astype(float)
def projected(s,view,fs):
    f=s.bins*fs/(16*s.L)
    if view in ('full','source') or (view=='audio' and max(f)<=20000+1e-8):return s
    g=transfer(view,f,fs);use=abs(g)>0
    if not use.any():return None
    out=copy.copy(s);out.bins=s.bins[use].copy();out.omega=s.omega[use].copy()
    out.omp=[v for v,m in zip(s.omp,use) if m]
    out.mp_c=[a*complex(v) for a,v in zip(s.mp_c,g) if abs(v)>0]
    out.c=np.array(out.mp_c,dtype=complex);out.band=max(out.bins)*48000/s.L
    return out
def seedlist(sh,b,o):
    # Additional draws chosen by geometry and previously published difficult cases.
    base=[11,97,541]
    if o==44 and (sh.startswith('hold') or (sh,b) in OLD or sh=='exact-edge'):
        base.extend([1709,2039,2741,3373,4567,5531,6571,7681,8861])
    return base
def encode(y,name,s,b,seed):
    if name=='standard':return np.zeros(len(y)),np.zeros(len(y)),(0,0)
    if name=='nearest':
        codes=np.rint(np.ldexp(y,b-1)).astype('i4');counters=(0,0)
    else:
        q=Quant(s,b,4,seed=seed);codes=q.process(np.column_stack((y,-y)))[0][:,0];counters=q.stats()[:2]
    hi,lo=residual(y,codes,b)
    assert max(counters)==0
    return hi,lo,counters
