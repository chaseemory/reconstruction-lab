"""Additional matched RNG seeds, actual trigonometric feature solvers and paired intervals."""
from base import *
from fixtures import init_large,stimulus,standard,encode
from observe import geometry,series,shifts,fft
def main():
    init_large();out=[];fs=768000;off=44
    banks={'flat':np.empty((0,4)),**{r['name']:np.array(r['sos']) for r in all_banks() if r['fs']==fs}}
    for sh,b,count in [('hold1',15500,2048),('hold2',20500,512),('background',5000,512),('asymmetric',20000,512)]:
        s=stimulus(sh,b);n=s.L*16;hi,lo=s.grid(n,off);y=standard(hi[::16].copy())
        p,anc=geometry(s,'full',fs);anc=[a for a in anc if a[0] in (0,2,4)]
        wi=2*np.pi*fft.rfftfreq(n,1/16);zi=series(((y-hi)-lo)[None,:]);baseline=shifts(zi,wi,None,p,anc,off,fs)[0,:,0]
        x=y[np.arange(-11264,n)%n]
        for bits in (24,32):
            path=D/'checkpoints'/f'seeds-{sh}-{bits}.npz'
            data=dict(np.load(path)) if path.exists() else {}
            if not set(banks).issubset(data):
                for name,sos in banks.items():
                    if name in data:continue
                    ts=[];status=[]
                    for start in range(0,count,32):
                        q=[]
                        for seed in range(10001+start,10033+start):
                            h,l,_=encode(x,name,sos,bits,seed);q.append((h+l)[11264:])
                        r=shifts(series(np.array(q))+zi,wi,None,p,anc,off,fs)
                        ts.extend((r[:,:,0]-baseline)[:,[0,2,4]]);status.extend(r[:,[0,2,4],5])
                    data[name]=np.array(ts);data[name+'_status']=np.array(status,dtype=np.int8)
                np.savez_compressed(path,**data)
            with np.load(path) as d:
                rng=np.random.default_rng(90214)
                for name in banks:
                    for j,feature in enumerate(('peak','rise0','slope')):
                        a=d[name][:,j];t=d['flat'][:,j];ok=np.isfinite(a)&np.isfinite(t)
                        if not ok.any():continue
                        a=a[ok]**2;t=t[ok]**2;ix=rng.integers(0,len(t),(2000,len(t)));ci=db(a[ix].mean(1)/t[ix].mean(1))
                        out.append(dict(name=name,fs=fs,bits=bits,shape=sh,feature=feature,matched=len(t),requested=count,ratio_db=db(a.mean()/t.mean()),lo95=np.quantile(ci,.025),hi95=np.quantile(ci,.975)))
    write('seed-intervals.csv',out)
if __name__=='__main__':main()
