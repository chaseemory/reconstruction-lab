from dataclasses import replace
from filters import *
from spectral_tests import transfer
from fractions import Fraction
from music_reference import reference
def continuous(m):
    # Cubic endpoint estimates for smooth complex H. Use linear chord +
    # measured curvature enlarged by a fourth-derivative bound.
    h=m.h/m.f;n=1<<19;step=m.f/n
    t=2*np.pi*(np.arange(len(h))-(len(h)-1)/2)/m.f
    def z(a):return fft.rfft(a,n)
    H=z(h);B=z(-h*t*t);C=fft.fft(-1j*t*h,n)[:n//2+1]
    # For P=|H|² form P'' exactly at the nodes, with the centering phase cancelling.
    power=abs(H)**2;P2=2*(np.real(B*np.conj(H))+abs(C)**2)
    norm=[float(sum(abs(h)*abs(t)**i)) for i in range(5)]
    from math import comb
    p4=sum(comb(4,j)*norm[j]*norm[4-j] for j in range(5))
    pb=np.arange(int(np.ceil(m.pb/step))+1);sb=np.arange(int(np.floor(m.sb/step)),len(H))
    eps=3e-13*norm[0]
    pad=(max(abs(P2[pb]))+p4*step**2/8)*step**2/8+eps*4
    upper=max(np.sqrt(max(power[pb])+pad)-1,1-np.sqrt(min(power[pb])-pad))
    stop=max(abs(H[sb]))+(max(abs(B[sb]))+norm[4]*step**2/8)*step**2/8+eps
    return dict(name=m.name,pass_envelope_db=db(upper),stop_envelope_db=db(stop),fft_amplitude_allowance=eps,step=step)
def main():
    rng=np.random.default_rng(921);rows=[];bounds=[];test=[];uncert=[];quant=[];nz=[]
    for name,m in banks().items():
        if name!='Standard':bounds.append(continuous(m))
        n=512;x=rng.uniform(-.3,.3,n)
        for fs in (44100,48000):
            y=render(m,x,fs);Z=fft.rfft(x);ideal=signal.resample(x,16*n)
            def prediction(model):
                z=transfer(model,n);v=np.arange(len(z));ix=v%n;fold=np.minimum(ix,n-ix)
                weights=np.where(ix>n//2,np.conj(Z[fold]),Z[fold])*16
                # At the original Nyquist bin the ideal Fourier interpolant divides
                # one real amplitude equally between the +/- signs.
                z[n//2]+=.5
                return ideal+fft.irfft(z*weights,n=16*n)
            # Prior compensated FFT requires power-of-two and no overlapping taps.
            if name=='Standard':
                from exact_vi import evaluate
                a,l=evaluate('Standard',16,x,None,'packed');e=(y-a)-l
            else:e=y-prediction(m)
            rows.append(dict(name=name,fs=fs,prediction_rms=rms(e),prediction_peak=max(abs(e)),original_peak=max(abs(y[::16]-x)),exact_original_count=sum(y[::16]==x),input_frames=n))
            if name not in ('Standard','SoX'):
                native_out=native(m,x,fs)
                for i in (0,7,8,31,1023,2661):
                    p=i%m.f;j=i//m.f
                    expected=sum(Fraction(float(c))*Fraction(float(x[(j-a)%n])) for a,c in enumerate(m.h[p::m.f]))
                    rounded=Fraction(float(expected))
                    observed=Fraction(float(native_out[i]))
                    test.append(dict(name=name,fs=fs,position=i,exact_dot_error=float(observed-expected),ideal_output_rounding=float(rounded-expected),arithmetic_vs_rounded=float(observed-rounded)))
                if fs==48000 and name in ('sharp-L','slow-L','sharp-M','slow-M'):
                    # Illustration of one signed 24-bit custom bank at an explicit scale.
                    hq=np.rint(m.h/2*2**23)/2**22
                    yq=prediction(replace(m,h=hq))
                    quant.append(dict(name=name,scale=2,coefficient_max=max(abs(hq-m.h)),rms=rms(yq-y),peak=max(abs(yq-y)),**{k:v for k,v in continuous(replace(m,h=hq)).items() if k!='name'}))
            if name=='SoX':
                xq=np.rint(x*2**31)*2**-31
                z=fft.rfft(xq);delta=xq-x
                yq=native(m,xq,fs)
                rows[-1].update(input_q32_rms=rms(delta),same_output_q32=max(abs(yq-y)),output_lattice_lsb=max(abs(y*2**31-np.rint(y*2**31))))
        if name in ('sharp-M','slow-M'):
            l=banks()[name[:-1]+'L'];a=fft.rfft(l.h,1<<19);b=fft.rfft(m.h,1<<19)
            uncert.append(dict(kind='magnitude-pair',name=name,max_magnitude_change=max(abs(abs(a)-abs(b)))/8))
    # Direct continuous two-sided Fourier sum including nonzero native Nyquist
    # validates phase advance and the 8→16 lattice convention.
    x=rng.uniform(-.3,.3,96);Z=fft.rfft(x)/len(x);Z[1:-1]*=2
    for d in (0.,5.37,47.):
        y=lift(x,8,d)
        for i in (0,1,56,103,190):
            exact=np.sum(Z*np.exp(2j*np.pi*np.arange(len(Z))*(i/2+d)/len(x))).real
            nz.append(dict(delay=d,i=i,error=y[i]-exact))
    for name in ('sharp-L','precise-L'):
        m=banks()[name]
        if name=='sharp-L':h=signal.remez(441,[0,.45,.55,4],[1,0],weight=[1,190],fs=8,grid_density=48)*8
        else:h=signal.remez(675,[0,.454,.546,4],[1,0],weight=[1,4],fs=8,grid_density=20)*8
        alt=replace(m,h=h,delay=(len(h)-1)/2)
        y=render(m,x);v=render(alt,x)
        uncert.append(dict(kind='alternate-length-no-DC-constraint',name=name,dc=np.sum(h)/8,**{k:v for k,v in continuous(alt).items() if k!='name'},difference_rms=rms(y-v)))
    save('verification.csv',rows);save('response-envelopes.csv',bounds);save('rational-dots.csv',test);save('lattice-check.csv',nz);save('model-uncertainty.csv',uncert);save('coefficient-rounding.csv',quant)
    assert max(abs(r['error']) for r in nz)<2e-14
    assert max(abs(r['exact_dot_error']) for r in test)<1e-14
    for r in rows:assert r['prediction_peak']<(1e-9 if r['name']=='SoX' else 1e-13),r
    # Reference sine and native Nyquist-cosine checked against high precision.
    import mpmath as mp
    with mp.workprec(224):
        x=np.array([.5,0,-.25,0]*64);hi,lo=reference(x)
        for i in (0,1,17,63,128,2047):
            t=mp.mpf(i)/16
            expected=mp.mpf('.0625')*(1+mp.cospi(t))+mp.mpf('.375')*mp.cospi(t/2)
            assert abs(mp.mpf(hi[i])+mp.mpf(lo[i])-expected)<mp.mpf('2e-29')
if __name__=='__main__':main()
