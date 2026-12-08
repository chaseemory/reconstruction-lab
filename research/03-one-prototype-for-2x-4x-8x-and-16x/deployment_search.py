"""Search for a shared beta using strictly rounded-bank packing as actually consumed."""
from study import *
from scipy import fft
def effective_delta(h,f):
    # With binary64 p=a+b and q=a-b the effective a,b are (p±q)/2.
    # Error-free TwoSum recovers the exact dyadic difference from each raw tap.
    delta=np.zeros_like(h);mid=len(h)//2
    for phase in range(1,f//2):
        i=np.arange(f-phase,mid,f);j=np.arange(phase,mid,f)
        plus=h[i]+h[j];minus=h[i]-h[j]
        for ix,v in [(i,minus),(j,-minus)]:
            total=plus+v;z=total-plus;lo=(plus-(total-z))+(v-z)
            d=(.5*total-h[ix])+.5*lo
            delta[ix]=delta[-1-ix]=d
    return delta
def run():
    rows=[]
    for b in BETAS:
      for f in F:
        h=taps(b,f);d=effective_delta(h,f)
        e=np.fromfile(T/(stem(b)+f'-{f}.grid'),'<f8');M=2*(len(e)-1)
        z=np.zeros(M);z[:len(h)]=d/f
        e+=fft.rfft(np.roll(z,-(len(h)//2))).real
        rows.append(dict(beta=b,factor=f,**spectrum(h,f,e,11.5)))
    table('deployment-sweep',rows)
    # Single beta minimizing the largest passband deviation in any deployed factor.
    score=lambda b:max(r['pass_bound'] for r in rows if r['beta']==b)
    shared=min(BETAS,key=score)
    best={str(f):min((r for r in rows if r['factor']==f),key=lambda r:r['pass_bound'])['beta'] for f in F}
    (D/'deployment-choices.json').write_text(json.dumps(dict(shared=shared,independent=best),indent=2)+'\n')
if __name__=='__main__':run()
