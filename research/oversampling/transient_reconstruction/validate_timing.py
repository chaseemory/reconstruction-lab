"""Independent full-output Fourier roots and known time/gain perturbations."""
from experiment import *
import gzip,json

def actual_coefficients(y):
    N=len(y);assert N==1536
    def radix2(a):
        n=len(a)
        if n==1:return a
        left=radix2(a[::2]);right=radix2(a[1::2])
        step=mp.expj(-2*mp.pi/n);tw=mp.mpc(1);hi=[];lo=[]
        for u,v in zip(left,right):
            z=v*tw;hi.append(u+z);lo.append(u-z);tw*=step
        return hi+lo
    blocks=[radix2(list(map(mp.mpf,y[j::3]))) for j in range(3)]
    tw=mp.expj(-2*mp.pi/N)
    out=[]
    for k in range(N//2+1):
        phase=tw**k
        a=sum(phase**j*blocks[j][k%512] for j in range(3))
        out.append(a*(1 if k in [0,N//2] else 2)/N)
    # The even-period Nyquist bin is represented as a cosine.
    assert abs(mp.im(out[-1]))<mp.mpf('1e-70')
    return out
def actual_check():
    tab=Table('timing-independent.csv',['shape','band','k','kernel','feature','shift_256','primary_s','independent_s','difference_s'])
    cases=[('asymmetric',23500,4096,'wings',44),('asymmetric',23500,65536,'wings',44),
           ('edge-rich',23500,65536,'neon',44),('pulse',5000,4096,'wings',44),('edge-rich',23500,256,'wings',44),
           ('pair',5000,4096,'wings',16),('fejer',5000,65536,'wings',96),
           ('background',5000,4096,'wings',16),('background',5000,65536,'wings',0),
           ('pair',5000,4096,'wings',0),('pair',5000,65536,'wings',8)]
    for shape,B,k,kernel,off in cases:
        s=Signal(shape,B);feat=s.features();h,l=s.grid(1536,off);y=render(k,h[::16],kernel)
        err=Residual((y-h)-l,96);primary=temporal(s,feat,off,err)
        c=actual_coefficients(y);omega=[2*mp.pi*j/96 for j in range(len(c))]
        def val(t,m=0):
            step=mp.expj(2*mp.pi*t/96)
            # Horner evaluates the complete, independent high-precision Fourier expansion.
            acc=mp.mpc(0)
            for j in reversed(range(len(c))):acc=acc*step+c[j]*(1j*omega[j])**m
            return mp.re(acc)
        assert max(abs(val(mp.mpf(i)/16)-y[i]) for i in [0,317,1400])<mp.mpf('1e-70')
        peak_amp=None;dt={}
        for key in ['peak','peak2','rise0','rise10','rise50','rise90','fall90','fall50','fall10','slope']:
            if key not in feat or not np.isfinite(primary.get(key+'_s',np.nan)):continue
            anchor,m,frac=feat[key];truth=anchor+mp.mpf(off)/256
            level=mp.mpf(str(frac))*peak_amp if frac else 0
            root=mp.findroot(lambda t:val(t,m)-level,truth,df=lambda t:val(t,m+1),solver='newton',verify=False,tol=mp.mpf('1e-64'))
            if key=='peak':peak_amp=val(root)
            assert abs(val(root,m)-level)<mp.mpf('1e-58')
            dt[key]=(root-truth)/SR
        for key,hi,low in [('fwhm','fall50','rise50'),('rise_time','rise90','rise10'),('decay_time','fall10','fall90'),('pair_separation','peak2','peak')]:
            if hi in dt and low in dt:dt[key]=dt[hi]-dt[low]
        for key,t in dt.items():
            p=primary[key+'_s'];tab.row(dict(shape=shape,band=B,k=k,kernel=kernel,feature=key,shift_256=off,primary_s=p,independent_s=mp.nstr(t,32),difference_s=float(t-mp.mpf(p))))
def inject():
    s=Signal('asymmetric',23500);feat=s.features();original=s.parts.copy()
    tab=Table('timing-injections.csv',['injected_s','feature','estimate_s','absolute_error_s'])
    for dt in ['1e-9','1e-12','1e-15','1e-18','1e-21','1e-24','0']:
        d=mp.mpf(dt)*SR
        delta=[c*mp.expm1(-1j*w*d) for c,w in zip(s.mp_c,s.omp)]
        s.parts=np.array([limbs(mp.re(c))+limbs(mp.im(c)) for c in delta])
        h,l=s.grid(1536,44);v=temporal(s,feat,44,Residual(h+l,96))
        for key in ['peak','rise0','rise50','slope','fwhm']:
            expected=mp.mpf(0 if key=='fwhm' else dt);estimate=v[key+'_s']
            tab.row(dict(injected_s=dt,feature=key,estimate_s=estimate,absolute_error_s=float(abs(mp.mpf(estimate)-expected))))
    s.parts=original
def refcheck():
    s=Signal('asymmetric',23500);H,Q=s.grid(96*256,0)
    np.savez_compressed(D/'reference-master.npz',hi=H,lo=Q)
    with gzip.open(D/'reference-decimal.csv.gz','wt') as f:
        wr=csv.writer(f,lineterminator='\n');wr.writerow(['output_index','master_tick_mod_period','analytic_75_digits'])
        worst=0
        for i in range(1536):
            tick=(16*i-44)%len(H);truth=s.mval(mp.mpf(tick)/256)
            worst=max(worst,abs(truth-(mp.mpf(H[tick])+mp.mpf(Q[tick]))))
            wr.writerow([i,tick,mp.nstr(truth,75)])
        assert worst<mp.mpf('1e-32')
    h,l=s.grid(1536,44);ix=(16*np.arange(1536)-44)%len(H)
    assert np.array_equal(H[ix],h)
    (D/'reference-check.json').write_text(json.dumps(dict(max_error_double_double_vs_80_decimal=float(worst),direct_vs_strided_high_bitwise=True,
        low_limb_difference=float(max(abs(Q[ix]-l)))),indent=2)+'\n')
def dither():
    dll=ct.CDLL(str(CACHE/'quant.so'));q=dll.quant24;q.argtypes=[F,I,ct.c_size_t,ct.c_size_t,ct.c_size_t];q.restype=None
    def quant(x,skip):
        a=np.empty(len(x),np.int32);q(np.ascontiguousarray(x),a,len(a),0,skip);return a
    tab=Table('quantization.csv',['band','shape','k','skip','samples','deterministic_rms','quant_vs_analytic_rms','quant_vs_renderer_rms','same_dither_codes_different_from_reference','same_dither_codes_different_from_65k','independent_noise_pair_rms'])
    for B,name in [(23500,'asymmetric'),(23500,'quiet'),(23800,'edge-burst'),(23900,'edge-burst'),(23990,'edge-burst'),(23999,'edge-burst')]:
        s=Signal(name,B);h,l=s.grid(16*s.L,44)
        ys=[render(k,h[::16],'wings') for k in [4096,65536]]
        for skip in [0,31,733,10007]:
            a=quant(h,skip);b=quant(ys[0],skip)
            for k,y in zip([4096,65536],ys):
                t=quant(y,skip);decoded=t/2**23
                rms=lambda v:np.sqrt(np.mean(v*v))
                tab.row(dict(band=B,shape=name,k=k,skip=skip,samples=len(y),deterministic_rms=rms((y-h)-l),
                    quant_vs_analytic_rms=rms((decoded-h)-l),quant_vs_renderer_rms=rms(decoded-y),
                    same_dither_codes_different_from_reference=np.count_nonzero(a!=t),same_dither_codes_different_from_65k=np.count_nonzero(b!=t),
                    independent_noise_pair_rms=rms((quant(y,skip+12345)-t)/2**23)))
if __name__=='__main__':inject();actual_check();refcheck();dither()
