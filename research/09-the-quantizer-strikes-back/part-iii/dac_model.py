"""An illustrative smooth magnitude matching the ESS 64FS typical pass/stop landmarks."""
from runtime3 import *
from design import db
def main():
    # Continuous Butterworth-form squared magnitude, with noninteger shape exponent, fitted to two points.
    # Treat the digital output as the already-delivered native baseband; do not synthesize DAC images.
    R=(10**6.1-1)/(10**.3-1)
    exponent=np.log(R)/np.log(.68/.45)
    rows=[]
    for label,fs,b,s in candidates():
        if fs<700000 or not len(s):continue
        x=stimulus('multitone',262144,fs,b)
        for tag,coeff in [('shaped',s),('unshaped',np.empty((0,4)))]:
            y=Quant(coeff,b,4,seed=127).process(x)[0];h,l=residual(x,y,b);fr,ps=psd(h,l,fs)
            mag=1/(1+(10**.3-1)*(fr/(.45*fs))**exponent)
            rows.append(dict(policy=label,fs=fs,bits=b,case=tag,exponent=exponent,source_pass=.45*fs,source_stop=.68*fs,
                fullband_before=db(sum(ps)*fr[1]),fullband_after=db(sum(ps*mag)*fr[1]),
                ultrasound_after=db(sum((ps*mag)[fr>40000])*fr[1])))
    save('dac-illustration.csv',rows)
if __name__=='__main__':init_large();main()
