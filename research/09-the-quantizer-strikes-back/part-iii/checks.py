"""Independent continuous guard certificate, high precision quadrature and pole / zero audit."""
from stability import *
from measure import flat
from certificates import interval
import mpmath as mp
from scipy.special import roots_legendre
from fractions import Fraction
from runtime3 import candidates
def main():
    rows=[];sens=[];mp.mp.dps=85;factors={}
    for name,fs,b,s in candidates():
        if not len(s):continue
        k=(fs,s.tobytes())
        if k not in factors:
            eff=[]
            for B,C,A,D in s:
                vals=list(map(lambda v:mp.mpf(float(v)),[B-A,C-D,A,D]))
                u,v,a,d=vals;eff.append([u+a,v+d,a,d])
            def integ(order):
                x,w=roots_legendre(order);powers=[]
                for freq in (x+1)*10000:
                    z=mp.exp(-2j*mp.pi*float(freq)/fs)
                    h=mp.fprod(((c*z+b0)*z+1)/((d*z+a)*z+1) for b0,c,a,d in eff)
                    powers.append(abs(h)**2)
                return float(10*mp.log10(mp.fdot(powers,w)/2))
            f=np.unique(np.r_[np.linspace(0,fs/2,262145),40000])
            # Prior interval utility includes a generous expansion on each SOS numerator.
            q1,q2=integ(160),integ(320)
            e=np.array([[float(v) for v in row] for row in eff])
            factors[k]=dict(audio_quad_gain=q2,quadrature_delta_db=q2-q1,guard_bound=interval(e,f[f<=40000],fs),
                peak_bound=interval(e,f,fs),max_pole_radius=max(abs(z) for row in s for z in np.roots([1,*row[2:]])),
                represented_delta_max=max(abs(float(Fraction(B-A)-(Fraction(B)-Fraction(A)))) for B,C,A,D in s))
        info=dict(policy=name,fs=fs,bits=b,**factors[k])
        rows.append(dict(**info,predicted_dbfs=flat(fs,b)+info['audio_quad_gain']))
        for q in [20,28,36,44,52]:
            se=s.copy()
            for j,(B,C,A,D) in enumerate(se):
                u,v,a,d=np.rint(np.ldexp([B-A,C-D,A,D],q))*2.**-q
                se[j]=[u+a,v+d,a,d]
            m=metrics(se,fs,2048)
            sens.append(dict(policy=name,fs=fs,bits=b,frac_bits=q,predicted_dbfs=flat(fs,b)+m['audio_gain'],peak=m['peak'],guard=m['g40000']))
        save('verification.csv',rows);save('sensitivity.csv',sens)
if __name__=='__main__':main()
