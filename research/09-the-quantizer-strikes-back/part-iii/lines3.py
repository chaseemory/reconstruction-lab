"""Seed-coherent residual tests at harmonics and two-tone IM products, matched block phase."""
from runtime3 import *
from scipy.stats import f as fdist
from measure import window
def main():
    init_large();rows=[]
    from free_qual import selected
    free='--free' in sys.argv
    for name,fs,b,s in (selected() if free else policies(True)):
        if not free and (fs<700000 or name not in ('deep','lowgain','bounded18n32')):continue
        n=32768;blocks=8;i=np.arange(n*(blocks+1));w=window(n);k1=round(997*n/fs);k2=round(6713*n/fs)
        for label,level,dc in [('silence',0,0),('dc',0,.12345),('sub-LSB',2.**(-b-4),.0),('multitone',.31,.1)]:
            x=level*(np.sin(2*np.pi*k1*i/n)+.3*np.cos(2*np.pi*k2*i/n))+dc
            x=np.stack([x,x],axis=1)
            ks=sorted({k1,k2,k1*2,k1*3,k2*2,k2*3,k2-k1,k2+k1,2*k2-k1})
            obs=[]
            for seed in [3,13,37,41,67,97,151,271,359,521,911,1021,1237,1777,2309,3079]:
                y,_=Quant(s,b,4,seed=seed).process(x);h,l=residual(x,y,b)
                spec=lambda z:np.fft.rfft(w*z[n:,0].reshape(blocks,n),axis=1)[:,ks].mean(axis=0)
                obs.append(2*(spec(h)+spec(l))/sum(w))
            obs=np.array(obs);S=len(obs);critical=2*(S-1)/(S-2)*fdist.ppf(1-.01/len(ks),2,S-2)
            for j,k in enumerate(ks):
                u=np.stack([obs[:,j].real,obs[:,j].imag],axis=1);mean=u.mean(0);cov=np.cov(u.T)
                eig=np.linalg.eigvalsh(cov)
                t2=float(S*mean@np.linalg.pinv(cov)@mean)
                bound=np.linalg.norm(mean)+np.sqrt(critical*max(eig)/S)
                rows.append(dict(policy=name,fs=fs,bits=b,shape=label,seeds=S,blocks=blocks,bin=k,hz=k*fs/n,
                    coherent_peak_dbfs=20*np.log10(np.linalg.norm(mean)),upper99_family_dbfs=20*np.log10(bound),
                    hotelling_t2=t2,crit_family=critical,exceeds=bool(t2>critical)))
        save('coherent-lines-free.csv' if free else 'coherent-lines.csv',rows)
if __name__=='__main__':main()
