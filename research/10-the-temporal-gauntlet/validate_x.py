"""Independent code-domain and arbitrary-precision controls for the reconstruction meters."""
from fixtures import *
from observe import *
from banks import table, digest
from fractions import Fraction
from validate_timing import actual_coefficients
import hashlib
mp=vi.mp

def identity():
    ids=list(csv.DictReader((III/'identity.csv').open()))
    n=np.arange(8192,dtype=np.int64)
    x=np.column_stack([((n*31337)%65537-32768)*2.**-16,((n*19973)%65539-32769)*2.**-16])
    out=[]
    for fs in (705600,768000):
        for b in (24,32):
            s=next(a for l,a,*_ in candidates(fs,b) if l=='lowgain')
            q=Quant(s,b,4,q=40,seed=12391);words=q.process(x)[0]
            source=next(r for r in ids if (r['bank'],r['input'])==(f'lowgain-{fs}-{b}','dyadic'))
            assert digest(x)==source['input_sha']
            sha=hashlib.sha256(words.astype('<i4').tobytes()).hexdigest();assert sha==source['mac_sha']==source['pi_sha']
            out.append(dict(fs=fs,bits=b,sha256=sha,stereo_frames=len(x)))
    table('lowgain-replay.csv',out)

def absolute_roots():
    s=stimulus('background',5000);off=160;fs=768000;n=s.L*16
    h,l=s.grid(n,off);std=standard(h[::16].copy())
    start=8192+24576
    x=std[np.arange(-start,n+24576)%n];xx=np.column_stack((x,-x))
    rows=[];checks=[]
    for name in ('standard','retune360','free18n48'):
        b=32;sos=next(a for l,a,*_ in candidates(fs,b) if l==name)
        if name=='standard':y=std
        else:
            words=Quant(sos,b,4,seed=11).process(xx)[0][start:start+n,0]
            y=words.astype(float)/2**31
            qh,ql=residual(std,words,b)
            F=Fraction.from_float
            for i in range(n):
                gold=F(h[i])+F(l[i]);v=F(std[i])
                assert F(y[i])-gold==(v-gold)+F(qh[i])+F(ql[i])
            checks.append(dict(name=name,exact_equal=n,seed=11))
        for precision in (84,104):
            with mp.workdps(precision):
                z=actual_coefficients(y)
                for view in ('full','audio','source'):
                    p,anc=geometry(s,view,fs);thin=transfer(view,np.arange(len(z))*fs/n,fs).real
                    co=[c for i,c in enumerate(z) if thin[i]]
                    w0=2*mp.pi/s.L;ww=2*np.pi*fft.rfftfreq(n,1/16)
                    e=(y-h)-l;ze=series(e[None,:])*thin
                    approx=shifts(ze,ww,None,p,anc,off,fs)[0]
                    for j,t,m,ac,den,r in anc:
                        if LABELS[j] not in ('peak','rise0','slope'):continue
                        a=p.features()[LABELS[j]][0]+mp.mpf(off)/256
                        def val(t,m):
                            unit=mp.expj(w0*t);v=mp.mpc(0)
                            for k in range(len(co)-1,-1,-1):v=v*unit+co[k]*(1j*w0*k)**m
                            return v.real
                        root=mp.findroot(lambda u:val(u,m),a,df=lambda u:val(u,m+1),solver='newton',tol=mp.mpf(10)**(6-precision))
                        delta=(root-a)/48000
                        rows.append(dict(name=name,view=view,feature=LABELS[j],digits=precision,absolute_root_frames=mp.nstr(root,45),delta_s=float(delta),local_s=approx[j,0],difference_s=float(delta-approx[j,0])))
    table('absolute-roots.csv',rows);table('exact-identity.csv',checks)

def projection_tests():
    rows=[];fs=768000;n=4096;idx=np.arange(n)
    # Powers of two and exact quadrature sequences eliminate accidental carrier leakage
    # during fixture generation. Form the actual one-word input to the meter.
    carrier=(2.**-28)*np.resize(np.array([1.,0.,-1.,0.]),n)
    for level in (-330,-380,-410,-440,-470,-500):
        a=10.**(level/20);low=a*np.cos(2*np.pi*32*idx/n)
        for view in ('audio','interior-audio','source'):
            w=2*np.pi*fft.rfftfreq(n,1/16);g=transfer(view,fft.rfftfreq(n,1/fs),fs)
            for m in range(3):
                fn=lambda x:real_series(series(x[None,:])*g*(1j*w)**m,n)[0]
                ideal=fn(low);have=fn(carrier+low)
                rows.append(dict(view=view,derivative=m,injected_peak_dbfs=level,measured_rms=np.sqrt(np.mean(have**2)),known_rms=np.sqrt(np.mean(ideal**2)),error_rms=np.sqrt(np.mean((have-ideal)**2)),relative_db=20*np.log10(np.linalg.norm(have)/np.linalg.norm(ideal))))
    table('projection-validation.csv',rows)

def boundary():
    s=stimulus('background',5000);fs=768000;b=32;h,l=s.grid(s.L*16,160);y=standard(h[::16].copy())
    n=len(y);pad=49152;warm=8192;rows=[]
    for name in ('flat','retune360','deep','free18n48'):
        sos=next(a for l,a,*_ in candidates(fs,b) if l==name)
        x=y[np.arange(-warm-pad,n+pad)%n];qh,ql,_=encode(x,name,sos,b,11)
        e=(qh+ql)[warm:]
        for guard in (0,1536,3072,6144,12288,24576,49152):
            v=e[pad-guard:pad+n+guard];m=len(v);f=fft.rfftfreq(m,1/fs)
            for width in (0,90,225,450):
                g=.5*special.erfc((f-20000)/(np.sqrt(2)*width)) if width else (f<=20000)
                z=fft.rfft(v)*g
                powers=[np.mean(fft.irfft(z*(2j*np.pi*f/48000)**d,n=m)[guard:guard+n]**2) for d in range(3)]
                rows.append(dict(name=name,guard=guard,transition_sigma_hz=width,**{'M'+str(2*d):u for d,u in enumerate(powers)}))
    table('boundary.csv',rows)
if __name__=='__main__':
    init_large();identity();projection_tests();boundary();absolute_roots()
