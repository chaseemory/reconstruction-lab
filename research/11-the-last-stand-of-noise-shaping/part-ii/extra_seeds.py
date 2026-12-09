"""Extend the four exact XI seed fixtures only for the new depth-specific Deep bank."""
from four import *
from fixtures import standard, stimulus, encode
from observe import geometry,series,shifts,fft
def main():
    init_large();out=[];fs=768000;off=44
    for sh,b,count in [('hold1',15500,2048),('hold2',20500,512),('background',5000,512),('asymmetric',20000,512)]:
        s=stimulus(sh,b);n=s.L*16;hi,lo=s.grid(n,off);y=standard(hi[::16].copy())
        p,anc=geometry(s,'full',fs);anc=[a for a in anc if a[0] in (0,2,4)]
        wi=2*np.pi*fft.rfftfreq(n,1/16);zi=series(((y-hi)-lo)[None,:]);base=shifts(zi,wi,None,p,anc,off,fs)[0,:,0]
        x=y[np.arange(-11264,n)%n]
        for bits in (24,32):
            path=HERE/'records'/f'seeds-{sh}-{bits}.npz'
            if not path.exists():
                obs=[]
                for batch in range(0,count,32):
                    q=[]
                    for seed in range(10001+batch,10033+batch):
                        h,l,_=encode(x,'Deep',bank('Deep',fs,bits),bits,seed);q.append((h+l)[11264:])
                    obs.extend(shifts(series(np.array(q))+zi,wi,None,p,anc,off,fs)[:,[0,2,4]])
                arr=np.array(obs);np.savez_compressed(path,shift=arr[:,:,0]-base[[0,2,4]],status=arr[:,:,5].astype('i1'))
            with np.load(path) as d, np.load(XI/'checkpoints'/path.name) as prev:
                rng=np.random.default_rng(27411)
                for name in PROFILES:
                    a=d['shift'] if name=='Deep' else prev[OLD_NAMES[name]]
                    for j,feature in enumerate(('peak','rise0','slope')):
                        valid=np.isfinite(a[:,j])&np.isfinite(prev['flat'][:,j]);v=a[valid,j]**2;w=prev['flat'][valid,j]**2
                        if len(v)==0:continue
                        ix=rng.integers(0,len(v),(2000,len(v)))
                        ci=db(v[ix].mean(1)/w[ix].mean(1))
                        out.append(dict(shape=sh,band=b,offset=off,fs=fs,bits=bits,profile=name,feature=feature,seeds=count,valid=len(v),rms_s=np.sqrt(v.mean()),relative_db=db(v.mean()/w.mean()),lo95=np.quantile(ci,.025),hi95=np.quantile(ci,.975),source='new' if name=='Deep' else 'XI'))
    save('seed-comparison.csv',out)
if __name__=='__main__':main()
