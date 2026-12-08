from pathlib import Path
import sys,os,json,csv,math,ctypes as ct
from functools import lru_cache
import numpy as np
D=Path(__file__).resolve().parent
R=D.parent
TMP=Path(os.environ.get('VI_TMP','/tmp/reconstruction-vi'))
TMP.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'04-shortest-fp64-limited-filter'))
import transients as tr
from reference import lab,mp
from exact_edge import stimulus
PROFILES={'Light':(256,36.6875,20000/22050),'Standard':(1236,36.90625,.9809),'Intense':(4096,36.,1-23/4096)}
METHODS=['outside','reverse','stripe2','stripe4','tree','block32','kahan','neumaier','center1','center4','center16','full','split4','inner4','tail1','tail4','tail12','tail32','wing1']
def db(x):return 20*math.log10(x) if x>0 else -math.inf
def save(name,rows):
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with (D/name).open('w') as f:
        w=csv.DictWriter(f,keys,lineterminator='\n');w.writeheader();w.writerows(rows)
@lru_cache(None)
def bank(profile,f):
    k,b,_=PROFILES[profile]
    raw,tail,hi,lo,c=tr.data(k,b,0.,f)
    if profile=='Standard': path=R/'05-bandwidth-on-one-pi4-core/banks/9808'/f'L{f}.packed'
    elif profile=='Light':path=R/'04-shortest-fp64-limited-filter/banks'/f'guarded-L{f}.packed'
    else:path=R/'03-one-prototype-for-2x-4x-8x-and-16x/banks'/f'L{f}-B36-direct.packed'
    assert path.read_bytes()==c.tobytes()
    return raw,tail,hi,lo,tr.lanes(c,f)
@lru_cache(None)
def native():
    fn=ct.CDLL(str(TMP/'variants.so')).variant
    fn.argtypes=[ct.c_int,ct.c_int,ct.c_int,lab.F,lab.F,lab.F,ct.c_int];fn.restype=None
    return fn
def render(x,profile,f,method):
    k,b,_=PROFILES[profile]
    hist=x[(np.arange(k+len(x))-k//2)%len(x)]
    st=np.stack([hist,-hist],axis=1);y=np.empty((len(x)*f,2))
    native()(METHODS.index(method),f,k,st,bank(profile,f)[4],y,len(x))
    assert np.array_equal(y[::f,0].view('u8'),x.view('u8'))
    assert np.array_equal(y[:,0],-y[:,1])
    return y[:,0].copy()
