"""Compare selective compensation using the high-dynamic-range meter at the same resolution."""
from highmeter import *
from free_qual import selected
def main():
    init_large();rows=[]
    for name,fs,b,s in list(candidates())+list(selected()):
        if fs!=768000 or b!=32 or name not in ['deep','free18n32','free18n48','shelf18','shelf36']:continue
        for order in ['original','balanced','reverse']:
            a=ordering(s,order,fs)
            for mode in ['split','prefix','last2','DD']:
                for seed in [17,71]:
                    n=262144;x=stimulus('multitone',n+32768,fs,b)
                    if mode=='split':y,_=Quant(a,b,4,seed=seed).process(x)
                    else:y,_=extended(a,x,b,seed,{'prefix':1,'last2':2,'DD':0}[mode])
                    h,l=residual(x[32768:],y[32768:],b)
                    val,mean,blocks=meter(131072,fs,0,np.column_stack([h[:,0],l[:,0]]).tobytes())
                    rows.append(dict(policy=name,fs=fs,bits=b,order=order,arithmetic=mode,seed=seed,frames=n,
                            audible_dbfs=val,total_dbfs=10*np.log10(np.mean(h*h)),mean=mean))
                save('selective.csv',rows)
if __name__=='__main__':main()
