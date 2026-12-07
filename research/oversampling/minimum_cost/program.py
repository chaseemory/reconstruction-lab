"""Actual native program renders and selected 192-bit direct-convolution checks."""
from transients import *
from scipy import signal
def run():
    N=8192
    pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','48000','-f','f64le','-']),'<f8')[:N].copy()
    pcm*=signal.windows.tukey(N,.1)
    oracle=ct.CDLL(str(T/'response.so')).sample_residual
    oracle.argtypes=[A,ct.c_size_t,A,ct.c_size_t,ct.c_size_t,ct.c_size_t,ct.c_size_t,ct.c_double];oracle.restype=ct.c_double
    rows=[]
    for label,cut,k,b,a in profiles():
        for f in FACTORS:
            for projection,fraction in [('common',BANDS[0]),('own',cut),('full',1.)]:
                amp=fft.rfft(pcm);amp[int(N*fraction/2)+1:]=0
                x=fft.irfft(amp)
                y=render(x,k,b,a,f);base=render(x,4096,36.,0.,f);res=y-base
                st=x[(np.arange(k+N)-k//2)%N];st=np.stack([st,-st],axis=1)
                _,_,hi,lo,_=data(k,b,a,f)
                ix=np.random.default_rng(548).integers(0,N*f,256)
                err=np.array([oracle(hi,len(hi),st,k+N,f,k*f+int(i),0,y[i])+oracle(lo,len(lo),st,k+N,f,k*f+int(i),0,0.) for i in ix])
                rows.append(dict(profile=label,factor=f,projection=projection,frames=N,oracle_points=len(ix),arithmetic_peak=max(abs(err)),arithmetic_rms=np.sqrt(np.mean(err*err)),delta_vs_reference_peak=max(abs(res)),delta_vs_reference_rms=np.sqrt(np.mean(res*res))))
    table('program',rows)
if __name__=='__main__':run()
