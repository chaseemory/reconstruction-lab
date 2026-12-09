"""Log-integral relaxation. Comparison grids share weights and source normalization."""
from shared import *
from optimize import objective_weight, TARGETS
from scipy.optimize import brentq

def relaxed(f,mu,w,a,budget,upper):
    # Optimizing over log power makes the Lagrange stationarity equations convex.
    def alloc(log_lam,unconstrained=False):
        cost=w if unconstrained else w+np.exp(log_lam)*a
        lw=np.log(cost)
        def logpower(k):return np.minimum(k-lw,np.log(upper))
        k=brentq(lambda k:mu@logpower(k),lw.min()-80,lw.max()+80)
        return np.exp(logpower(k))
    p=alloc(0,True)
    if np.dot(mu*a,p)>budget:
        lam=brentq(lambda x:np.log(np.dot(mu*a,alloc(x))/budget),-100,180)
        p=alloc(lam)
    return p

def main():
    cases=list(csv.DictReader((HERE/'search.csv').open()))
    out=[]
    for fs in RATES:
        f,mu=grid(fs,[1024]*8)
        for target in TARGETS:
            budget=10**((target+20*32*np.log10(2))/10)
            for family in ('energy','distance','ensemble','soft','reach'):
                w=objective_weight(family,f,mu,fs);a=protection(f,family)
                for sense in ('peak18','unlimited','smooth-ceiling') if family=='ensemble' and target==-420 else ('peak18',):
                    upper=np.full_like(f,10**1.8 if sense!='unlimited' else 1e12)
                    if sense=='smooth-ceiling':
                        upper=10**((18-24*np.exp(-.5*(f/45000)**4))/10)
                    try:p=relaxed(f,mu,w,a,budget,upper)
                    except ValueError:
                        # Minimum protected power alone on this grid: zero weights
                        # use their ceiling and free log budget elsewhere.
                        la=np.full_like(a,-np.inf)
                        np.log(a,out=la,where=a>0)
                        def lim(k):return np.minimum(k-la,np.log(upper))
                        k=brentq(lambda k:mu@lim(k),-1700,100)
                        floor=db(np.dot(mu*a,np.exp(lim(k))))-20*32*np.log10(2)
                        if floor<=target:raise
                        out.append(dict(fs=fs,target=target,objective=family,ceiling=sense,
                                        status='infeasible on quadrature grid',minimum_protected_dbfs=floor))
                        continue
                    matches=[r for r in cases if int(r['fs'])==fs and int(r['target'])==target and r['objective']==family and r['eligible']=='True']
                    best=min(matches,key=lambda r:float(r['weighted_gain'])) if matches and sense=='peak18' else None
                    v=db(np.dot(mu*w,p))
                    out.append(dict(fs=fs,target=target,objective=family,ceiling=sense,status="solved",weighted_db=v,
                        predicted_audio=db(np.dot(mu*(f<20000),p))-20*32*np.log10(2),jensen_log=mu@np.log(p),
                        peak=db(p.max()),best_id=best['id'] if best else '',finite_gap_db=float(best['weighted_gain'])-v if best else ''))
    save('ideal-bounds.csv',out)
if __name__=='__main__':main()
