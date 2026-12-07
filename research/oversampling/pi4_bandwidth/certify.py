"""Reuse historical −330 dB designs; screen new plain-Kaiser supports and certify every factor."""
from shared import *
from verify import audit
from search import screen
from common import design, subsets, FACTORS, T, np
from kernel import lanes
from concurrent.futures import ProcessPoolExecutor
import math
import hashlib
import random

LIMIT=10**(-330/20)
def verify(k,beta,band):
    for pad in (32,64,128):
        rows=audit(k,beta,0.,band,330,pad)
        if all(max(r['pass_bound'],r['stop_bound'])<=LIMIT for r in rows):return rows
        if max(max(r['grid_witness'],abs(r['pass_edge']),abs(r['stop_edge'])) for r in rows)>LIMIT:break
    return []

def pick(label):
    band=label/10000
    directory=HERE/'designs'/str(label)
    directory.mkdir(parents=True,exist_ok=True)
    recorded=list(csv.DictReader((PREVIOUS/'frontier.csv').open()))
    old=next((r for r in recorded if float(r['band'])==band and r['target']=='330'),None)
    search_log=[]
    if old:
        k,beta=int(old['k']),float(old['beta'])
        cert=verify(k,beta,band)
        assert cert
    else:
        # Start close to the previously observed ~12-bin guard. Sample distinct
        # nearby roundings before widening. No global-minimum claim.
        rng=random.Random(label)
        cert=[]
        for guard in (11.68,11.86,12.08,12.32,12.58,12.85,13.25,13.75):
            center=2*math.ceil(guard/(1-band))
            choices=[(center+off, b/64) for off in (0,2,-2)
                     for b in range(2304, int(min(40,guard*math.pi+.15)*64)+1,2)]
            rng.shuffle(choices)
            for k,beta in choices[:240]:
                r=screen(k,beta,0.)[-1]
                margin=k*(1-band)/2-float(r['guard'])
                search_log.append(dict(k=k,beta=beta,guard=r['guard'],margin=margin))
                if margin< -16*k/int(r['grid']):continue
                cert=verify(k,beta,band)
                if cert:break
            if cert:break
        if not cert:
            # A known wider certified family is an admissible fallback.
            wider=min((r for r in recorded if r['target']=='330' and float(r['band'])>band),key=lambda r:int(r['k']))
            k,beta=int(wider['k']),float(wider['beta'])
            cert=verify(k,beta,band)
            assert cert
    ds=design(k,beta,0.)
    for r in cert:
        f=r['factor'];h,q,hi,lo,c=subsets(ds,f)
        r['raw_sha256']=hashlib.sha256(h.tobytes()).hexdigest()
        r['packed_sha256']=hashlib.sha256(c.tobytes()).hexdigest()
        assert np.array_equal(h,ds[0][::16//f]) and np.array_equal(h,h[::-1])
        assert h[len(h)//2]==1 and np.count_nonzero(h[::f])==1
        if old:
            expected=next(z for z in csv.DictReader((PREVIOUS/'frontier-hashes.csv').open()) if z['target']=='330' and float(z['band'])==band and int(z['factor'])==f)
            assert all(r[key]==expected[key] for key in ('raw_sha256','packed_sha256'))
        if f==16:
            out=T/'bandwidth-hardware';out.mkdir(exist_ok=True)
            lanes(c,f).tofile(out/f'{label}.lanes')
            r['lanes_sha256']=hashlib.sha256((out/f'{label}.lanes').read_bytes()).hexdigest()
    write(directory/'cert.csv',cert)
    if search_log:write(directory/'search.csv',search_log)
    print(label,k,beta,flush=True)

if __name__=='__main__':
    labels=list(map(int,sys.argv[1:])) or list(REQUIRED)
    with ProcessPoolExecutor(max_workers=3) as pool:list(pool.map(pick,labels))
