"""Shared coordinates, quadrature, stored section model and checkpoint I/O."""
from pathlib import Path
import csv, json, hashlib, sys
import numpy as np
from scipy import special
D=Path(__file__).resolve().parent
X=next(D.parent.glob('10-*'), D.parent/'temporal_gauntlet')
sys.path.insert(0,str(X))
from banks import candidates as archived, response
from fixtures import transfer
RATES=(705600,768000)
TARGETS=(0,3,6,10,15,20,25,30,40,50,60,70,80,90,100,110,120,130,150)
POLICIES=('audio','source','joint','smooth')
def write(name,rows):
    rows=list(rows)
    if not rows:return
    target=D/name; temp=target.with_suffix('.pending')
    with temp.open('w') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n');w.writeheader();w.writerows(rows)
    temp.replace(target)
def rows(name):
    with (D/name).open() as f:return list(csv.DictReader(f))
def db(x):return 10*np.log10(np.maximum(x,1e-300))
from functools import lru_cache
@lru_cache(None)
def grid(fs,n):
    edges=np.unique([0,10000,19000,20000,fs/32*.9809,fs/32,30000,40000,55000,80000,120000,160000,fs/2])
    x,w=special.roots_legendre(n)
    f=np.concatenate([(z-a)*x/2+(z+a)/2 for a,z in zip(edges,edges[1:])])
    mass=np.concatenate([w*(z-a)/fs for a,z in zip(edges,edges[1:])])
    return f,mass
def masks(f,fs):
    src=fs/32
    return dict(audio=(f<=20000).astype(float),source=(f<=src).astype(float),
                preserved=(f<=src*.9809).astype(float),smooth=np.exp(-(np.maximum(f-src,0)/2500)**2),
                protected_audio=transfer('protected-audio',f,fs)**2,protected_source=transfer('protected-source',f,fs)**2)
def budgets(policy,S):
    return [('audio',S),('source',max(0,S-3))] if policy=='joint' else [(policy,S)]
def objective(f,fs):
    u=f/(fs/2)
    return np.array([np.ones_like(u),3*u*u,5*u**4])
def checksum(a):return hashlib.sha256(np.asarray(a,dtype='<f8').tobytes()).hexdigest()
def rawstats(P,m,W,A):
    J=(W*m)@P
    return dict(**{'J'+str(i*2):float(v) for i,v in enumerate(J)},
                **{k:float(-db((m*a)@P/(m@a))) for k,a in A.items()},peak=float(db(max(P))))
def all_banks():
    return json.loads((D/'frozen-banks.json').read_text())+json.loads((D/'challengers.json').read_text())+json.loads((D/'one-section.json').read_text())
