"""Exploit lattice-shift equivalence only for direct rounding of the analytical signal."""
from common7 import *
from concurrent.futures import ProcessPoolExecutor
import argparse
def job(args):
    sh,bw,mode=args
    s=sig(sh,bw);feat=features(sh,bw)
    fmts=[('float',24),('float',53),('float',64),('float',113),('dd',53)]+[('fixed',n) for n in (32,48,56,64,80,96,128)]
    dense=mode=='precision'
    if dense:fmts=[(f,n) for f in ('float','fixed') for n in range(48,130)]
    offsets=OFF
    if sh in ('pulse','asymmetric','pair','edge-rich') and bw==23500 and not dense:offsets=sorted(set(OFF)|set(range(0,256,2)))
    if sh=='exact-edge':offsets=[0,7,16,44,64,128,191,255]
    accum=[]
    for f in ([16] if dense or sh=='exact-edge' else [2,4,8,16]):
        shifts=sorted(set(v%(256//f) for v in offsets))
        for off in shifts:
            h=grid(s,off,f)
            for fmt,n in fmts:
                y=rounded(h,fmt,n);e=residual(y,S,h)
                info=dict(shape=sh,hz=s.band,f=f,shift256=off,equivalent_offsets=sum(v%(256//f)==off for v in offsets),format=fmt,bits=n)
                accum.append(dict(**info,**measure(s,feat,off,e)))
    out=T/f'{mode}-{sh}-{bw}.csv.gz'
    with gzip.open(out,'wt') as stream:
        wr=csv.DictWriter(stream,list(dict.fromkeys(k for a in accum for k in a)),lineterminator='\n');wr.writeheader();wr.writerows(accum)
    return str(out)
if __name__=='__main__':
    mode=sys.argv[1]
    jobs=set(OLD)
    if mode=='corpus':jobs.update((s,b) for s in lab.SHAPES for b in lab.BANDS);jobs.update([('hold1',15500),('hold2',20500),('hold3',1000),('hold4',19500),('exact-edge',0)])
    elif mode=='precision':jobs.add(('hold3',1000))
    else:raise ValueError(mode)
    with ProcessPoolExecutor(max_workers=3) as pool:
        for out in pool.map(job,[(s,b,mode) for s,b in sorted(jobs)]):print(out,flush=True)
