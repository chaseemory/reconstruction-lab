"""Resolve estimator edge leakage and seed spread before assigning extreme dBFS values."""
from highmeter import *
from scipy.special import roots_legendre
def main():
    init_large();rows=[]
    for name,fs,b,s in candidates():
        if name not in ('shelf18','shelf24','shelf36','bounded18n32','bounded18n48') or fs not in (384000,768000):continue
        for seed in (11,97,419,1031):
            # Keep one complete warmup block out of both tapered and literal measurements.
            n=262144;x=stimulus('multitone',n+32768,fs,b)
            for mode in ['split','double-double']:
                y,_=Quant(s,b,4,seed=seed).process(x) if mode=='split' else extended(s,x,b,seed,0)
                h,l=residual(x[32768:],y[32768:],b);buf=np.column_stack([h[:,0],l[:,0]]).tobytes()
                for size in ([65536,131072,262144] if seed==11 else [131072]):
                    value,mean,count=meter(size,fs,0,buf)
                    rows.append(dict(policy=name,fs=fs,bits=b,seed=seed,mode=mode,n=size,blocks=count,stationary_dbfs=value,record_mean=mean))
            save('edge-convergence.csv',rows)
if __name__=='__main__':main()
