"""Independent seed cohort at the single harmonic-family detection in the original scan."""
from runtime3 import *
from measure import window
from scipy.stats import f as fdist
def main():
    rows=[];w=window(32768)
    from free_qual import selected
    tests=list(csv.DictReader((P/'coherent-lines.csv').open()))+list(csv.DictReader((P/'coherent-lines-free.csv').open()))
    for t in tests:
        if t['exceeds']!='True':continue
        assert t['shape'] in ('dc','multitone')
        fs,b,k=int(t['fs']),int(t['bits']),int(t['bin'])
        s=next(s for name,rate,bits,s in list(policies(True))+list(selected()) if (name,rate,bits)==(t['policy'],fs,b))
        x=np.full((32768*9,2),.12345)
        if t['shape']=='multitone':
            n=32768;i=np.arange(len(x));k1=round(997*n/fs);k2=round(6713*n/fs)
            tone=.31*(np.sin(2*np.pi*k1*i/n)+.3*np.cos(2*np.pi*k2*i/n))+.1
            x=np.stack([tone,tone],axis=1)
        spectrum=[]
        for seed in np.random.default_rng(472613).integers(1,2**48,64):
            y=Quant(s,b,4,seed=int(seed)).process(x)[0];h,l=residual(x,y,b)
            comp=sum(np.fft.rfft(a[32768:,0].reshape(8,32768)*w,axis=1)[:,k] for a in [h,l])
            spectrum.append(2*comp.mean()/sum(w))
        u=np.array([[z.real,z.imag] for z in spectrum]);c=np.cov(u.T);mu=u.mean(0);n=len(u)
        stat=n*mu@np.linalg.solve(c,mu);prob=fdist.sf((n-2)*stat/(2*(n-1)),2,n-2)
        rows.append(dict(policy=t['policy'],fs=fs,bits=b,bin=k,hz=t['hz'],seeds=n,prior_T2=t['hotelling_t2'],
            heldout_T2=stat,heldout_p=prob,peak_dbfs=20*np.log10(np.linalg.norm(mu))))
    save('line-recheck.csv',rows)
if __name__=='__main__':init_large();main()
