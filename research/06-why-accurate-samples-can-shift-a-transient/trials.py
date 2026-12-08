"""Matched screen, independent validation and controls; one compressed result stream per job."""
from common_vi import *
from exact_vi import evaluate
from metrics import spectral,feature_data
import gzip
from concurrent.futures import ProcessPoolExecutor
OLD=[('asymmetric',20000),('pair',5000),('background',5000),('edge-rich',21500),('edge-burst',21500),('edge-burst',23500),('edge-rich',23500)]
OFF=sorted(set(range(0,256,16))|{7,44,255})
def signal(shape,bw,profile):
    if shape=='exact-edge':return stimulus(PROFILES[profile][2])
    if shape.startswith('hold'):
        s=lab.Signal('asymmetric',bw);s.name='asymmetric'
        # Independently set complex harmonic coefficients before looking at held-out errors.
        rng=np.random.default_rng(613+int(shape[-1]))
        if shape=='hold3':
            # Main crest has weak curvature from signed, nearly cancelling second derivatives.
            s.bins=np.array([1,2],dtype='i4');amps=[mp.mpf('.64'),mp.mpf('-.159')]
        else:
            amps=[mp.mpf(str(a))*mp.expj(mp.mpf(str(q))) for a,q in zip(rng.uniform(.1,1,len(s.bins)),rng.uniform(-.8,.8,len(s.bins)))]
        if shape=='hold4':
            # A weak broadband pulse rides on a tone three orders larger.
            amps=[mp.mpf('.0001')*a+(mp.mpf('.95')*mp.expj(mp.mpf('.71')) if j==3 else 0) for a,j in zip(amps,s.bins)]
        s.mp_c=[v*(-1)**int(j)*mp.mpf('.7')/sum(map(abs,amps)) for j,v in zip(s.bins,amps)]
        s.c=np.array(list(map(complex,s.mp_c)));s.omega=2*np.pi*s.bins/s.L;s.omp=[2*mp.pi*int(j)/s.L for j in s.bins]
        s.band=int(max(s.bins))*48000/s.L
        s.parts=np.array([lab.limbs(mp.re(v))+lab.limbs(mp.im(v)) for v in s.mp_c])
        return s
    return lab.Signal(shape,bw)
def run(job):
    cohort,profile,shape,bw,offsets,factors,methods=job
    dest=TMP/'trials'/cohort/profile;dest.mkdir(parents=True,exist_ok=True)
    path=dest/f'{shape}-{bw}.jsonl.gz'
    if path.exists():return
    s=signal(shape,bw,profile);feat=s.features()
    pending=path.with_suffix('.tmp')
    with gzip.open(pending,'wt') as out:
        for off in offsets:
            h,l=s.grid(16*s.L,off);x=h[::16].copy()
            for f in factors:
                high=h[::16//f];low=l[::16//f]
                ph,pl=evaluate(profile,f,x,None,'packed')
                info=dict(cohort=cohort,profile=profile,shape=shape,hz=s.band,off=off,f=f,eligible=s.band<=24000*PROFILES[profile][2]+1e-8)
                for method in methods:
                    if method=='ideal-output':y=high
                    elif method=='rounded-dot':y=ph
                    else:y=render(x,profile,f,method)
                    e=(y-high)-low
                    runtime=(y-ph)-pl
                    vals,res=spectral(s,e);rt,_=spectral(s,runtime)
                    times=lab.temporal(s,feat,off,res)
                    vals.update({k:v for k,v in times.items() if k.endswith('_s') and 'bound' not in k and 'linear' not in k})
                    vals.update({f'rt_{k}':v for k,v in rt.items() if k in ('wave_rms','wave_peak','d1_relative','d2_relative','d3_relative','d0_image_fraction','d1_image_fraction','d2_image_fraction','lag1','spur_fraction','spur_hz') or k.startswith('phase')})
                    vals['code_diff_dot']=int(np.count_nonzero(y!=ph));vals['samples']=len(y)
                    record=dict(**info,method=method,**vals)
                    out.write(json.dumps(record)+'\n')
    pending.replace(path)
def jobs(mode):
    allmeth=METHODS+['rounded-dot','ideal-output']
    chosen=json.loads((D/'shortlist.json').read_text()) if (D/'shortlist.json').exists() else []
    final=list(dict.fromkeys(['outside',*chosen,'full','rounded-dot','ideal-output']))
    if mode=='screen':
        return [('screen','Standard',sh,b,OFF,[16],allmeth) for sh,b in OLD]
    result=[]
    for p in PROFILES:
        if mode=='corpus':
            sigs=set(OLD)|{(sh,b) for sh in lab.SHAPES for b in lab.BANDS}
            for sh,b in sorted(sigs):
                offs=OFF if p=='Standard' or (sh,b) in OLD else [0,7,44,128,255]
                if p=='Standard' and b==23500 and sh in ('pulse','asymmetric','pair','edge-rich'):offs=sorted(set(offs)|set(range(0,256,2)))
                result.append(('corpus',p,sh,b,offs,[2,4,8,16],final))
        if mode=='hold':
            for sh,b in [('hold1',15500),('hold2',20500),('hold3',1000),('hold4',19500)]:
                result.append(('hold',p,sh,b,OFF,[2,4,8,16],final))
        if mode=='edge':
            for sh,b,offs in [('exact-edge',0,[0,7,16,44,64,128,191,255]),('edge-burst',23800,[0,44,128]),('edge-burst',23900,[0,44,128])]:
                result.append(('edge',p,sh,b,offs,[16],final))
    return result
if __name__=='__main__':
    mode=sys.argv[1]
    with ProcessPoolExecutor(max_workers=int(os.environ.get('VI_JOBS','3'))) as pool:
        list(pool.map(run,jobs(mode)))
