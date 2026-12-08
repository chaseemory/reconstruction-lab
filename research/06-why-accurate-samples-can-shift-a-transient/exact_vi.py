"""Offline dyadic convolution. Only the analytic reference and ideal taps use two-limb approximations."""
from common_vi import *
from fractions import Fraction
@lru_cache(None)
def library():
    lib=ct.CDLL(str(TMP/'wide.so'));fn=lib.product
    fn.argtypes=[ct.c_char_p,ct.c_size_t,ct.c_char_p,ct.c_size_t,ct.c_void_p];fn.restype=None
    return fn

def dyads(high,low=None):
    parts=[list(map(float.as_integer_ratio,map(float,a))) for a in ([high,low] if low is not None else [high])]
    scale=max(d.bit_length()-1 for v in parts for _,d in v)
    vals=[sum(n<<(scale-(d.bit_length()-1)) for n,d in pair) for pair in zip(*parts)]
    return vals,scale

def cycle(x,h):
    L=len(x)
    # Translate each signed limb to an unsigned digit. Undo both constant shifts after cyclic folding.
    a=max(0,-min(x));b=max(0,-min(h))
    width=max(1,((L*(max(x)+a)*(max(h)+b)).bit_length()+7)//8)
    xb=b''.join((v+a).to_bytes(width,'little') for v in x)
    hb=b''.join((v+b).to_bytes(width,'little') for v in h)
    out=ct.create_string_buffer(len(xb)+len(hb));library()(xb,len(xb),hb,len(hb),out)
    view=memoryview(out).cast('B')
    digits=[int.from_bytes(view[i:i+width],'little') for i in range(0,len(view),width)]
    bias=b*sum(x)+a*sum(h)+L*a*b
    return [u+v-bias for u,v in zip(digits[:L],digits[L:])]

@lru_cache(maxsize=200)
def coefficients(profile,f,L,kind):
    h,q,hi,lo,_=bank(profile,f)
    weights,scale=dyads(hi,lo) if kind=='packed' else dyads(h,q if kind=='finite' else None)
    fold=[]
    for p in range(f):
        taps=weights[p::f];row=[0]*L
        for j,v in enumerate(taps):row[(j-PROFILES[profile][0]//2)%L]+=v
        fold.append(row)
    return fold,scale

def evaluate(profile,f,x,xl,kind):
    taps,ctscale=coefficients(profile,f,len(x),kind)
    signal,xscale=dyads(x,xl);scale=ctscale+xscale
    hi=np.empty(len(x)*f);lo=np.empty_like(hi)
    for p,row in enumerate(taps):
        vals=cycle(signal,row)
        for i,v in enumerate(vals):
            # All evaluated nonzero test signals are normal at the binary64 output;
            # Python's integer-to-float conversion uses nearest, ties to even.
            h=math.ldexp(float(v),-scale)
            n,d=h.as_integer_ratio()
            rem=v-(n<<(scale-(d.bit_length()-1))) if n else v
            hi[i*f+p]=h;lo[i*f+p]=math.ldexp(float(rem),-scale)
    return hi,lo

def verify():
    rng=np.random.default_rng(183)
    for name in PROFILES:
        for f in (2,4,8,16):
            x=rng.uniform(-1,1,41);h,l=evaluate(name,f,x,None,'packed')
            _,_,u,v,_=bank(name,f);k=PROFILES[name][0]
            for i in [0,1,17,33,40*f-1]:
                j=i%f
                val=sum((Fraction(float(a))+Fraction(float(b)))*Fraction(float(x[(i//f+k//2-t)%len(x)])) for t,(a,b) in enumerate(zip(u[j::f],v[j::f])))
                assert float(val)==h[i] and float(val-Fraction(h[i]))==l[i]
    print('Independent rational dots matched 60 exact convolution pairs')
if __name__=='__main__':verify()
