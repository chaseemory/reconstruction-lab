"""Targeted shape, gain, reuse and FP64 coefficient-floor experiments."""
import csv,json,math
import numpy as np
from scipy import signal,optimize
from sweep import ROOT,prototype,spectrum,DB
from validate import ev
from temporal import grid
def widths(h,l,targets,size):
    r=spectrum(h,l,size);k=size//(2*l)
    pe=np.maximum.accumulate(abs(r[:k+1]-1))
    se=np.maximum.accumulate(abs(r[k:][::-1]))[::-1]
    for a in targets:
        t=10**(-a/20)
        p=np.searchsorted(pe,t,'right')-1
        s=len(se)-np.searchsorted(se[::-1],t,'right')
        if min(p,k-s)<0:continue
        yield [a,max(k-p,s)*(len(h)-1)/size]
def run():
    n=2049;l=4;size=65536;t=np.linspace(-1,1,n)
    with (ROOT/'shape_refinement.csv').open('w') as out:
        wr=csv.writer(out);wr.writerow(['family','parameters','target_db','halfwidth_bins'])
        for beta in np.arange(17.,33,.125):
            w=np.kaiser(n,beta)
            for row in widths(prototype(w),l,(160,180,200,220,240,260,280),size):
                wr.writerow(['kaiser',beta,*row])
        for count in (6,8,12,16,24,32):
            for sidelobe in range(140,321,10):
                w=signal.windows.taylor(n,count,sidelobe)
                for row in widths(prototype(w),l,(160,180,200,220,240,260,280),size):
                    wr.writerow(['taylor',f'{count}/{sidelobe}',*row])
        # Two smooth shape terms on top of beta, a total of three optimized parameters.
        # Fit amplitude error at fixed guard width, then validate against the entire grid.
        for beta in np.arange(16,33,.5):
            h=prototype(np.kaiser(n,beta));r=spectrum(h,l,size)
            basis=np.stack([spectrum(h*t**p,l,size) for p in (2,4)],axis=1)
            k=size//8
            err=r.copy();err[:k+1]-=1
            for guard in (5.5,6.5,7.5,8.5,9.5,10):
                half=math.ceil(guard*size/(n-1))
                # Keep the fine first 15 lobes and sample remote lobes throughout both bands.
                ix=np.r_[np.arange(0,k-half-480,13),np.arange(k-half-480,k-half+1),
                         np.arange(k+half,k+half+481),np.arange(k+half+481,size//2+1,13)]
                scale=max(abs(err[ix]))
                mat=np.vstack((basis[ix],-basis[ix]))/scale;rhs=np.r_[-err[ix],err[ix]]/scale
                res=optimize.linprog([0,0,1],A_ub=np.c_[mat,-np.ones(len(mat))],b_ub=rhs,
                                     bounds=[(-3,3),(-3,3),(0,None)],method='highs')
                if not res.success:continue
                a,b=res.x[:2];shape=1+a*t*t+b*t**4
                if min(shape)<-.001:continue
                for row in widths(h*shape,l,(160,180,200,220,240,260,280),size):
                    wr.writerow(['polynomial_kaiser',f'{beta}/{a:.9g}/{b:.9g}',*row])
    with (ROOT/'normalization.csv').open('w') as out:
        wr=csv.writer(out);wr.writerow(['factor','n','normalization','center','phase_dc_error','ripple_db','stop_db'])
        for l,n in ((4,16385),(2,8193)):
            h=np.fromfile(ROOT/f'coefficients/L{l}-N{n}-B31.f64','<f8')
            # Exact reference branch sums before converting the correction factor.
            phase=h.copy()
            for p in range(l):phase[p::l]/=math.fsum(h[p::l])
            globaldc=h*(l/math.fsum(h))
            for name,z in [('none',h),('global',globaldc),('phase',phase)]:
                size=1<<18;v=np.empty(size//2+1);assert grid(z,n,size,l,v)
                f=np.arange(len(v))/size
                wr.writerow([l,n,name,z[n//2],max(abs(math.fsum(z[p::l])-1)for p in range(l)),
                             DB*max(abs(v[f<=.5/l-10.25/(n-1)])),20*np.log10(max(abs(v[f>=.5/l+10.25/(n-1)])))])
if __name__=='__main__':run()
