from filters import *
from spectral_tests import transfer
import importlib.util
spec=importlib.util.spec_from_file_location("ordinary_transients",D/"transients.py")
transients=importlib.util.module_from_spec(spec);spec.loader.exec_module(transients)
from dataclasses import replace
from fractions import Fraction
def main():
    rows=[];align=[];fixed=[];checks=[]
    for sh,bw in [('background',5000),('asymmetric',18000),('pair',20000),('edge-rich',23500),('hold3',1000)]:
        s=ref.sig(sh,bw);feat=s.features();n=s.L;idx=np.arange(8*n+1);fold=abs((idx+n//2)%n-n//2);w=idx/n
        for off in (7,44,160):
            h=ref.grid(s,off);hi=np.ldexp(np.asarray(h,float),-ref.S);x=hi[::16].copy()
            gold=np.zeros(n//2+1,complex);gold[s.bins]=s.c*np.exp(-1j*s.omega*off/256)*8*n
            gold[0]*=2
            weights=gold[fold].copy();weights[idx%n>n//2]=np.conj(weights[idx%n>n//2])
            for name,m in banks().items():
                if name=='Standard':continue
                er=transfer(m,n);base=er[:n//2+1]+1
                zmag=(abs(base)-1)*gold
                mag=np.zeros(len(idx),complex);mag[:len(base)]=zmag
                phase=np.zeros_like(mag);phase[:len(base)]=(base-abs(base))*gold
                images=weights*er;images[:len(base)]=0
                time_parts=[fft.irfft(z) for z in (mag*(w<=14/48),mag*(w>14/48),phase,images)]
                y=render(m,x);e=ref.residual(lattice(y),ref.S,h);model=sum(time_parts);err=e-model
                for group,part in zip(['amplitude_to14k','amplitude_above14k','phase','images','prediction','actual-minus-prediction','actual'],[*time_parts,model,err,e]):
                    sp,r=spectral(s,part);featrow=ref.lab.temporal(s,feat,off,r);transients.overs={}
                    status=transients.fourier_features(s,feat,off,hi+part,featrow)
                    rows.append(dict(name=name,shape=sh,band=bw,off=off,stage=group,rms=rms(part),peak=max(abs(part)),d1=sp['d1_relative'],d2=sp['d2_relative'],d3=sp['d3_relative'],crest_s=featrow.get('peak_s'),crest_linear_s=featrow.get('peak_linear_s'),slope_s=featrow.get('slope_s'),cross_s=featrow.get('rise0_s'),crest_status=status['peak']))
                if name.endswith('-M'):
                    omega=np.linspace(0,.4,8192)*2*np.pi/8
                    H=signal.freqz(m.h,worN=omega)[1];fit=-np.polyfit(omega,np.unwrap(np.angle(H)),1)[0]
                    for tag,d in [('DC',m.delay),('least-squares linear phase through 0.4 Fs',fit),('impulse energy centroid',np.average(np.arange(len(m.h)),weights=m.h**2))]:
                        v=render(m,x,alt=(d-m.delay)/8);eu=ref.residual(lattice(v),ref.S,h)
                        _,r=spectral(s,eu);vr=ref.lab.temporal(s,feat,off,r);transients.overs={}
                        stat=transients.fourier_features(s,feat,off,v,vr)
                        align.append(dict(name=name,shape=sh,off=off,convention=tag,bulk_frames=d/8,wave_rms=rms(eu),crest_s=vr['peak_s'],fwhm_s=vr['fwhm_s'],status=stat['peak']))
                if name=='SoX':
                    xq=np.rint(x*2**31)*2**-31
                    # Use actual coefficient banks, direct polyphase convolution and the same bulk delay.
                    linear=replace(m,name='factorized');float_y=render(linear,x);from_q=render(linear,xq)
                    quant=np.rint(from_q*2**31)*2**-31
                    fixed.append(dict(shape=sh,off=off,input_conversion_rms=rms(from_q-float_y),final_q32_rms=rms(quant-from_q),arithmetic_and_tie_codes=np.count_nonzero(quant!=y),max_code_distance=max(abs(quant-y))*2**31,total_actual_minus_float=rms(y-float_y)))
    for scale in (44100,48000):
        for name,m in banks().items():
            n=8192
            for hz in (1000,10000,15000,18000,20000):
                k=round(hz*n/scale);x=.5*np.cos(2*np.pi*k*np.arange(n)/n+.31)
                y=render(m,x,scale);v=fft.rfft(y);v/=len(y)/4
                checks.append(dict(name=name,rate=scale,hz=k*scale/n,amplitude=abs(v[k]),phase=np.angle(v[k])-.31,image=max(abs(v[n-k::n]))))
    save('mechanisms.csv',rows);save('alignment.csv',align);save('sox-rounding.csv',fixed);save('coherent-tones.csv',checks)
if __name__=='__main__':main()
