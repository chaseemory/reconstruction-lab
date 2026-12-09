from runtime3 import *
from pathlib import Path
import os
def meter(n,fs,fixture,buf=None):
    path=os.getenv('IX3_METER','/tmp/ix3/meter')
    return subprocess.check_output([path,str(n),str(fs),str(fixture)],input=buf).decode().split()
def main():
    init_large();fixture=[];rows=[];wideinput=[]
    for n in [4096,16384]:
        for target in [-450,-480,-500,-520,-560,-600,-650,-700,-750,-800,-999]:
            result=meter(n,768000,target)
            fixture.append(dict(n=n,target_dbfs=target if target!=-999 else 'empty',carrier_dbfs_peak=-125,measured_dbfs=result[0],mean=result[1]))
    save('reference-meter.csv',fixture)
    for name,fs,b,s in candidates():
        if name not in ('deep','bounded18n32','bounded18n48','shelf18','shelf24','shelf36') or fs not in (384000,768000) or not len(s):continue
        x=stimulus('multitone',65536,fs,b)
        for mode in ['split','double-double']:
            if mode=='split':y,_=Quant(s,b,4,seed=31).process(x)
            else:y,_=extended(s,x,b,31,0)
            h,l=residual(x,y,b);buf=np.stack([h[:,0],l[:,0]],axis=1).tobytes()
            for n in ([4096,16384,65536] if name.startswith('shelf') else [4096,16384]):
                val,mean,blocks=meter(n,fs,0,buf)
                rows.append(dict(policy=name,fs=fs,bits=b,mode=mode,n=n,blocks=blocks,stationary_dbfs=val,exact_record_mean=mean))
        save('reference-runtime.csv',rows)
    adapter()
def adapter():
    wideinput=[]
    # Exact centered dyadic code input, Qf where f denotes fractional bits.
    # Use a channel at 0.5 full scale, and choose a dither-cancelled decision threshold.
    # A low limb moves the two equal-FP64 inputs to opposite sides of the very first decision.
    mask=2**64-1
    def r(s):
        z=(s+0x9e3779b97f4a7c15)&mask
        v=((z^(z>>30))*0xbf58476d1ce4e5b9)&mask
        v=((v^(v>>27))*0x94d049bb133111eb)&mask
        return z,(v^(v>>31))>>32
    for threshold_seed in range(100000):
        g,a=r(threshold_seed);g,c=r(g)
        if (a-c)%4096==0:break
    else:raise RuntimeError('no exactly representable threshold')
    for width in [80,88,96,112]:
        for b in [24,32]:
            from fractions import Fraction as F
            d=F(a-c,2**32);rail=2**(b-1);v=(F(rail//2)+F(1,2)-d)/rail
            x=np.full((1,2),float(v))
            delta=[v+F(1,2**width),v-F(1,2**width)]
            assert float(delta[0])==float(delta[1])
            outputs=[]
            for val in delta:
                base=round(val*rail);rem=val*rail-base;hi=float(rem);lo=float(rem-F(hi))
                assert F(hi)+F(lo)==rem
                y,_=encoded(np.zeros((0,4)),np.full_like(x,base),np.full_like(x,hi),np.full_like(x,lo),b,threshold_seed,0)
                outputs.append(int(y[0,0]))
            assert outputs[0]==outputs[1]+1
            wideinput.append(dict(frac_bits=width,bits=b,upper=outputs[0],lower=outputs[1],same_binary64=True))
    save('wide-input.csv',wideinput)
    diagnostic=[]
    s=next(s for name,fs,b,s in candidates() if (name,fs,b)==('deep',768000,32))
    ticks=np.rint(2.**40*np.sin(2*np.pi*np.arange(131072)*31/16384)).astype('i8')
    tiny=np.stack([ticks,-ticks],axis=1)*2.**-96
    dc=np.full_like(tiny,.375);assert np.array_equal(dc+tiny,dc)
    for path,frac in [('direct-Q96',np.ldexp(tiny,31)),('via-binary64',np.zeros_like(dc))]:
        y,_=encoded(s,np.ldexp(dc,31),frac,np.zeros_like(dc),32,31,0)
        h=np.ldexp(y.astype(float),-31)-dc
        data=np.stack([h[:,0],-tiny[:,0]],axis=1).tobytes()
        value,mean,count=meter(16384,768000,0,data)
        diagnostic.append(dict(path=path,frames=len(y),rms_dbfs_relative_to_Q96=value,mean=mean,
                               input_adapter_rms_dbfs=20*np.log10(np.sqrt(np.mean(tiny*tiny))) if path=='via-binary64' else '-inf'))
    save('wide-input-signal.csv',diagnostic)
if __name__=='__main__':
    if '--adapter' in sys.argv:adapter()
    else:main()
