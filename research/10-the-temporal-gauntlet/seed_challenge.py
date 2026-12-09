"""Paired independent seed challenge for close full-band rankings and held-out prediction."""
from fixtures import *
from observe import *
from banks import table
def main():
    init_large();rows=[];data={};fs=768000
    for sh,b in [('hold1',15500),('hold2',20500),('asymmetric',20000),('background',5000)]:
        s=stimulus(sh,b);off=44;n=s.L*16;h,l=s.grid(n,off);y=standard(h[::16].copy())
        p,anc=geometry(s,'full',fs);anc=[a for a in anc if a[0] in (0,2,4)]
        wi=2*np.pi*fft.rfftfreq(n,1/16);ei=(y-h)-l;zi=series(ei[None,:])
        base=shifts(zi,wi,None,p,anc,off,fs)[0,:,0]
        x=y[np.arange(-11264,n)%n]
        for depth in (24,32):
            for name,bank,*_ in candidates(fs,depth):
                if name in ('nearest','standard'):continue
                ts=[];states=[]
                for start in range(0,256,32):
                    q=[]
                    for seed in range(10001+start,10033+start):
                        hi,lo,_=encode(x,name,bank,depth,seed);q.append((hi+lo)[11264:])
                    z=series(np.array(q))+zi
                    result=shifts(z,wi,None,p,anc,off,fs)
                    ts.extend(result[:,[0,2,4],0]-base[[0,2,4]])
                    states.extend(result[:,[0,2,4],5])
                tag=f'{sh}_{depth}_{name}';data[tag]=np.array(ts);data[tag+'_status']=np.array(states,dtype=np.int8)
    np.savez_compressed(D/'independent-seeds.npz',**data)
    rng=np.random.default_rng(15073);resampling=rng.integers(0,256,(4096,256))
    for sh in ('hold1','hold2','asymmetric','background'):
        for depth in (24,32):
            for x,y in [('retune360','lowgain'),('retune360','compact'),('reach400R','deep'),('free18n48guard12','free18n48'),('reach14','ensemble31'),('flat','retune360'),('free12n32','free18n32')]:
                for i,feat in enumerate(('peak','rise0','slope')):
                    a=data[f'{sh}_{depth}_{x}'][:,i];b=data[f'{sh}_{depth}_{y}'][:,i]
                    valid=np.isfinite(a)&np.isfinite(b)
                    if valid.any():
                        a=np.where(valid,a,np.nan);b=np.where(valid,b,np.nan)
                        boot=10*np.log10(np.nanmean(a[resampling]**2,axis=1)/np.nanmean(b[resampling]**2,axis=1))
                        rows.append(dict(fs=fs,bits=depth,shape=sh,feature=feat,a=x,b=y,matched=int(valid.sum()),rms_ratio_db=10*np.log10(np.nanmean(a*a)/np.nanmean(b*b)),lower95=np.nanquantile(boot,.025),upper95=np.nanquantile(boot,.975)))
    table('paired-seed-intervals.csv',rows)
if __name__=='__main__':main()
