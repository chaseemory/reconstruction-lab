"""Pick finalists using spectral information alone; refine near each selected grid start."""
from base import *
from shelf_search import FIELDS,sections,ORDERS,TILTS,analog
from scipy import optimize
def loadgrid(fs):
    return np.concatenate([np.load(D/'checkpoints'/f'grid-{fs}-{n}.npz')['values'] for n in ORDERS])
def direct(a,fs,f):
    n,fc,k,d,t=a;return abs(response(sections(fs,int(n),fc,k,d,int(t)),f,fs))**2
SPECS={'feather':(2,.25,'cap'),'moderate':(6,1,'cap'),'source2':(12,2,'cap'),'bridge':(18,6,'cap'),'deep125':(20,125,'source'),'hump2':(18,20,'M2'),'hump4':(18,20,'M4')}
def choose(fs,a,name,spec):
    limit,target,mode=spec
    order=a[:,0]+np.array([v[0] for v in TILTS])[a[:,4].astype(int)]
    use=(order<=limit);js=db(a[:,5:8])
    if mode in ('cap','source'):use&=(a[:,4]==0)&(a[:,-2]<.005)
    if mode=='cap':
        use &= js.max(1)<=target
        score=-a[:,9]
    else:
        use &= a[:,9]>=target
        score=js.max(1) if mode=='source' else js[:,1 if mode=='M2' else 2]
    eligible=np.where(use)[0];starts=eligible[np.argsort(score[eligible])]
    f,m=grid(fs,44);A=masks(f,fs);W=objective(f,fs)
    refinements=[];solutions=[];seen=set()
    for idx in starts:
        v=a[idx,:5].copy();n,fc,k,d,t=v
        key=int(n),int(t),k==0
        if key in seen:continue
        seen.add(key)
        def recipe(x):return np.array([n,fs/32*np.exp(x[0]),0 if k==0 else np.exp(x[2]),x[1],t])
        def score_at(x):
            r=rawstats(direct(recipe(x),fs,f),m,W,A);pen=float(db(max(r['J0'],r['J2'],r['J4'])))
            if mode=='cap':return -r['source'],target-.001-pen
            return (pen if mode=='source' else float(db(r['J'+mode[1]]))),r['source']-target-.01
        x0=[np.log(fc/(fs/32)),d,np.log(max(k,1e-6))]
        result=optimize.minimize(lambda x:score_at(x)[0],x0,method='SLSQP',
            bounds=[(-.7,.65),(.005,240),(-5,7)],constraints=[dict(type='ineq',fun=lambda x:score_at(x)[1])],
            options=dict(maxiter=80,ftol=1e-8))
        for x,origin in [(x0,'grid'),(result.x,'local')]:
            val,slack=score_at(x);rec=recipe(x)
            # Broad monotonicity is checked again on a fine uniform grid, independent of the optimization quadrature.
            fq=np.linspace(fs/32,fs/2,4001);p=direct(rec,fs,fq).reshape(1,-1)
            from shelf_search import envelope
            draw=float(envelope(p,fq,fs,5000)[0]);ok=slack>=-.011 and (mode in ('M2','M4') or draw<=.005)
            refinements.append(dict(name=name,fs=fs,origin=origin,success=bool(result.success),message=str(result.message),iterations=result.nit,objective=val,slack=slack,drawdown=draw,accepted=ok,parameters=rec.tolist()))
            if ok:solutions.append((val,rec))
        if len(seen)>=4:break
    assert solutions,name
    _,v=min(solutions,key=lambda z:z[0]);s=sections(fs,int(v[0]),v[1],v[2],v[3],int(v[4]))
    return dict(name=name,fs=fs,recipe=v.tolist(),sos=s.tolist(),sha256=checksum(s)),refinements
def main():
    allbanks=[];runs=[]
    for fs in RATES:
        a=loadgrid(fs)
        for name,spec in SPECS.items():
            path=D/'checkpoints'/f'choice-{fs}-{name}.json'
            if path.exists():bank,log=json.loads(path.read_text())
            else:
                bank,log=choose(fs,a,name,spec);path.write_text(json.dumps([bank,log]))
            allbanks.append(bank);runs+=log
    write('local-search.csv',runs)
    (D/'frozen-banks.json').write_text(json.dumps(allbanks,indent=2)+'\n')
if __name__=='__main__':main()
