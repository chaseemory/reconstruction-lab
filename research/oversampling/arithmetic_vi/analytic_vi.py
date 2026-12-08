"""Audit analytic FP64 rounding near midpoints and exact zeros on the same Fourier lattice."""
from trials import *
from fractions import Fraction
from collections import defaultdict
from metrics import spectral
def safe_value(s,i,f,off,precision):
    # For rational arguments, combine identical cosine terms exactly before evaluation.
    # This preserves analytical zeros such as cos(pi/2) and cancellation of opposite terms.
    t=(Fraction(i,f)-Fraction(off,256))/s.L
    with mp.workdps(precision):
        terms=defaultdict(list)
        def term(angle,c):
            angle%=1
            if angle>Fraction(1,2):angle=1-angle
            if angle>Fraction(1,4):angle=Fraction(1,2)-angle;c=-c
            if angle!=Fraction(1,4) and c:terms[angle].append(c)
        for j,c in zip(s.bins,s.mp_c):
            angle=int(j)*t
            term(angle,mp.re(c));term(angle-Fraction(1,4),-mp.im(c))
        return float(mp.fsum(mp.fsum(co)*mp.cospi(mp.mpf(2*a.numerator)/a.denominator) for a,co in terms.items()))
def corrected(s,h,l,f,off):
    gap=np.abs(np.nextafter(h,np.where(l<0,-np.inf,np.inf))-h)*.5
    # Covers the two-limb complex-amplitude representation and 256-bit recurrence error.
    tolerance=sum(abs(s.c))*2**-96
    uncertain=np.flatnonzero(gap-abs(l)<=tolerance)
    y=h.copy()
    for i in uncertain:
        v=safe_value(s,int(i),f,off,115)
        w=safe_value(s,int(i),f,off,210)
        if v!=w:
            # Rare exact algebraic zeros not eliminated by angle symmetries: check the
            # rational Fourier polynomial modulo the relevant cyclotomic polynomial.
            if max(abs(v),abs(w))>1e-90 or not algebraic_zero(s,int(i),f,off):raise ArithmeticError((s.name,i,v,w))
            w=0.
        y[i]=w
    return y,len(uncertain)
def algebraic_zero(s,i,f,off):
    import math
    t=(Fraction(i,f)-Fraction(off,256))/s.L
    n=math.lcm(t.denominator,4)
    if n>20000:return False
    def frac(v):
        sign,man,exp,_=v._mpf_
        return (-1 if sign else 1)*Fraction(man)*Fraction(2)**exp
    poly=[Fraction(0)]*n
    for j,c in zip(s.bins,s.mp_c):
        a=int(j)*t.numerator*(n//t.denominator)
        re,im=frac(mp.re(c)),frac(mp.im(c))
        poly[a%n]+=re;poly[-a%n]+=re
        poly[(n//4+a)%n]+=im;poly[(n//4-a)%n]-=im
    @lru_cache(None)
    def cyclo(m):
        v=[-1]+[0]*(m-1)+[1]
        for d in range(1,m):
            if m%d:continue
            q=cyclo(d);quot=[0]*(len(v)-len(q)+1)
            for j in range(len(quot)-1,-1,-1):
                c=v[j+len(q)-1];quot[j]=c
                if c:
                    for k,a in enumerate(q):v[j+k]-=a*c
            v=quot
        return v
    q=cyclo(n)
    for j in range(n-len(q),-1,-1):
        c=poly[j+len(q)-1]
        if c:
            for k,v in enumerate(q):poly[j+k]-=c*v
    return not any(poly)
def main():
    out=[];seen=set()
    for p in ['Standard','Light','Intense']:
        for co in ['corpus','hold','edge']:
            for path in sorted((D/'cases'/co/p).glob('*.npz')):
                with np.load(path) as z:
                    sh=str(z['shape'][0]);b=float(z['hz'][0]);offs=np.unique(z['off'])
                s=signal(sh,int(b),p);feat=s.features()
                for off in offs:
                    key=(sh,b,int(off))
                    if key in seen:continue
                    seen.add(key);h,l=s.grid(s.L*16,int(off))
                    y,count=corrected(s,h,l,16,int(off))
                    delta=y-h
                    for f in (2,4,8,16):
                        step=16//f;e=(y[::step]-h[::step])-l[::step];r=lab.Residual(e,s.L);v=lab.temporal(s,feat,int(off),r)
                        out.append(dict(shape=sh,hz=b,off=off,f=f,checked=len(e),flagged_at_16=count,changed=int(np.count_nonzero(delta[::step])),max_change=max(abs(delta[::step])),rms=np.sqrt(np.mean(e**2)),**v))
    save('analytic-rounding.csv',out)
if __name__=='__main__':main()
