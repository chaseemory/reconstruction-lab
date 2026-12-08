"""Study paths, tabular output and exact subset selection for arbitrary even K."""
import csv
import ctypes as ct
import os
import subprocess
import sys
from pathlib import Path
import numpy as np
from scipy import fft

D = Path(__file__).resolve().parent
R = D.parent
T = Path(os.environ.get('MINCOST_TMP','/tmp/reconstruction-mincost'))
T.mkdir(parents=True,exist_ok=True)
BANK = D/'banks'
FACTORS = (2,4,8,16)
BANDS = (20000/22050,.92,.95,.97,.98,.99,.994385)
TARGETS = (300,310,320,325,330)

def table(name,rows):
    keys = list(dict.fromkeys(k for row in rows for k in row))
    with (D/(name+'.csv')).open('w') as stream:
        w=csv.DictWriter(stream,keys,lineterminator='\n'); w.writeheader(); w.writerows(rows)

def read(name):
    with (D/(name+'.csv')).open() as stream: return list(csv.DictReader(stream))

def design(k,beta,shape=0.):
    # Use the short historical cache names for exact decimal round trips. Keep
    # distinct floating-point parameters distinct for arbitrary CLI recipes.
    def key(value):
        short=f'{value:g}'
        return short if float(short)==value else repr(float(value))
    stem=T/f'k{k}-b{key(beta)}-a{key(shape)}'
    paths=[Path(str(stem)+ext) for ext in ('.raw','.bank','.tail')]
    sizes=((16*k+1)*8,8*k*8,(16*k+1)*8)
    if not all(p.exists() and p.stat().st_size==n for p,n in zip(paths,sizes)):
        import tempfile
        with tempfile.TemporaryDirectory(dir=T) as scratch:
            pending=[Path(scratch)/p.name for p in paths]
            subprocess.run([T/'gen',str(k),pending[0],pending[1],str(beta),pending[2],str(shape)],check=True)
            for new,complete in zip(pending,paths):new.replace(complete)
    return tuple(np.fromfile(p,'<f8') for p in paths)

def subsets(design_data,f):
    raw,bank,tail=design_data
    k=(len(raw)-1)//16; stride=16//f
    h=raw[::stride].copy(); q=tail[::stride].copy()
    panel=bank.reshape(-1,16)
    compact=np.empty((k//2,f-1)); hi=h.copy(); lo=np.zeros_like(h)
    for p in range(1,f//2):
        u=panel[:,stride*p-1]; v=panel[:,stride*p+7]
        compact[:,2*p-2]=2*u;compact[:,2*p-1]=2*v
        for phase,a,b in [(f-p,u,v),(p,u,-v)]:
            idx=np.arange(phase,k*f//2,f)
            s=a+b; z=s-a; t=(a-(s-z))+(b-z)
            hi[idx]=hi[-1-idx]=s;lo[idx]=lo[-1-idx]=t
    compact[:,-1]=panel[:,7]
    return h,q,hi,lo,compact

A=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
def response(hi,lo,f,points):
    fn=ct.CDLL(str(T/'grid.so')).grid
    fn.argtypes=[A,A,ct.c_int,ct.c_int,ct.c_int,A];fn.restype=None
    e=np.empty(points//2+1)
    fn(hi,lo,len(hi),f,points,e)
    return e

def db(v): return 20*np.log10(np.maximum(v,1e-300))
