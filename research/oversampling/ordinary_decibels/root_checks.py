"""Independently bracket reconstructed features from absolute output words."""
from filters import *
import gzip, mpmath as mp
def main():
    with gzip.open(D/'transients.csv.gz','rt') as f:allrows=list(csv.DictReader(f))
    rows=[]
    for name,m in banks().items():
        if name=='Standard':continue # validated at the binary64 floor in VI and VII
        for feature in ('peak','rise0','slope'):
            candidates=[r for r in allrows if r['name']==name and r['band']=='20000' and np.isfinite(float(r.get(feature+'_s') or 'nan'))]
            r=max(candidates,key=lambda r:abs(float(r[feature+'_s'])))
            sh=r['shape'];s=ref.sig(sh,20000);off=int(r['off']);t,order,frac=s.features()[feature]
            assert frac==0
            h=ref.grid(s,off);y=render(m,np.ldexp(np.asarray(h[::16],float),-ref.S))
            # Independently compute Fourier coefficients from the absolute output
            # with the earlier arbitrary-precision mixed-radix FFT.
            from roots import fft as mfft
            with mp.workdps(70):
                z=mfft([mp.mpc(float(v)) for v in y]);z=z[:len(y)//2+1]
                w=[2*mp.pi*j/s.L for j in range(len(z))]
                c=[v*(1 if j in (0,len(z)-1) else 2)*(1j*w[j])**order/len(y) for j,v in enumerate(z)]
                anchor=t+mp.mpf(off)/256;reported=mp.mpf(float(r[feature+'_s']));guess=anchor+reported*48000
                def val(u):return mp.re(sum(v*mp.expj(ww*u) for v,ww in zip(c,w)))
                def der(u):return mp.re(sum(v*1j*ww*mp.expj(ww*u) for v,ww in zip(c,w)))
                # Require a directional crossing around the measured feature and
                # confirm the continuous root independently of the discovery grid.
                dx=mp.mpf('1e-5');left=val(guess-dx);right=val(guess+dx)
                assert left*right<0
                new=mp.findroot(val,guess,df=der,solver='newton',tol=mp.mpf('1e-45'),verify=False)
                delta=(new-anchor)/48000
                rows.append(dict(name=name,feature=feature,shape=sh,off=off,reported_s=float(reported),absolute_fft_s=float(delta),difference_s=float(delta-reported),status=r[feature+'_status']))
    save('root-checks.csv',rows)
if __name__=='__main__':main()
