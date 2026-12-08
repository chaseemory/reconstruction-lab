"""Realized reconstruction, signed stages and ideal reconstruction of a given PCM sequence."""
from native7 import *
from concurrent.futures import ProcessPoolExecutor
# Input, coefficient, output use (mode, precision). Precision of DD denotes each limb.
F=lambda n:('float',n)
Q=lambda n:('fixed',n)
DD=('dd',53)
CONFIG={
    'q66x76':(Q(66),Q(76),Q(76),'fastB'),'q64x88':(Q(64),Q(88),Q(88),'fastB'),'q66x88':(Q(66),Q(88),Q(88),'fastB'),
    'q72':(Q(72),Q(72),Q(72),'tile'),'ddv':(DD,DD,DD,'ddv'),
    'q24x64':(Q(24),Q(64),Q(64),'scalar'), 'q32x64':(Q(32),Q(64),Q(64),'scalar'),
    'q56x64':(Q(56),Q(64),Q(80),'scalar'),'q64':(Q(64),Q(64),Q(64),'gemm'),
    'q64x96':(Q(64),Q(96),Q(80),'gemm'),'q64x128':(Q(64),Q(128),Q(96),'gemm'),
    'q80':(Q(80),Q(80),Q(80),'gemm'),'q96':(Q(96),Q(96),Q(96),'gemm'),'q128':(Q(128),Q(128),Q(128),'gemm'),
    'double-double':(DD,DD,DD,'dd'),'f64-dd':(F(53),DD,DD,'dd'),
    'dd-c64':(DD,F(53),DD,'oracle'),'center4':(DD,DD,DD,'oracle'),'center32':(DD,DD,DD,'oracle'),
    'binary128-rn-dot':(F(113),F(113),F(113),'oracle'),
    'pcm16':(Q(16),Q(64),Q(64),'scalar'),'pcm-f32':(F(24),DD,DD,'dd')}
RECOMMENDED=['q64','q80','double-double','q24x64','q56x64']
def quant_exact(v,frac,fmt,n):
    if fmt=='fixed':
        q=rn(v,frac-n+1);q=max(-(1<<(n-1)),min((1<<(n-1))-1,q))
        return q<<(S-n+1)
    step=max(0,abs(v).bit_length()-n)
    a=rn(v,step)<<step
    if fmt=='dd':
        rem=v-a;step=max(0,abs(rem).bit_length()-53);a+=rn(rem,step)<<step
    return rn(a,frac-S)
@lru_cache(48)
def periodic_sinc(L,f):
    with mp.workprec(300):
        rows=[]
        for p in range(f):
            row=[]
            for i in range(L):
                t=mp.mpf(i)+mp.mpf(p)/f
                z=int(i==0) if p==0 else mp.sinpi(t)/(L*mp.tan(mp.pi*t/L))
                row.append(int(mp.nint(z*2**S)))
            rows.append(row)
        return rows
def ideal_source(x,f):
    out=np.empty(len(x)*f,object)
    for p,r in enumerate(periodic_sinc(len(x),f)):out[p::f]=cycle(list(x),r)
    return out
def result(h,k,b,f,name,stages=False):
    xf,cf,of,method=CONFIG[name];x=rounded(h[::f],*xf)
    center={'center4':4,'center32':32}.get(name,0)
    packed=conv(x,k,b,f,*cf,center=center)
    idealout=np.array([quant_exact(int(v),2*S,*of) for v in packed],object)
    y=idealout
    if method!='oracle':
        hist=x[(np.arange(k+len(x))-k//2)%len(x)]
        obj=Native(k,b,f,method,xf[1],cf[1],of[1],hist)
        if len(x)>256:
            out=np.concatenate([obj.run(min(128,len(x)-i),obj.x[i:])[:,0,:] for i in range(0,len(x),128)])
        else:out=obj.run(len(x))[:,0,:]
        y=undd(out) if method in ('dd','ddv') else integers(out)<<(S-of[1]+1)
        if method not in ('dd','ddv'):assert np.array_equal(y,idealout)
    assert np.array_equal(y[::f],x)
    parts={'total':(y-h)<<S,'arith_vs_rn_dot':(y-idealout)<<S,'round_exact_dot':(idealout<<S)-packed}
    if stages:
        finite=conv(h[::f],k,b,f,'ideal',0)
        ix=conv(x,k,b,f,'ideal',0)
        raw=conv(x,k,b,f,*cf,mode='raw')
        parts.update(finite=finite-(h<<S),input=ix-finite,raw_coeff=raw-ix,packing=packed-raw,
                     packed_coeff=packed-ix,relative_to_source=(y<<S)-ideal_source(x,f),
                     source=ideal_source(x,f)-(h<<S),post_fp64=(rounded(y,'float',53)-h)<<S)
        assert np.all(parts['finite']+parts['input']+parts['raw_coeff']+parts['packing']+parts['round_exact_dot']+parts['arith_vs_rn_dot']==parts['total'])
    return y,parts
def run(job):
    name,sh,bw,offsets,k,b,f,detail=job
    outfile=T/f'fir-{name}-{sh}-{bw}-{k}-{f}.csv.gz'
    if outfile.exists():return
    rows=[];s=sig(sh,bw);feat=features(sh,bw)
    for off in offsets:
        h=grid(s,off,f)
        y,parts=result(h,k,b,f,name,detail)
        for stage,e in parts.items():
            if stage!='total' and not detail:continue
            vals=measure(s,feat,off,np.ldexp(np.asarray(e,float),-2*S))
            rows.append(dict(method=name,shape=sh,hz=s.band,off=off,k=k,beta=b,f=f,stage=stage,**vals))
    with gzip.open(outfile,'wt') as stream:
        w=csv.DictWriter(stream,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n');w.writeheader();w.writerows(rows)
def jobs():
    k,b,_=vi.PROFILES['Standard']
    a=[]
    for name in CONFIG:
        for sh,bw in [*OLD,('hold3',1000),('hold4',19500)]:
            a.append((name,sh,bw,OFF if name in RECOMMENDED else [0,44,160],k,b,16,True))
        if name in RECOMMENDED:
            for f in (2,4,8):
                for sh,bw in [('background',5000),('asymmetric',20000)]:a.append((name,sh,bw,[0,44,160],k,b,f,True))
    for p in ('Light','Intense'):
        k,b,_=vi.PROFILES[p]
        for name in RECOMMENDED:
            for sh,bw in [('background',5000),('edge-rich',20000)]:a.append((name,sh,bw,[0,44,160],k,b,16,True))
    for r in csv.DictReader((D/'filter-frontier.csv').open()):
        k=int(r['k']);b=float(r['beta'])
        for name in ['q64','q80','q96','q128','double-double','binary128-rn-dot']:
            for sh,bw in (OLD if name in ('q80','double-double') else [('background',5000),('edge-rich',23500)]):
                a.append((name,sh,bw,OFF if int(r['target']) in (450,600) and name in ('q80','double-double') else [44,160],k,b,16,True))
    return a
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as pool:
        for _ in pool.map(run,jobs(),chunksize=1):pass
