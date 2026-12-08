"""Regenerate the exact bytes and replay nominal and extended continuous bounds."""
from shared import HERE,load
from certify import verify,LIMIT
from common import design,subsets
from kernel import lanes
import hashlib

def digest(a):return hashlib.sha256(a.tobytes()).hexdigest()
def main():
    for path in sorted((HERE/'designs').glob('*/cert.csv')):
        r=load(path);k=int(r[0]['k']);b=float(r[0]['beta']);ds=design(k,b)
        for s in r:
            f=int(s['factor']);h,_,_,_,c=subsets(ds,f)
            assert digest(h)==s['raw_sha256'] and digest(c)==s['packed_sha256']
            if f==16:assert digest(lanes(c,f))==s['lanes_sha256']
        for band in {float(r[0]['band']),float(load(path.parent/'usable.csv')[0]['band'])}:
            rows=verify(k,b,band)
            assert len(rows)==4 and max(max(row['pass_bound'],row['stop_bound']) for row in rows)<=LIMIT
        print(path.parent.name,flush=True)
if __name__=='__main__':main()
