"""Measure sampled subsets and independent factor-specific shape optimization."""
import csv,json
import numpy as np
from sweep import ROOT,prototype
from temporal import grid
from generate import generate
import mpmath as mp
def main():
    P=ROOT/'coefficients'
    with (ROOT/'reuse.csv').open('w')as out:
        w=csv.writer(out);w.writerow(['n4','n2','identical_f64','max_abs_difference','delay_input_frames','active_2x','center','max_branch_gain_error'])
        for n in (8193,16385,32769):
            h=np.fromfile(P/f'L4-N{n}-B35.f64','<f8')[::2]
            m=len(h);q=np.fromfile(P/f'L2-N{m}-B35.f64','<f8')
            mp.mp.dps=50
            w.writerow([n,m,np.array_equal(h.view('u8'),q.view('u8')),max(abs(h-q)),(m-1)/4,
                        np.count_nonzero(q[1::2]),q[m//2],max(float(abs(sum(map(mp.mpf,q[p::2]))-1))for p in range(2))])
    with (ROOT/'factor_specific.csv').open('w') as out:
        w=csv.writer(out);w.writerow(['factor','n','beta','guard_bins','ripple_db','attenuation_db'])
        mp.mp.dps=60
        for l,n in ((2,2049),(4,4097)):
            for b in (34,34.5,35,35.25,35.5,35.75,36):
                h=np.array(list(map(float,generate(n,l,b))))
                size=64*(n-1);er=np.empty(size//2+1);assert grid(h,n,size,l,er)
                k=size//(2*l);g=736
                w.writerow([l,n,b,g/64,max(abs(er[:k-g+1]))*20/np.log(10),-20*np.log10(max(abs(er[k+g:])))])
if __name__=='__main__':main()
