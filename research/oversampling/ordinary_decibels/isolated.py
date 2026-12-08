"""Isolated sinc-squared pulse, analytic tails throughout every native dot."""
from filters import *
import mpmath as mp
def calc(t,b,off):
    with mp.workprec(195):
        v=b*(mp.mpf(t)-mp.mpf(off)/256)/48000
        return (mp.sinpi(v)/(mp.pi*v))**2/2 if v else mp.mpf('.5')
def main():
    rows=[]
    for bw in [14000,20000,23500]:
        for off in [0,44,128,191]:
            # Generate complete native history with recurrence-equivalent sine
            # values indexed by the exact rational argument's periodic numerator.
            from math import gcd
            period=96000//gcd(96000,bw)
            with mp.workprec(195):
                sine=[mp.sinpi(mp.mpf(bw)*(j-mp.mpf(off)/256)/48000) for j in range(period)]
                def point(j):
                    den=mp.pi*bw*(j-mp.mpf(off)/256)/48000
                    return float(.5*(sine[j%period]/den)**2) if den else .5
                lo=-8192;xx=np.array([point(j) for j in range(lo,-lo)])
                ts=np.arange(-128,129)/16
                v=[calc(float(t),bw,off) for t in ts];hi=np.array([float(z) for z in v]);tail=np.array([float(z-a) for z,a in zip(v,hi)])
            for name,m in banks().items():
                results=[]
                for half in (2048,8192):
                    z=xx[8192-half:8192+half];y=render(m,z)
                    results.append(y[half*16-128:half*16+129])
                er=(results[-1]-hi)-tail
                rows.append(dict(name=name,band=bw,off=off,rms=rms(er),peak=max(abs(er)),guard_change=max(abs(results[0]-results[1]))))
    save('isolated.csv',rows)
if __name__=='__main__':main()
