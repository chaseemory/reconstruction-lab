"""Independent high-dynamic-range checks for the stronger, gain-capped finalists."""
from sensitivity import *
from certificates import norms
from fractions import Fraction
def main():
    rows=[];rep=[]
    for p in finalists():
        if not p['sos']:continue
        s=p['sos'];fs=p['fs'];b=p['bits']
        diff=[(Fraction(B)-Fraction(A))-Fraction(B-A) for B,C,A,E in s]+[(Fraction(C)-Fraction(E))-Fraction(C-E) for B,C,A,E in s]
        rep.append(dict(fs=fs,bits=b,policy=p['policy'],coefficients=len(diff),inexact_packed_differences=sum(bool(t) for t in diff),max_abs=float(max(map(abs,diff)))))
        if p['policy']!='cap18' or fs<700000:continue
        x=stimulus('multitone',2**19,fs,b);h,l=residual(x,Quant(s,b).process(x)[0],b);f,v=psd(h,l,fs)
        # Filter in the Fourier domain by linear convolution with an independent long Kaiser FIR.
        ft=signal.firwin(32769,20000,fs=fs,window=('kaiser',54))
        time=signal.oaconvolve(h[:,0],ft,mode='valid')+signal.oaconvolve(l[:,0],ft,mode='valid')
        rows.append(dict(fs=fs,bits=b,order=p['n'],fs_measured=bands(f,v)['audible'],fir_estimate=db(np.mean(time*time)),full=db(np.mean(h*h))))
    save('deep-meter.csv',rows);save('packed-differences.csv',rep)
if __name__=='__main__':main()
