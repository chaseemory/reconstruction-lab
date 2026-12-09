"""Test stationary Deep near its exact band budget, including the estimator's own edge bias."""
from four import *
from measure import stimulus,psd,window,residual
from scipy import fft
def expected(fs,b,n,oversample):
    # Expected modified periodogram for stationary white innovations. Convolve the continuous
    # two-sided spectrum with the normalized squared spectral window, then sample at FFT bins.
    size=n*oversample;f=fft.fftfreq(size,1/fs);p=abs(response(bank('Deep',fs,b),f,fs))**2
    ker=abs(fft.fft(window(n),n=size))**2;ker/=ker.sum()
    # A cyclic FFT convolution would cancel in binary64 at the deepest stopband.
    # Instead integrate the nonnegative window power directly over all included bins.
    freq=fft.rfftfreq(n,1/fs);result={}
    for label,edge in [('audio',20000),('source',fs/32)]:
        lim=np.flatnonzero(freq<=edge)[-1];mask=np.zeros(size)
        # The numerator's positive weights are all >=0. For each input frequency sum
        # squared window samples over the accepted positive and negative bin centers.
        for phase in range(oversample):
            a=ker[phase::oversample]
            # Sliding positive sums, independently accumulated to retain tiny sidelobes.
            # Only a bounded set of neighboring bin lobes matters for sin^24. Account
            # for omitted far sidelobes with the maximum spectral-gain tail bound.
            cutoff=128;offs=np.r_[np.arange(cutoff+1),np.arange(n-cutoff,n)]
            for h in offs:
                center=np.arange(-lim,lim+1)
                mask[((center+h)%n)*oversample+phase]+=a[h]
        val=2.**(-2*b)*(mask@p)/n
        local=np.ones(size,bool);local[:128*oversample]=False;local[-128*oversample:]=False
        bound=2.**(-2*b)*(2*lim+1)/n*ker[local].sum()*max(p)
        result[label]=(db(val),bound/val)
    return result
def main():
    init_large();stats=[];runs=[];rng=np.random.default_rng(19205)
    for fs in RATES:
        for b in (24,32):
            x=stimulus('multitone',524288+32768,fs,b)
            for seed in range(1801,1817):
                q=Quant(bank('Deep',fs,b),b,4,seed=seed);y=q.process(x)[0];assert not any(q.stats()[:2])
                h,l=residual(x[32768:],y[32768:],b)
                for n in (16384,65536):
                    f,p=psd(h,l,fs,n=n)
                    for label,edge in [('audio',20000),('source',fs/32)]:
                        v=p[f<=edge].sum()*f[1]
                        runs.append(dict(fs=fs,bits=b,seed=seed,block=n,band=label,power=v))
            for n in (16384,65536):
                e1=expected(fs,b,n,8);e2=expected(fs,b,n,16)
                for label in e1:
                    a=np.array([r['power'] for r in runs if (r['fs'],r['bits'],r['block'],r['band'])==(fs,b,n,label)])
                    draw=db(rng.choice(a,(4000,len(a))).mean(1));lo,hi=np.quantile(draw,[.025,.975])
                    stats.append(dict(fs=fs,bits=b,fft=n,band=label,seeds=len(a),frames_per_seed=524288,measured_dbfs=db(a.mean()),lo95=lo,hi95=hi,meter_expectation_dbfs=e2[label][0],grid_convergence_db=e2[label][0]-e1[label][0],tail_relative_bound=e2[label][1]))
    save('source-meter.csv',stats);save('source-meter-seeds.csv',runs)
if __name__=='__main__':main()
