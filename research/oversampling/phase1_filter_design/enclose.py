"""Enclose off-grid excursions using the FIR derivative bound and local differences."""
import json,math,csv
import numpy as np
from temporal import grid
from sweep import ROOT,DB
def enclosure(values,hnorm,step_degree):
    # Newton forward interpolation at u in [0,1]. Its linear term is a convex
    # combination of the endpoints. |binomial(u,k)| <= 1/(4k) for k>=2.
    order=16
    def forward(v,count):
        out=np.maximum(abs(v[:count]),abs(v[1:count+1]))
        d=np.diff(v)
        for k in range(2,order):
            d=np.diff(d)
            out+=abs(d[:count])/(4*k)
        return max(out)
    cells=len(values)-1;split=cells//2
    local=max(forward(values,split),forward(values[::-1],cells-split))
    # Each m-th derivative term is bounded using its centered harmonic index.
    remainder=hnorm*step_degree**order/(4*order)
    # Conservative envelope for final binary64 rounding and subtraction in the
    # differences. MPFR grid accumulation at 160 bits is smaller in these runs.
    arithmetic=max(abs(values))*np.finfo(float).eps*(2**order)+1e-30
    return local+remainder+arithmetic
def main():
    with (ROOT/'continuous_bounds.csv').open('w') as f:
        wr=csv.writer(f);wr.writerow(['name','bins','pb_peak_linear_grid','pb_upper_linear','pb_upper_db','sb_peak_grid','sb_upper','attenuation_lower_db','mp_grid_bits'])
        for row in json.loads((ROOT/'coefficients/manifest.json').read_text()):
            l,n=row['l'],row['n']
            if row['beta']!=35 and (l,n)!=(4,16385):continue
            h=np.fromfile(ROOT/f"coefficients/{row['name']}.f64",'<f8')
            size=64*(n-1);r=np.empty(size//2+1);assert grid(h,n,size,l,r)
            guard=(11.5 if row['beta']==35 else 10.25)*size/(n-1)
            assert guard==int(guard)
            k=size//(2*l);g=int(guard)
            pb,sb=r[:k-g+1],r[k+g:]
            bound=lambda v:enclosure(v,sum(abs(h))/l,math.pi*(n-1)/size)
            a,b=bound(pb),bound(sb)
            wr.writerow([row['name'],size,max(abs(pb)),a,-DB*np.log1p(-a),max(abs(sb)),b,-20*np.log10(b),160])
if __name__=='__main__':main()
