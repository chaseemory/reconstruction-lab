from mechanisms import *
def predict():
    dll=ct.CDLL(str(CACHE/'transfer.so'));fn=dll.transfer;fn.argtypes=[ci,ci,ci,F,F];fn.restype=None
    report=Table('response-prediction.csv',['shape','band','k','shift','points','max_oracle_difference','canonical_max','passband_rms','image_rms','canonical_peak_s','base_only_peak_s','image_only_peak_s','runtime_peak_s','predicted_wave_bound','predicted_derivative_bound_per_s','unfolded_component_check'])
    for B,shape in [(20000,'asymmetric'),(23500,'edge-rich'),(23865,'edge-burst'),(23900,'edge-burst'),(23990,'edge-burst'),(23999,'edge-burst')]:
        s=Signal(shape,B);feat=s.features();off=44;N=16*s.L;h,l=s.grid(N,off)
        for k in (4096,65536):
            src=bank(k)[0];base=np.zeros(N,complex);image=base.copy();wb=0;db=0
            for j,c in zip(s.bins,s.c):
                g=np.empty(16);fn(k,int(j),s.L,src,g)
                z=c*np.exp(-1j*2*np.pi*j*off/(s.L*256))
                for q,v in enumerate(g):
                    index=(int(j)+q*s.L)%N;dst=image if q else base
                    dst[index]+=z*v*N/2;dst[-index%N]+=np.conj(z)*v*N/2
                    wb+=abs(z*v);db+=abs(z*v)*2*np.pi*min(index,N-index)*SR/s.L
            b=np.fft.ifft(base).real;im=np.fft.ifft(image).real;pred=b+im
            y=render(k,h[::16],'wings')
            ix=np.arange(N,dtype=np.int32) if s.L==96 else np.arange(N//2-32,N//2+48,dtype=np.int32)
            a=oracle(s,k,h,l,y,ix);exact=a[:,0]+a[:,1]
            err=max(abs(pred[ix]-exact))
            assert err<max(2e-29,5e-14*max(abs(exact)))
            check=0
            if s.L==96:
                pick=np.arange(0,N,63,dtype=np.int32)
                unfolded=oracle(s,k,h,l,y,pick,True)
                check=np.max(abs(unfolded-a[pick]));assert check<2e-30
            ts=lambda v:temporal(s,feat,off,Residual(v,s.L))['peak_s']
            report.row(dict(shape=shape,band=B,k=k,shift=off,points=len(ix),max_oracle_difference=err,
                canonical_max=np.max(abs(pred)),passband_rms=np.sqrt(np.mean(b*b)),image_rms=np.sqrt(np.mean(im*im)),
                canonical_peak_s=ts(pred),base_only_peak_s=ts(b),image_only_peak_s=ts(im),
                runtime_peak_s=ts((y-h)-l),predicted_wave_bound=wb,predicted_derivative_bound_per_s=db,unfolded_component_check=check if s.L==96 else ''))
if __name__=='__main__':predict()
