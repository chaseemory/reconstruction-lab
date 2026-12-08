"""Apply the existing signal, estimator, kernel and high-precision oracles to new recipes."""
from shared import HERE, PREVIOUS, load, write
import argparse
import copy
from concurrent.futures import ProcessPoolExecutor
import importlib.util
import sys
import numpy as np
import transients as tr
import exact_edge
import timing_oracle
import spectral_stages
import checks

# The older study also has a file named temporal.py in a different directory.
spec=importlib.util.spec_from_file_location('broadband_temporal',PREVIOUS/'temporal.py')
echo=importlib.util.module_from_spec(spec)
spec.loader.exec_module(echo)

def stages_with_effective(*args):
    parts=original_attribution(*args)
    parts['effective_coefficient']=parts['coefficient']+parts['packing']
    return parts

original_attribution=tr.attribution
lab=tr.lab
raw=lab.bind('rawattr',[lab.ci,lab.ci,lab.F,lab.F,lab.F,lab.F,lab.F,lab.F,lab.F,lab.ci,lab.I,lab.F])

def edge_stages(y,high,low,k,b,f,period):
    """Use direct MPFR dots at selected phases without allocating a long period of folded MPFR taps."""
    h,q,hi,lo,_=tr.data(k,b,0.,f)
    step=16//f
    full=np.zeros_like(high);full[::step]=y
    x=high[::16].copy();xl=low[::16].copy()
    # Uniform interval coverage with a cycling phase, plus all branches around the crest.
    ix=np.arange(192)*len(y)//192+np.arange(192)%f
    ix=np.unique(np.clip(np.r_[ix,len(y)//2+np.arange(-2*f,2*f+1)],0,len(y)-1))
    pos=np.ascontiguousarray(ix*step,dtype=np.int32)
    def evaluate(main,tail,xlow):
        a=np.zeros(16*k+1);z=a.copy();a[::step]=main;z[::step]=tail
        out=np.empty((len(pos),4))
        raw(k,period,a,z,x,xlow,high,low,full,len(pos),pos,out)
        return out
    v=evaluate(h,q,xl)
    p=evaluate(np.zeros_like(h),(hi-h)+lo,np.zeros_like(x))
    pack=-p[:,1]
    total=(full[pos]-high[pos])-low[pos]
    parts=dict(finite=v[:,0],coefficient=v[:,1],input=v[:,2],packing=pack,arithmetic=v[:,3]-pack)
    assert np.max(abs(sum(parts.values())-total))<1e-28
    return {**parts,'total':total,'effective_coefficient':v[:,1]+pack}

def validate(job):
    label,mode,trumpet=job
    base=HERE/'validation'/str(label)
    base.mkdir(parents=True,exist_ok=True)
    r=load(HERE/'designs'/str(label)/'usable.csv')[0]
    k=int(r['k']);b=float(r['beta']);cut=int(r['edge_label'])/10000
    jobs=lambda:[(str(label),cut,k,b,0.)]
    def table(name,rows):
        if rows:write(base/(name+'.csv'),rows)
    if mode=='ordinary':
        tr.profiles=jobs;tr.table=table;tr.attribution=stages_with_effective;tr.run()
    elif mode=='timing':
        timing_oracle.profiles=jobs;timing_oracle.table=table;timing_oracle.main()
    elif mode=='edge-shifts':
        s=exact_edge.stimulus(cut);rows=[]
        for off in (0,7,16,44,64,128,191,255):
            high,low=s.grid(16*s.L,off)
            y=tr.render(high[::16].copy(),k,b,0.,16)
            vals=edge_stages(y,high,low,k,b,16,s.L)
            rows.append(dict(label=label,offset256=off,points=len(vals['finite']),
                             **{key:np.sqrt(np.mean(v*v)) for key,v in vals.items()}))
        table('edge-shift-stages',rows)
    elif mode=='origin':
        # Shift the time origin analytically by half a period. Fourier bin j
        # acquires the exact real multiplier (-1)^j on both signal and residual.
        s=exact_edge.stimulus(cut);features=s.features()
        local=copy.copy(s);local.c=s.c*np.where(s.bins%2,-1,1)
        anchors={key:(t-tr.mp.mpf(s.L)/2,m,level) for key,(t,m,level) in features.items()}
        high,low=s.grid(16*s.L,44);controls=[]
        for f in tr.FACTORS:
            y=tr.render(high[::16].copy(),k,b,0.,f)
            residual=lab.Residual((y-high[::16//f])-low[::16//f],s.L)
            original=lab.temporal(s,features,44,residual)
            residual.z[1::2]*=-1
            shifted=lab.temporal(local,anchors,44,residual)
            for key in ('peak_s','rise0_s','rise_time_s','decay_time_s','fwhm_s','slope_s'):
                controls.append(dict(label=label,factor=f,feature=key,period=s.L,original_s=original[key],
                                     centered_s=shifted[key],difference_s=original[key]-shifted[key]))
        table('timing-origin',controls)
    elif mode=='stress':
        rows=[]
        for hz in (23800,23900):
            s=lab.Signal('edge-burst',hz);features=s.features()
            for off in (0,7,44,128,191,255):
                high,low=s.grid(16*s.L,off)
                for name,support,beta in [('candidate',k,b),('canonical',4096,36.)]:
                    y=tr.render(high[::16].copy(),support,beta,0.,16)
                    e=(y-high)-low
                    vals=lab.temporal(s,features,off,lab.Residual(e,s.L))
                    rows.append(dict(label=label,recipe=name,hz=hz,shift256=off,
                                     peak=max(abs(e)),rms=np.sqrt(np.mean(e**2)),**vals))
        table('transition-transients',rows)
    elif mode=='structural':
        checks.profiles=jobs;checks.table=table;checks.read=lambda _:[]
        checks.run()
    elif mode=='spectral':
        echo.profiles=jobs;echo.table=table
        echo.sys.argv=['temporal.py',trumpet];echo.run()
        spectral_stages.profiles=jobs;spectral_stages.table=table;spectral_stages.main()
    else:
        s=exact_edge.stimulus(cut);features=s.features();rows=[];att=[]
        for off in (0,7,16,44,64,128,191,255):
            high,low=s.grid(16*s.L,off)
            for name,support,beta in [('candidate',k,b),('canonical',4096,36.)]:
                for f in tr.FACTORS:
                    y=tr.render(high[::16].copy(),support,beta,0.,f)
                    err=(y-high[::16//f])-low[::16//f]
                    vals=lab.temporal(s,features,off,lab.Residual(err,s.L))
                    info=dict(label=label,recipe=name,edge_fraction=cut,factor=f,offset256=off)
                    rows.append(dict(**info,peak=max(abs(err)),rms=np.sqrt(np.mean(err**2)),**vals))
                    if off==44:
                        for stage,v in edge_stages(y,high,low,support,beta,f,s.L).items():
                            att.append(dict(**info,stage=stage,points=len(v),peak=max(abs(v)),rms=np.sqrt(np.mean(v*v))))
        table('exact-edge',rows);table('exact-attribution',att)
    print(label,mode,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('labels',nargs='+',type=int)
    p.add_argument('--trumpet',default='/tmp/contour-os-trumpet.ogg')
    p.add_argument('--jobs',type=int,default=3)
    p.add_argument('--modes',nargs='+',choices=['spectral','edge','ordinary','structural','timing','stress','origin','edge-shifts'],default=['spectral','edge','ordinary','structural'])
    args=p.parse_args()
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(validate,[(l,m,args.trumpet) for m in args.modes for l in args.labels]))
