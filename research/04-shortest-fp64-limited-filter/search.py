"""Empirical nonmonotone search. Screening rows are witnesses on a discrete grid."""
from common import *
import argparse,itertools,math,time
from collections import defaultdict

def screen(k,b,a,pad=8):
    ds=design(k,b,a)
    _,_,hi,lo,_=subsets(ds,16)
    m=1<<(16*k*pad-1).bit_length()
    x=response(hi,lo,16,m)
    # For an exact subset of centered taps, periodize the 16x spectrum.
    # Away from the single Nyquist bin the subtracted ideal alias sum is
    # exactly the ideal lower-factor baseband.
    whole=np.r_[x,x[-2:0:-1]]
    out=[]
    for f in FACTORS:
        size=m*f//16
        v=whole.reshape(-1,size).sum(axis=0)[:size//2+1]
        ny=m//32
        mag=abs(v)
        for target in TARGETS:
            lim=10**(-target/20)
            left=np.flatnonzero(mag[:ny]>lim)
            right=np.flatnonzero(mag[ny+1:]>lim)
            guard=max([1,ny-left[0]+1 if len(left) else 1,right[-1]+2 if len(right) else 1])
            out.append((target,f,guard*k/(2*ny)))
    return [dict(k=k,beta=b,shape=a,target=t,grid=m,guard=max(c[2] for c in out if c[0]==t)) for t in TARGETS]

def main():
    p=argparse.ArgumentParser();p.add_argument('phase',choices=['pilot','search','refine']);args=p.parse_args()
    cache=D/'screen.csv'
    rows=read('screen') if cache.exists() else []
    seen={(int(r['k']),float(r['beta']),float(r['shape'])) for r in rows}
    def do(jobs):
        with cache.open('a',buffering=1) as stream:
            writer=csv.DictWriter(stream,['k','beta','shape','target','grid','guard'],lineterminator='\n')
            if not rows:writer.writeheader()
            for k,b,a in sorted(set(jobs)):
                if (k,b,a) in seen: continue
                res=screen(k,b,a);writer.writerows(res);rows.extend(res);seen.add((k,b,a))
    if args.phase=='pilot':
        do((256,b,a) for a in [0,-1,-.5,.5] for b in np.arange(29.,40.1,.5))
        return
    def pars(t):
        pilot=[r for r in rows if int(r['k'])==256 and int(r['target'])==t]
        best=sorted(pilot,key=lambda r:float(r['guard']))
        return best
    def passed(r,band):
        return 1-2*float(r['guard'])/int(r['k'])>=band
    jobs=[]
    for band,t in itertools.product(BANDS,TARGETS):
        pp=pars(t)
        if args.phase=='search':
            shortlist=[next(r for r in pp if float(r['shape'])==a) for a in (0,-1,-.5,.5)]
            shortlist+=pp[:3]
            for r in shortlist:
                g=float(r['guard'])
                if g>16:continue
                k=2*math.ceil(g/(1-band))
                for offset in (-2,0,2, max(4,2*round(.015*k/2))):
                    jobs.append((k+offset,float(r['beta']),float(r['shape'])))
        else:
            good=sorted([r for r in rows if int(r['target'])==t and passed(r,band)],key=lambda r:int(r['k']))
            if not good:continue
            k,b,a=int(good[0]['k']),float(good[0]['beta']),float(good[0]['shape'])
            for off in (-4,-2,0,2):
                for dbeta in (-.25,0,.25):jobs.append((k+off,b+dbeta,a))
    do(jobs)
if __name__=='__main__':main()
