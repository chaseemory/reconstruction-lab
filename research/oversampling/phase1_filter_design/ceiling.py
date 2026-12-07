"""Refine the rounded-coefficient high-attenuation frontier using a 160-bit FFT."""
import csv,math
import mpmath as mp
import numpy as np
from scipy import optimize,signal
from generate import generate
from temporal import grid
from validate import ev
from sweep import ROOT,DB
def main():
    n,l=4097,4;mp.mp.dps=80
    with (ROOT/'precision_ceiling.csv').open('w') as out:
        wr=csv.writer(out);wr.writerow(['beta','guard_bins','pass_hz','pass_db','stop_db','math_at_worst_pass','math_at_worst_stop','coeff_bound'])
        for beta in (28.125,31,33,35,36,38,40):
            raw=generate(n,l,beta);h=np.array([float(v) for v in raw]);tail=np.array([float(v-q)for v,q in zip(raw,h)])
            size=1<<18;er=np.empty(size//2+1);assert grid(h,n,size,l,er)
            f=np.arange(len(er))/size
            for guard in (10.25,math.ceil((beta/np.pi+.3)*8)/8,13):
                edges=(.125-guard/(n-1),.125+guard/(n-1))
                def peak(mask,t):
                    ix=np.flatnonzero(mask);j=ix[np.argmax(abs(er[ix]))]
                    a=max(f[ix[0]],(j-1)/size);b=min(f[ix[-1]],(j+1)/size)
                    opt=optimize.minimize_scalar(lambda z:-abs(ev(h,n,l,z,t)),bounds=(a,b),method='bounded',options={'xatol':1e-15})
                    return max(((z,ev(h,n,l,z,t)) for z in (a,b,opt.x)),key=lambda v:abs(v[1]))
                p=peak(f<=edges[0],1);s=peak(f>=edges[1],0)
                wr.writerow([beta,guard,edges[0]*192000,DB*abs(p[1]),20*np.log10(abs(s[1])),
                             p[1]+ev(tail,n,l,p[0],0),s[1]+ev(tail,n,l,s[0],0),sum(abs(tail))/l])
if __name__=='__main__':main()
