"""Independent continuous protected-band derivative checks on the actual native residual words."""
from fixtures import *
from observe import *
from banks import table
from functools import lru_cache
mp=vi.mp
S=240
def integer(v):
    a,b=float(v).as_integer_ratio();power=b.bit_length()-1
    if power<=S:return a<<(S-power)
    # Sub-Q240 values are below all reported measurement floors.
    return round(Fraction(a<<S,b))
from fractions import Fraction
def kernel(coordinate,fs,order,lo,hi,digits):
    with mp.workdps(digits):
        a=2*mp.pi*19400/fs;c=2*(mp.pi*60/fs)**2
        u=mp.mpf(coordinate)-lo;osc=mp.expj(a*u);rotation=mp.expj(-a)
        env=mp.exp(-c*u*u);advance=mp.exp(c*(2*u-1));ratio=mp.exp(-2*c)
        out=[]
        for _ in range(lo,hi):
            if abs(u)<mp.mpf('1e-8'):
                val=mp.diff(lambda v:(a/mp.pi)*mp.sinc(a*v)*mp.exp(-c*v*v),u,order)
            else:
                sn,cs=osc.imag,osc.real
                base=sn/u
                if order==0:val=base
                elif order==1:val=a*cs/u-sn/u**2-2*c*u*base
                else:val=-a*a*base-2*a*cs/u**2+2*sn/u**3-4*c*u*(a*cs/u-sn/u**2)+(4*c*c*u*u-2*c)*base
                val*=env/mp.pi
            out.append(int(mp.nint(val*16**order*2**S)))
            u-=1;osc*=rotation;env*=advance;advance*=ratio
    return out
def main():
    init_large();fs=768000;s=stimulus('background',5000);off=44;h,l=s.grid(1536,off);y=standard(h[::16].copy())
    guard=24576;n=len(y);x=y[np.arange(-8192-guard,n+guard)%n];p,anchors=geometry(s,'protected-audio',fs)
    rows=[];cache={}
    for j,t,m,_,den,_ in anchors:
        if j not in (0,2,4):continue
        loc=(t+off/256)*16
        wt=kernel(loc,fs,m,-guard,n+guard,82)
        repeated=kernel(loc,fs,m,-guard,n+guard,62)
        delta=max(abs(a-b) for a,b in zip(wt,repeated))*2.**-S
        for bits in (24,32):
            for name,sos,*_ in candidates(fs,bits):
                if name not in ('flat','deep','retune360','free18n48','reach400R'):continue
                key=(name,bits)
                if key not in cache:
                    hi,lo,_=encode(x,name,sos,bits,11);hi=hi[8192:];lo=lo[8192:]
                    q=[integer(a)+integer(b) for a,b in zip(hi,lo)]
                    e=hi+lo;g=transfer('protected-audio',fft.rfftfreq(len(e),1/fs),fs)
                    result=fft.irfft(fft.rfft(e)*g)
                    cache[key]=q,result
                q,result=cache[key]
                gold=float(sum(a*b for a,b in zip(q,wt))*2.**(-2*S));idx=int(np.floor(loc))
                approx=result[guard+idx+np.arange(-9,11)]@interpolation_weights(loc-idx,m)
                rows.append(dict(rate=fs,bits=bits,shape='background',off=off,seed=11,name=name,feature=LABELS[j],order=m,
                                 direct_convolution=gold,fft_local=approx,absolute_difference=abs(gold-approx),
                                 equivalent_timing_difference_s=abs(gold-approx)/abs(den)/48000,weight_precision_difference=delta))
    table('high-projection.csv',rows)
if __name__=='__main__':main()
