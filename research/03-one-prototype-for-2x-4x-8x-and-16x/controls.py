"""Normalized-rate identity, alias-sum closure and streamed program controls."""
from transients import *
from fractions import Fraction
from scipy import fft
def aliases():
    rows=[]
    for b in [35,36,36.03125,36.125]:
        h=taps(b,16)
        for f in F:
            hf=taps(b,f);far=[];near=[]
            for nu in [Fraction(x,256) for x in [0,1,7,30,98,123,127,129,134,209,252]]+[Fraction(2048-j,4096) for j in [12,8,4,1]]:
                for z in [nu,nu+f//2]:
                    wrap=lambda x,F:abs((x+Fraction(F,2))%F-Fraction(F,2))
                    # Subtract the appropriate target inside MPFR on each occupied baseband.
                    w=wrap(z,f);g=ev(hf,len(hf),f,float(w/f),int(w<Fraction(1,2)))
                    values=[]
                    for j in range(16//f):
                        u=wrap(z+j*f,16)
                        values.append(ev(h,len(h),16,float(u/16),int(u<Fraction(1,2))))
                    err=abs(math.fsum(values)-g)
                    (far if abs(float(w)-.5)>.003 else near).append(err)
            rows.append(dict(factor=f,beta=b,far_max=max(far),transition_max=max(near)))
    table('alias-closure',rows)
def rates():
    rows=[]
    for fs,f in [(44100,2),(48000,2),(88200,2),(96000,2),(44100,4),(48000,4),(44100,8),(48000,8),(44100,16),(48000,16)]:
        s=lab.Signal('asymmetric',23500);src=s.grid(16*s.L,44)[0][::16].copy()
        physical=[]
        for i in range(s.L):
            t=(mp.mpf(i)-mp.mpf(44)/256)/fs
            physical.append(float(mp.re(sum(c*mp.expj(2*mp.pi*j*fs/s.L*t) for j,c in zip(s.bins.tolist(),s.mp_c)))))
        assert np.array_equal(src.view('u8'),np.array(physical).view('u8'))
        b=candidates()[f]['deploy'];y=render(f,b,'rounded',src);yp=render(f,b,'rounded',np.array(physical))
        assert np.array_equal(y.view('u8'),yp.view('u8'))
        rows.append(dict(beta=b,packing='rounded',input_hz=fs,output_hz=f*fs,factor=f,pass_hz=fs*(.5-11.5/K),stop_hz=fs*(.5+11.5/K),delay_ms=2048000/fs,support_ms=4096000/fs,folded_products_channel_sec=2048*(f-1)*fs,runtime_sha256=sha256(y.tobytes()).hexdigest(),copy_bit_errors=0))
    table('rates',rows)
def music():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/contour-os-trumpet.ogg')
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ar','48000','-ac','1','-f','f64le','-']),'<f8')
    N=128;start=20000;rows=[]
    oracle=ct.CDLL('/tmp/contour-os-response.so').sample_residual
    oracle.argtypes=[lab.F,ct.c_size_t,lab.F,ct.c_size_t,ct.c_size_t,ct.c_size_t,ct.c_size_t,ct.c_double];oracle.restype=ct.c_double
    for tag,history in [('recorded-trumpet',x[start:start+K+N]),('seeded-noise',np.random.default_rng(122).uniform(-.8,.8,K+N))]:
      stereo=np.stack([history,-history],axis=1)
      for f,choices in candidates().items():
        previous=None
        for b in [36,*sorted(set(choices.values())-{36})]:
         h=taps(b,f)
         for mode in ['direct','rounded'] if f!=2 else ['direct']:
            c=panel(f,b,mode);y=np.empty((N*f,2))
            if f<=4:low(f,N,stereo,c,y)
            else:high(f,stereo,c,y,N)
            assert np.array_equal(y[::f,0],history[K//2:K//2+N])
            iy=np.array([i*f+p for i in range(0,N,5) for p in range(f)])
            e=np.array([oracle(h,len(h),stereo,len(stereo),f,K*f+i,0,y[i,0]) for i in iy])
            # Native difference against effective packed FIR (subtract its exact delta).
            d=np.load(T/(name(f,b)+'-'+mode+'-delta.npy'))
            packing=np.array([-oracle(d,len(d),stereo,len(stereo),f,K*f+i,0,0) for i in iy])
            if previous is None:previous=y.copy()
            a=codes(y[:,0],31);ref=codes(previous[:,0],31)
            rows.append(dict(signal=tag,factor=f,beta=b,mode=mode,points=len(iy),peak_vs_raw=max(abs(e)),rms_vs_raw=np.sqrt(np.mean(e**2)),peak_arithmetic=max(abs(e-packing)),peak_packing=max(abs(packing)),paired_fp64_peak=max(abs(y[:,0]-previous[:,0])),different_codes=np.count_nonzero(a!=ref),quant_samples=len(a)))
    table('program-runtime',rows)
if __name__=='__main__':aliases();rates();music()
