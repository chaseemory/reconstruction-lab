"""Shared discrete 52-bit TPDF, matching Lab VII SplitMix ordering."""
from filters import *
from collections import Counter
def draws(seed,n):
    with np.errstate(over='ignore'):
        z=np.uint64(seed)+np.uint64(0x9e3779b97f4a7c15)*np.arange(1,2*n+1,dtype='u8')
        z=(z^(z>>30))*np.uint64(0xbf58476d1ce4e5b9);z=(z^(z>>27))*np.uint64(0x94d049bb133111eb)
        u=((z^(z>>31))>>12).astype('i8');return u[::2]-u[1::2]
def codes(y,tail,d,bits):
    # Round to nearest, ties upward, after adding the same integer TPDF draw.
    # x-base is exact (Sterbenz, or base = 0). TwoSum retains the sign
    # of a sub-ulp low limb even when the rounded threshold is an integer.
    x=np.ldexp(y,bits-1)
    base=np.rint(x).astype('i8')
    high=np.ldexp(x-base,52)
    low=np.ldexp(tail,bits+51)
    summed=high+low
    z=summed-high
    residual=(high-(summed-z))+(low-z)
    floor=np.floor(summed)
    ticks=floor.astype('i8')-((summed==floor)&(residual<0)).astype('i8')
    out=base+((ticks+d+(1<<51))//(1<<52))
    return np.clip(out,-(1<<(bits-1)),(1<<(bits-1))-1)
def hist_add(hist,x):
    v,n=np.unique(x,return_counts=True)
    hist.update(dict(zip(v.tolist(),n.tolist())))
def summarize(c):
    v=np.array(sorted(c),dtype='i8');w=np.array([c[i] for i in v]);n=int(sum(w));nz=v!=0
    order=np.argsort(abs(v));q=abs(v[order]);cw=np.cumsum(w[order])
    row=dict(n=n,different=int(sum(w[nz])),percent=100*sum(w[nz])/n,positive=int(sum(w[v>0])),negative=int(sum(w[v<0])),max_abs=int(max(q)))
    for cond in (False,True):
        a=q[q>0] if cond else q;weights=w[order][q>0] if cond else w[order];tag='changed_' if cond else 'all_'
        if not len(a):continue
        acc=np.cumsum(weights);count=acc[-1]
        for name,value in [('mean_abs',np.average(a,weights=weights)),('rms',np.sqrt(np.average(a.astype(float)**2,weights=weights))),('p50',a[np.searchsorted(acc,.5*count)]),('p95',a[np.searchsorted(acc,.95*count)]),('p99',a[np.searchsorted(acc,.99*count)]),('p999',a[np.searchsorted(acc,.999*count)])]:row[tag+name]=value
        for t in (1,10,100,1000):row[tag+'gt'+str(t)]=sum(weights[a>t])/count
        row[tag+'one']=sum(weights[a==1])/count
    return row
def bins(hist):
    out=Counter()
    for v,n in hist.items():
        exponent=abs(v).bit_length()
        out[int(np.sign(v))*exponent]+=n
    return out
