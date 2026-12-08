"""Determine how much additional bandwidth the identical packed coefficients certify."""
from shared import *
from certify import verify
from search import screen
import math
def run(label):
    root=HERE/'designs'/str(label)
    r=load(root/'cert.csv')[0];k=int(r['k']);b=float(r['beta'])
    row=screen(k,b,0.,pad=32)[-1]
    estimate=(1-2*row['guard']/k)*10000
    # One grid interval either side of the edge is <= 0.04 percentage points here.
    upper=math.ceil(estimate+2*16*10000/int(row['grid']))
    for edge in range(min(9999,upper),label-1,-1):
        cert=verify(k,b,edge/10000)
        if cert:
            for z in cert:z['edge_label']=edge
            write(root/'usable.csv',cert)
            print(label,edge,k,flush=True)
            return
    raise AssertionError(label)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=2) as pool:list(pool.map(run,map(int,sys.argv[1:])))
