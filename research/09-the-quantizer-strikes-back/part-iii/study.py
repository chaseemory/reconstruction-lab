"""Search monic SOS designs in physical frequency. Run from any working directory."""
from pathlib import Path
from functools import lru_cache
import csv
import json
import sys
import warnings
import numpy as np
from scipy.optimize import minimize
P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parent))
from design import bank, transfer, flat, db

RATES = [352800, 384000, 705600, 768000]
GUARDS = [30000, 40000, 50000, 60000, 80000]
CAPS = [6, 9, 12, 15, 18, 21, 24, 30, 36]
ORDERS = [1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18,19,20,22,24,26,28,30,32,36,40,48,56,64,80,96]
def save(name, rows):
    rows=list(rows)
    with (P/name).open("w") as f:
        w=csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader()
        w.writerows(rows)
@lru_cache(None)
def mesh(fs,steps):
    edges=np.array([0,20000,*GUARDS,160000,fs/2])
    f=np.concatenate([np.linspace(a,b,steps,endpoint=False) for a,b in zip(edges,edges[1:])]+[[fs/2]])
    return edges,f,np.exp(-2j*np.pi*f/fs)
def metrics(s,fs,steps):
    edges,f,z=mesh(fs,steps)
    h=np.ones_like(z)
    for b,c,a,d in s:
        h*=((c*z+b)*z+1)/((d*z+a)*z+1)
    power=abs(h)**2
    chunks=np.lib.stride_tricks.sliding_window_view(power,steps+1)[::steps]
    energy=np.trapezoid(chunks,dx=1/steps,axis=1)*np.diff(edges)/(fs/2)
    return dict(audio_gain=db(energy[0]*fs/40000),total_gain=db(sum(energy)),peak=db(max(power)),
        peak_hz=f[np.argmax(power)], **{f'g{int(edge)}':db(max(power[:(i+1)*steps+1])) for i,edge in enumerate(edges[1:-1])},
        **{f'p{int(a)}_{int(b)}':db(v) for a,b,v in zip(edges,edges[1:],energy)})
def warp(s,params):
    zscale,zcurve,prad,pcurve=params
    out=s.copy()
    for row in out:
        b,c,a,d=row
        if c==1:
            angle=np.arccos(np.clip(-b/2,-1,1))
            row[0]=-2*np.cos(angle*(zscale+zcurve*angle**2))
        if d>0 and abs(a)<2*np.sqrt(d):
            r=np.sqrt(d); angle=np.arccos(-a/(2*r))
            r=r**prad
            row[2:]=[-2*r*np.cos(angle*pcurve),r*r]
    return out
def radius(s):
    return max(abs(v) for row in s for v in np.roots([1,*row[2:]]))
def design(r):
    s=bank(r['fs'],r['n'],r['kind'],r['rp'],r['rs'])
    return warp(s,r['warp']) if 'warp' in r else s
def main():
    warnings.filterwarnings('ignore',category=RuntimeWarning)
    compact=[]; frontier=[]; targets=[]; catalog=[]
    controls=json.loads((P.parent/'finalists.json').read_text())
    for fs in RATES:
        pool=[]
        for n in ORDERS:
            for kind,rp,rs in ([('legendre-fir',0,0),('dc',0,0)]+[(kind,rp,rs) for rs in range(10,541,10) for kind,rp in [('cheb2',0),('elliptic',.5),('elliptic',3)]]):
                if n==1 and kind=='elliptic':continue
                recipe=dict(fs=fs,n=n,kind=kind,rp=rp,rs=rs)
                try: m=metrics(design(recipe),fs,96)
                except (ValueError,OverflowError,FloatingPointError,np.linalg.LinAlgError):continue
                if np.isfinite(m['audio_gain']) and m['peak']<=80:pool.append(dict(**recipe,**m))
        for cap in [12,18,24]:
            for nmax in [24,48,96]:
                feasible=[r for r in pool if r['peak']<=cap and r['g40000']<=-3 and r['n']<=nmax and 'warp' not in r]
                if not feasible:continue
                r=min(feasible,key=lambda t:t['audio_gain'])
                s=design(r)
                def vals(x):return metrics(warp(s,x),fs,96)
                def constraints(x):
                    u=vals(x)
                    return [cap-.04-u['peak'],-3.04-u['g40000'],.996-radius(warp(s,x))]
                opt=minimize(lambda x:vals(x)['audio_gain'],[1,0,1,1],method='SLSQP',
                        bounds=[(.85,1.15),(-.8,.8),(.7,1.4),(.85,1.15)],
                        constraints=[dict(type='ineq',fun=constraints)],options=dict(maxiter=40,ftol=1e-5))
                if np.min(constraints(opt.x))>=-1e-4:
                    rr={**r,'warp':opt.x.tolist(),**metrics(warp(s,opt.x),fs,2048)}
                    pool.append(rr)
        # All frontier selections are re-evaluated on a 16x denser grid.
        for r in pool:r.update(metrics(design(r),fs,1536))
        catalog.extend(pool)
        for g in GUARDS:
            for ceiling in [0,-3,-6,-12,-20]:
                valid=[r for r in pool if r[f'g{g}']<=ceiling]
                for cap in CAPS:
                    eligible=[r for r in valid if r['peak']<=cap]
                    if not eligible:continue
                    for bits in [24,32]:
                        a=20000/(fs/2); guard=(g-20000)/(fs/2); u=1-a-guard
                        r=min(eligible,key=lambda r:r['audio_gain'])
                        bound=(-a*r['audio_gain']-guard*ceiling)/u
                        frontier.append(dict(guard=g,ceiling=ceiling,cap=cap,bits=bits,
                            audio=flat(fs,bits)+r['audio_gain'],jensen_ultra_mean_gain=bound,
                            jensen_ultra_integrated=-bits*20*np.log10(2)+db(u)+bound,**r))
        for bits in [24,32]:
            for t in [-280,-300,-330,-360,-400,-420,-450,-480,-500,-520,-550,-600]:
                eligible=[r for r in pool if r['g40000']<=0 and flat(fs,bits)+r['audio_gain']<=t]
                if eligible:
                    for obj in ['total_gain','peak','n']:
                        r=min(eligible,key=lambda p:(p[obj],p['peak'],p['n']))
                        targets.append(dict(bits=bits,target=t,objective=obj,**r))
        for policy,cap,nmax in [('conservative',12,24),('extreme',18,32),('diagnostic',18,96)]:
            r=min((r for r in pool if r['peak']<=cap and r['g40000']<=0 and r['n']<=nmax),
                  key=lambda p:p['audio_gain'],default=None)
            if r:compact.append({**r,'policy':policy,'radius':radius(design(r)),'sos':design(r).tolist()})
        print(fs,len(pool),[(r['policy'],r['n'],round(r['audio_gain'],2)) for r in compact if r['fs']==fs],flush=True)
        (P/'picks.json').write_text(json.dumps(compact,indent=2)+'\n')
        save('frontier.csv',frontier);save('accuracy-targets.csv',targets)
        import gzip
        with gzip.open(P/'screen.csv.gz','wt') as f:
            w=csv.DictWriter(f, list(dict.fromkeys(k for r in catalog for k in r)));w.writeheader();w.writerows(catalog)
if __name__=='__main__':main()
