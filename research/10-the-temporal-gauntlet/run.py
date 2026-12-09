"""Measure matched native codes with literal and guarded continuous-waveform projections."""
from fixtures import *
from observe import *
import argparse, gzip, os
from concurrent.futures import ProcessPoolExecutor
from scipy import fft
from fractions import Fraction
GUARD=3072
WARM=8192
BASEV=('full','audio','source','interior-audio','interior-source')
def residual_identity(ideal,low,standard_y,qhi,qlo):
    # Independently add the exact dyadic limbs, including the analytically evaluated reference tail.
    F=Fraction.from_float
    for i in (0,len(ideal)//2,len(ideal)-1):
        v=F(float(standard_y[i]));x=F(float(ideal[i]))+F(float(low[i]))
        e=F(float(qhi[i]))+F(float(qlo[i]));pcm=v+e
        assert (v-x)+e==pcm-x
        assert pcm.denominator<=2**31
def arrays(case, protected=False, directory=None):
    sh,b,fs,offs=case
    directory=directory or D/('protected' if protected else 'cases');directory.mkdir(exist_ok=True)
    output=directory/f'{sh}-{b}-{fs}.npz'
    if output.exists():
        with np.load(output) as old:
            if set(old['keys'][:,0])==set(offs):return
    s=stimulus(sh,b);n=s.L*16
    guard=24576 if protected else GUARD
    views=['protected-audio','protected-source'] if protected else list(BASEV)
    downstream=(sh in ('hold1','hold3','edge-rich','pair','asymmetric') and (sh.startswith('hold') or (sh,b) in OLD))
    if downstream and not protected:views.extend(['lp40','lp55','lp120'])
    geom={};base=None
    for view in views:
        g=transfer(view,s.bins*fs/n,fs)
        key=g.astype(complex).tobytes()
        if key not in geom:geom[key]=geometry(s,view,fs)
        geom[view]=geom[key]
    out_w=[];out_t=[];keys=[];extent=[];baselines={}
    coeffs={bits:list(candidates(fs,bits)) for bits in (24,32)}
    for off in offs:
        h,l=s.grid(n,off);y=standard(h[::16].copy())
        assert max(abs(y))<.99
        ei=(y-h)-l
        # Preserve the same central native trajectory for every projection of this case.
        native_guard=24576 if protected_case(sh,b,off) else guard
        ix=np.arange(-native_guard-WARM,n+native_guard)%n
        raw=y[ix]
        for bits in (24,32):
            seeds=seedlist(sh,b,off)
            names=coeffs[bits]
            def evaluate(trials):
                q=[];ids=[]
                for name,sos,seed in trials:
                    hi,lo,c=encode(raw,name,sos,bits,seed)
                    if name!='standard':residual_identity(h,l,y,hi[WARM+native_guard:WARM+native_guard+n],lo[WARM+native_guard:WARM+native_guard+n])
                    start=WARM+native_guard-guard
                    q.append((hi+lo)[start:start+n+2*guard]);ids.append((off,bits,name,seed))
                e=np.array(q)
                for vi,view in enumerate(views):
                    interior=view.startswith(('interior','protected'))
                    zz=e if interior else e[:,guard:guard+n]
                    m=zz.shape[1];origin=guard if interior else 0
                    w=2*np.pi*fft.rfftfreq(m,1/16);gain=transfer(view,w*fs/(32*np.pi),fs)
                    p,anchors=geom[view]
                    key=(off,view)
                    # Apply the same transfer to the periodic ideal and pre-quantizer. Periodic
                    # interpolation residual has a known exact history on both sides.
                    if key not in baselines:
                        wi=2*np.pi*fft.rfftfreq(n,1/16);gi=transfer(view,wi*fs/(32*np.pi),fs)
                        zi=series(ei[None,:])*gi
                        ip=real_series(zi,n)
                        # For the interior solve use the exact periodic Standard spectrum for both stages.
                        ti=shifts(zi,wi,None,p,anchors,off,fs)
                        ref=0 if p is None else np.sqrt(np.sum(abs(p.c)**2*np.where(p.bins==0,1.,.5)))
                        split=int((next((a[1] for a in anchors if a[0]==0),s.L/2)+off/256)*16)
                        baselines[key]=(zi,ip,ti,ref,split)
                    zi,ip,ti,ref,split=baselines[key]
                    zq=series(zz)*gain
                    if interior:
                        # Combine the exact periodic interpolation series with the guarded
                        # residual directly in the time domain, each evaluated in its own history.
                        xq=real_series(zq,m);core=xq[:,origin:origin+n]
                        # Use separate roots for Standard and PCM. For the total local waveform
                        # the periodic Standard residual is evaluated on the extended lattice.
                        ip_ext=ip[0,(np.arange(m)-origin)%n]
                        zi_ext=series(ip_ext[None,:])
                        # Extend the periodic component across a whole number of periods; for
                        # long noncommensurate records use the local continuous samples for jets.
                        ztot=zq+zi_ext
                        xtot=xq+ip_ext
                        if protected:
                            use=w <= 2*np.pi*(20000 if view.endswith('audio') else fs/32)/(fs/16)+1e-10
                            t=shifts(ztot[:,use],w[use],xtot,p,anchors,off,fs,True,origin)
                        else:t=shifts(ztot,w,xtot,p,anchors,off,fs,True,origin)
                    else:
                        core=real_series(zq,n)
                        ztot=zq+zi;t=shifts(ztot,w,None,p,anchors,off,fs)
                    xc=core+ip
                    cross=2*np.mean(core*ip,axis=1)
                    def values(x,z):
                        result=waves(x,z,w,fs,ref,split,cross)
                        if interior:
                            for j in range(3):
                                dd=real_series(z*(1j*w*fs/16)**j,m)[:,origin:origin+n]
                                result[:,7+j]=np.mean(dd*dd,axis=1)
                        return result
                    qv=values(core,zq);tv=values(xc,ztot)
                    # Reuse Standard-only records as stage one. Signed timing increments
                    # are the differences of independently solved local displacements.
                    for j,id in enumerate(ids):
                        keys.append((*id,vi));out_w.append([qv[j],tv[j]])
                        out_t.append(t[j]);extent.append([0,0])
                return
            trials=[(name,bank,seed) for name,bank,_,_ in names for seed in ([0] if name in ('standard','nearest') else seeds)]
            batch=2 if n>50000 else 24
            for start in range(0,len(trials),batch):evaluate(trials[start:start+batch])
        baselines.clear()
    names=[v[0] for v in coeffs[32]]
    codes=np.array([[o,b,names.index(l),seed,v] for o,b,l,seed,v in keys],dtype=np.int32)
    pending=output.with_suffix('.tmp.npz')
    np.savez_compressed(pending,keys=codes,wave=np.asarray(out_w),timing=np.asarray(out_t),
                        faults_clips=np.array(extent,np.uint8),names=names,views=views,wave_fields=WAVE,
                        timing_fields=TIME,features=LABELS,band_hz=s.band*fs/768000,period=n)
    pending.replace(output)
    print(output.name,len(keys),flush=True)
def run(case):
    if not getattr(run,'ready',False):init_large();run.ready=True
    return arrays(case)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--workers',type=int,default=3);ap.add_argument('--only');args=ap.parse_args()
    (D/'cases').mkdir(exist_ok=True)
    tasks=[(sh,b,fs,sorted(off)) for (sh,b),off in jobs().items() for fs in (768000,705600) if args.only is None or sh==args.only]
    tasks.sort(key=lambda t:(t[0]=='exact-edge',not (t[0].startswith('hold') or (t[0],t[1]) in OLD),len(t[3])))
    with ProcessPoolExecutor(args.workers) as pool:list(pool.map(run,tasks,chunksize=1))
