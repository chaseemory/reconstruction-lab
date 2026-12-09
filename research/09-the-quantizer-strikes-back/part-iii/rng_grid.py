"""Exact conditional moments for two ideal independent uniform integer draws on the SplitMix output grid."""
from fractions import Fraction as F
from math import ceil
from runtime3 import *
from free_qual import selected
def triangle(M,low,high):
    a=max(1-M,low);b=min(high,M-1)
    if a>b:return 0
    def integers(l,h):return (h-l+1)*(l+h)//2 if h>=l else 0
    return (b-a+1)*M+integers(a,min(-1,b))-integers(max(0,a),b)
def moment(M,u):
    counts=[triangle(M,ceil(M*(j-F(1,2)-u)),ceil(M*(j+F(1,2)-u))-1) for j in range(-1,3)]
    assert sum(counts)==M*M
    return [sum(F(c,M*M)*(j-u)**n for j,c in zip(range(-1,3),counts)) for n in [1,2]]
def main():
    rows=[];impl=[]
    for prec in [4,8,12,16,24,32]:
        M=1<<prec
        for phase in [F(0),F(1,2),F(1,3),F(1,2*M),F(1,4*M),F(3,4*M)]:
            mean,m2=moment(M,phase)
            rows.append(dict(draw_bits=prec,fraction=str(phase),mean_lsb_exact=str(mean),mean_lsb=float(mean),second_lsb2_exact=str(m2),
                             variance_lsb2_exact=str(m2-mean**2)))
    for name,fs,b,s in list(candidates())+list(selected()):
        if not len(s):continue
        # Exact ratio arithmetic at z=1 for the stored recurrence.
        dc=F(1)
        for B,C,A,D in s:
            den=1+F(float(A))+F(float(D));dc*=1+(F(float(B-A))+F(float(C-D)))/den
        bound=abs(float(dc))*2.**(-33)*2.**(1-b)
        impl.append(dict(policy=name,fs=fs,bits=b,stored_dc_gain=float(dc),constant_innovation_bias_bound_dbfs=20*np.log10(bound) if bound else '-inf',
            per_channel_pair_period_frames=str(2**63),period_years=2**63/(fs*365.25*86400)))
    save('rng-grid.csv',rows);save('rng-dc.csv',impl)
if __name__=='__main__':main()
