"""An explicit binary64 peaking equalizer before or after interpolation."""
from experiments import *
from copy import copy
def biquad(rate):
    w=2*math.pi*2400/rate;alpha=math.sin(w)/(2*.8);A=10**(4/40);a0=1+alpha/A
    return [(1+alpha*A)/a0,-2*math.cos(w)/a0,(1-alpha*A)/a0,-2*math.cos(w)/a0,(1-alpha/A)/a0]
def transfer(s,c,rate):
    target=copy(s);amps=[]
    for j,a in zip(s.bins,s.mp_c):
        z=mp.expj(-2*mp.pi*int(j)*48000/(s.L*rate))
        amps.append(a*(c[0]+c[1]*z+c[2]*z*z)/(1+c[3]*z+c[4]*z*z))
    target.mp_c=amps;target.c=np.array(list(map(complex,amps)));return target
def dp(a,coef):
    b0,b1,b2,a1,a2=coef;s=t=0.;prev=None
    for rep in range(128):
        out=np.empty(len(a))
        for i,x in enumerate(a):
            y=math.fma(b0,x,s);s=math.fma(-a1,y,math.fma(b1,x,t));t=math.fma(-a2,y,b2*x);out[i]=y
        if prev is not None and np.array_equal(out.view('u8'),prev.view('u8')):return out,True
        prev=out
    return out,False
def words(a):return np.array([rn(n,d.bit_length()-1-S) for n,d in (float(x).as_integer_ratio() for x in a)],object)
def interpolate(h,method):
    if method=='outside':return words(vi.render(np.ldexp(np.array(h[::16],float),-S),'Standard',16,'outside'))
    # h[::16] can represent an already rounded DSP output.
    return result(h,1490,44.5625,16,method)[0]
def main():
    rows=[]
    for sh,bw in [('asymmetric',20000),('background',5000),('hold4',19500)]:
        s=sig(sh,bw)
        for off in (7,44,160):
            h=grid(s,off)
            for order in ('before','after'):
                rate=48000 if order=='before' else 768000;cf=biquad(rate);ref=transfer(s,cf,rate);ideal=grid(ref,off)
                # Hold4's nearly full-scale carrier receives <4 dB at its frequency; avoid clipping tests.
                scaled=0
                if max(abs(ideal))>=1<<S:
                    s=copy(s);s.mp_c=[v/2 for v in s.mp_c];s.c=s.c/2;h=grid(s,off);ref=transfer(s,cf,rate);ideal=grid(ref,off);scaled=1
                if order=='before':
                    hx=h.copy();pre,repeats=dp(np.ldexp(np.array(h[::16],float),-S),cf);hx[::16]=words(pre)
                else:hx=h
                for method in ('outside','q66x88'):
                    y=interpolate(hx,method)
                    if order=='after':
                        post,repeats=dp(np.ldexp(np.array(y,float),-S),cf);y=words(post)
                    e=residual(y,S,ideal);v,_=__import__('metrics').spectral(ref,e)
                    rows.append(dict(shape=sh,hz=bw,off=off,peq=order,method=method,input_halved=scaled,rms=v['wave_rms'],peak=v['wave_peak'],period_repeats=int(repeats),d1=v['d1_relative'] if repeats else '',d2=v['d2_relative'] if repeats else ''))
    save('peq-order.csv',rows)
if __name__=='__main__':main()
