"""Compare lower-gain IIR choices. Verify arithmetic for subnormals, rails and dither moments."""
from diagnostics import *
def main():
    rows=[];mom=[];distribution=[];identity=[];tuning=[]
    choices=read('order-cost.csv')
    for fs in rates[2:]:
        for b in (24,32):
            r=next(r for r in choices if r['fs']==str(fs) and r['bits']==str(b) and r['guard']=='40000' and r['target']=='-330' and r['objective']=='peak')
            n=int(r['n']);s=bank(fs,n,r['kind'],float(r['rp']),float(r['rs']))
            from certificates import interval
            f=np.unique(np.r_[np.linspace(0,fs/2,65537),20000,40000]);x=stimulus('multitone',524288,fs,b)
            for seed in (11,23,47):
                q=Quant(s,b,4,seed=seed);y,_=q.process(x)
                rows.append(dict(fs=fs,bits=b,order=n,kind=r['kind'],rs=r['rs'],rp=r['rp'],seed=seed,guard_bound=interval(s,f[f<=40000],fs),peak_bound=interval(s,f,fs),**measure(x,y,fs,b)))
            t0=time.thread_time();q=Quant(s,b,4)
            for _ in range(6):q.process(x)
            tuning.append(dict(fs=fs,bits=b,order=n,cpu_pct=(time.thread_time()-t0)*fs/(6*len(x))*100))
    for b in (24,32):
        fs=768000;p=next(r for r in getchoices() if r['fs']==fs and r['bits']==b)
        s=p['sos'];step=2.**(1-b);x=stimulus('multitone',524288,fs,b)
        for name,amp in [('full',1),('half',.5),('off',0)]:
            for level in (1.,2**-24,2**-70):
                v=Quant(s,b,seed=2143,amp=amp);sig=x*level;y,t=v.process(sig,trace=True)
                E=t[:,:,0];dr=t[:,:,2]
                mom.append(dict(bits=b,amp=amp,signal_multiplier=level,innovation_mean=E.mean(),innovation_std=E.std(),innovation_min=E.min(),innovation_max=E.max(),dither_std=dr.std(),dither_mean=dr.mean(),dither_min=dr.min(),dither_max=dr.max(),**measure(sig,y,fs,b)))
                for tag,arr in [('innovation',E),('dither',dr)]:
                    cnt,edges=np.histogram(arr,bins=np.linspace(-1.5,1.5,61))
                    for lo,hi,k in zip(edges,edges[1:],cnt):distribution.append(dict(bits=b,amplitude=amp,level=level,series=tag,lower_lsb=lo,upper_lsb=hi,count=k))
        vals=np.r_[0.,np.nextafter(0.,1.),np.nextafter(0.,-1.),.37,-.8,1.,-1.,np.nextafter(1.,0.),np.nextafter(-1.,0.),2.**np.arange(-305,-6,8),x[:300,0]]
        a=np.stack([vals,-vals],axis=1);v=Quant(s,b);y,_=v.process(a);h,l=residual(a,y,b)
        for i in range(len(a)):
            for c in (0,1):assert Fraction(float(h[i,c]))+Fraction(float(l[i,c]))==Fraction(int(y[i,c]),2**(b-1))-Fraction(float(a[i,c]))
        worst=np.tile(np.array([np.finfo('f8').max,-np.finfo('f8').max]),(8,1)); yy,_=v.process(worst)
        assert (yy[:,0]==2**(b-1)-1).all() and (yy[:,1]==-2**(b-1)).all()
        identity.append(dict(bits=b,exact_dyadic_checks=a.size,extreme_finite_rail_checks=yy.size,mismatches=0))
    save('low-gain.csv',rows);save('low-gain-cost.csv',tuning);save('innovation.csv',mom);save('innovation-histogram.csv',distribution);save('dyadic-checks.csv',identity)
if __name__=='__main__':
    import time
    main()
