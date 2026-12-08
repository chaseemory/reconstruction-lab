from experiments import *
from response import *
from scipy import fft,signal as sp_signal
CASES=[('q66x76',1336,39.9375),('q64x88',1490,44.5625),('q66x88',1490,44.5625),('q64',1236,36.90625),('q72',1236,36.90625),('q80',1236,36.90625),('double-double',1236,36.90625),('ddv',1236,36.90625),('q72',1490,44.5625),('q80',1682,50.3125),('q96',2256,67.5625)]
def verification():
    certs=[];echo=[];proof=[]
    todo=list(CASES)+[('center4',1236,36.90625),('center32',1236,36.90625)]
    for profile,(k,b,cut) in vi.PROFILES.items():todo.append(('ideal-'+profile,k,b))
    for r in csv.DictReader((D/'filter-frontier.csv').open()):todo.append(('ideal-design',int(r['k']),float(r['beta'])))
    for name,k,b in todo:
        profile=name[6:] if name.startswith('ideal-') else 'Standard'
        cut=vi.PROFILES.get(profile,vi.PROFILES['Standard'])[2]
        form,bits=('ideal',0) if name.startswith('ideal-') else CONFIG[name][1]
        center={'center4':4,'center32':32}.get(name,0)
        rows=bands(k,b,cut,form,bits,32,center);certs+= [dict(method=name,**r) for r in rows]
        a,norm=grid_response(k,b,form,bits,32,center);n=(len(a)-1)*2
        h=coeff(k,b,16,form,bits,center=center)
        for f in (2,4,8,16):
            hf=coeff(k,b,f,form,bits,center=center);assert np.array_equal(h[::16//f],hf)
            assert np.array_equal(hf,hf[::-1]) and hf[len(hf)//2]==1<<S and np.count_nonzero(hf[::f])==1
            v=aliases(a,f)
            # Independent arbitrary precision direct evaluation at an interior point, a stop point and near each edge.
            with mp.workprec(266):
                for j in [n//160,math.floor(cut*n/32),math.ceil((2-cut)*n/32),n*f//34]:
                    w=mp.expj(2*mp.pi*j/(n*f/16));z=mp.mpc(1);sm=hf[len(hf)//2]
                    for t in hf[len(hf)//2+1:]:z*=w;sm+=2*int(t)*z.real
                    expected=sm/(2**S*f)-int(j<=n//32);err=abs(expected-float(v[j]))
                    proof.append(dict(method=name,k=k,f=f,index=j,direct=float(expected),grid=float(v[j]),difference=float(err)))
                    alias_terms=[abs(a[min(t,n-t)]) for i in range(16//f) for t in [(j+i*(n*f//16))%n]]
                    allowance=rows[(2,4,8,16).index(f)]['grid_error']+4*(16//f)*np.finfo(float).eps*sum(alias_terms)
                    assert err<=allowance,(name,k,f,j,float(expected),float(v[j]),float(err),allowance)
            # Existing 270 us Cheb140 construction. Uniform lattice is a subset of the certified FFT.
            N=8192;m=N*f;idx=np.arange(m//2+1);fold=abs((idx+N//2)%N-N//2)
            ers=v[np.arange(m//2+1)*(n//(16*N))] if n>=16*N else None
            if ers is None:continue
            width=round(.00027*48000*f)|1;pulse=np.zeros(m);pulse[:width]=sp_signal.windows.chebwin(width,140)
            shape=fft.rfft(np.roll(pulse,-width//2+1)).real[:N//2+1]
            for tag,frac in [('pass',cut),('all',1.)]:
                ss=shape.copy();ss[1+int(N/2*frac):]=0;ss[-1]=0;base=np.zeros(len(idx));base[:len(ss)]=ss;scale=max(abs(fft.irfft(base)))
                er=fft.fftshift(fft.irfft(ss[fold]*ers/scale));before=er[:m//2-width//2];after=er[m//2+width//2+1:]
                echo.append(dict(method=name,k=k,f=f,region=tag,pre_db=db(max(abs(before))),post_db=db(max(abs(after))),energy_sec=float(np.dot(er,er)/(48000*f))))
        save('effective-certificates.csv',certs);save('response-oracle.csv',proof);save('broadband.csv',echo)
def edgejob(job):
    name,k,b=job;s=sig('exact-edge',0);feat=features('exact-edge',0);rows=[]
    if (D/f'edge-{name}-{k}.csv').exists():return
    for off in [0,7,16,44,64,128,191,255]:
        h=grid(s,off);y,parts=result(h,k,b,16,name)
        for stage,e in parts.items():
            v=measure(s,feat,off,np.ldexp(np.asarray(e,float),-2*S))
            rows.append(dict(method=name,shape='exact-edge',hz=s.band,off=off,k=k,beta=b,f=16,stage=stage,**v))
    save(f'edge-{name}-{k}.csv',rows)
if __name__=='__main__':
    if sys.argv[1]=='response':verification()
    elif sys.argv[1]=='edge':
        with ProcessPoolExecutor(max_workers=2) as pool:list(pool.map(edgejob,CASES))
    else:
        def expanded():
            for name,k,b in CASES:
                for sh,bw in [*OLD,('hold3',1000),('hold4',19500)]:
                    # Earlier selected scalar and precision trials may contain fewer shifts.
                    path=T/f'fir-{name}-{sh}-{bw}-{k}-16.csv.gz'
                    if path.exists() and len({r['off'] for r in csv.DictReader(gzip.open(path,'rt'))})<len(OFF):
                        path.rename(T/('pilot-'+path.name))
                    yield (name,sh,bw,OFF,k,b,16,True)
        with ProcessPoolExecutor(max_workers=2) as pool:list(pool.map(run,expanded()))
