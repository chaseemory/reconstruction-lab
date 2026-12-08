"""Independent bespoke generator, structural audit, and packed deployable representations."""
from study import *
from generate import generate
from fractions import Fraction
from pathlib import Path
from hashlib import sha256
import mpmath as mp
mp.mp.dps=80
def candidates():
    sweep=list(csv.DictReader((D/'sweep.csv').open()))
    def row(f,b,g):return next(r for r in sweep if int(r['factor'])==f and float(r['beta'])==b and float(r['guard'])==g)
    shared=min(BETAS,key=lambda b:max(float(row(f,b,11.5)['pass_bound']) for f in F))
    best=json.loads((D/'winners.json').read_text())
    deploy=json.loads((D/'deployment-choices.json').read_text())
    out={}
    for f in F:
        relaxed=min(BETAS,key=lambda b:float(row(f,b,20)['pass_bound']))
        out[f]=dict(candidate35=35,candidate36=36,bespoke=best[str(f)],shared=shared,relaxed=relaxed,deploy=deploy['shared'],bespoke_deploy=deploy['independent'][str(f)])
    return out
def name(f,b):return f'L{f}-{stem(b)}'
def packs(h,tail,f):
    """Compact rows of (a+b,a-b) per mirrored phase, followed by half phase."""
    n=len(h);mid=n//2
    out={}
    for mode in ['rounded','direct']:
        packed=np.empty((K//2,f-1));delta=np.zeros_like(h)
        for p in range(1,f//2):
            a=np.arange(f-p,mid,f);b=np.arange(p,mid,f)
            for j,(ia,ib) in enumerate(zip(a,b)):
                u=Fraction(float(h[ia]));v=Fraction(float(h[ib]))
                if mode=='direct':
                    u+=Fraction(float(tail[ia]));v+=Fraction(float(tail[ib]))
                plus=float(u+v);minus=float(u-v)
                packed[j,2*(p-1):2*p]=plus,minus
                for i,x in [(ia,(Fraction(plus)+Fraction(minus))/2),(ib,(Fraction(plus)-Fraction(minus))/2)]:
                    d=x-Fraction(float(h[i]));assert Fraction(float(d))==d
                    delta[i]=delta[-1-i]=float(d)
        packed[:,-1]=h[f//2:mid:f]
        out[mode]=(packed,delta)
    return out
def gridfile(f,b):return T/(stem(b)+f'-{f}.grid')
def run():
    sel=candidates()
    (D/'selection.json').write_text(json.dumps(sel,indent=2)+'\n')
    rows=[];struct=[];packrows=[];hashes={}
    for f,choices in sel.items():
      for b in sorted(set(choices.values())):
        key=name(f,b);h=taps(b,f);tail=taps(b,f,True)
        full=taps(b,16);bespoke=generate(len(h),f,str(b));ind=np.array(bespoke,'<f8')
        assert np.array_equal(ind.view('u8'),h.view('u8'))
        assert np.array_equal(h.view('u8'),h[::-1].view('u8'))
        assert np.array_equal(h[::f],np.eye(1,K+1,K//2)[0])
        q=np.array([float(x-float(x)) for x in bespoke])
        assert max(abs(q-tail))<1e-30
        for suffix,arr in [('derived.f64',h),('bespoke.f64',ind)]:
            path=B/(key+'-'+suffix);arr.tofile(path);hashes[path.name]=sha256(path.read_bytes()).hexdigest()
        phase=[math.fsum([*h[p::f],-1]) for p in range(f)]
        prior=R/('01-from-pre-echo-to-a-pi-filter/review-follow-up' if b==36 else '01-from-pre-echo-to-a-pi-filter/filter-design')/'coefficients'/f'L{f}-N{len(h)}-B{b:g}.f64'
        if f==16 and b==36:prior=Path('/tmp/contour-transient/k4096.f64')
        if prior.exists():assert h.tobytes()==prior.read_bytes()
        struct.append(dict(key=key,length=len(h),stride=16//f,nonzero=np.count_nonzero(h),delay_source=2048,unique_noncenter=(f-1)*2048,bespoke_bit_differences=np.count_nonzero(ind.view('u8')!=h.view('u8')),canonical_max_difference=max(abs(h-full[::16//f])),phase_dc_errors=json.dumps(phase),dc_error=math.fsum(phase)/f,legacy_exact=prior.name if prior.exists() else ''))
        e=np.fromfile(gridfile(f,b),'<f8');M=2*(len(e)-1)
        assert M==64*(len(h)-1)
        checks=[0,M//(2*f)-736,M//(2*f)+736,M//2-19,M//2]
        for j in checks:assert abs(e[j]-ev(h,len(h),f,j/M,int(j<=M//(2*f))))<1e-28
        pk=packs(h,q,f)
        direct=pk['direct'][0]
        for p in range(1,f//2):
            aa=bespoke[f-p:len(h)//2:f];bb=bespoke[p:len(h)//2:f]
            assert np.array_equal([float(u+v) for u,v in zip(aa,bb)],direct[:,2*p-2])
            assert np.array_equal([float(u-v) for u,v in zip(aa,bb)],direct[:,2*p-1])
        for mode in ['canonical','rounded','direct']:
            eff=e.copy()
            if mode!='canonical':
                panel,delta=pk[mode]
                # Delta is itself an exact dyadic correction. Evaluate its small
                # response separately; its binary64 FFT roundoff is below 1e-29.
                from scipy import fft
                vec=np.zeros(M);vec[:len(h)]=delta/f
                eff+=fft.rfft(np.roll(vec,-(len(h)//2))).real
                np.save(T/(key+'-'+mode+'-delta.npy'),delta)
                panel.tofile(T/(key+'-'+mode+'.packed'))
                if b in (36,choices["shared"],choices["deploy"]):
                    file=B/(key+'-'+mode+'.packed');panel.tofile(file);hashes[file.name]=sha256(file.read_bytes()).hexdigest()
            for g in [11.5,20]:
                res=spectrum(h,f,eff,g,refine=(mode=='canonical'))
                rows.append(dict(key=key,factor=f,beta=b,mode=mode,**res))
            if mode!='canonical':
                rr,dd=pk['rounded'][0],pk['direct'][0]
                packrows.append(dict(key=key,mode=mode,bytes=panel.nbytes,different_words_direct_vs_rounded=np.count_nonzero(rr!=dd),max_difference_direct_vs_rounded=np.max(abs(rr-dd)),changed_effective_taps=np.count_nonzero(delta),max_effective_delta=max(abs(delta)),sha256=sha256(panel.tobytes()).hexdigest()))
            # Retain a common period of 65,536 input frames for the temporal probes.
            eff[::4].tofile(T/(key+'-'+mode+'.temporal'))
        if f==4 and b==36:assert pk['direct'][0].tobytes()==(R.parent/'crates/contour-dsp/src/oversampling/kaiser36.bin').read_bytes()
        if f==16 and b==36:assert sha256(h.tobytes()).hexdigest()=='9c5f669d1fe8646dab798aa4f44c420828f0b497b423dbd277a5c60f557431bb'
        print(key,flush=True)
    # Refined extrema only exist for canonical rows.
    for r in rows:
        for k in rows[0]:r.setdefault(k,'')
    table('response',rows);table('structure',struct);table('packing',packrows)
    (D/'sha256.txt').write_text(''.join(f'{dig}  banks/{key}\n' for key,dig in sorted(hashes.items())))
if __name__=='__main__':run()
