"""Replicate a matched pulse with 32 independent realizations of each stream."""
from fixtures import *
from banks import table
from scipy import fft
def main():
    init_large();s=stimulus('pulse',20000);h,l=s.grid(1536,44);y=standard(h[::16].copy());ei=(y-h)-l
    rows=[];traces={};n=len(y);guard=24576;x=y[np.arange(-8192-guard,n+guard)%n]
    for fs in (705600,768000):
        for bits in (24,32):
            for name,sos,*_ in candidates(fs,bits):
                for view in ('full','protected-audio','protected-source'):
                    seeds=[0] if name in ('nearest','standard') else range(2201,2233)
                    g=transfer(view,fft.rfftfreq(n+2*guard,1/fs),fs)
                    interp=fft.irfft(fft.rfft(ei)*transfer(view,fft.rfftfreq(n,1/fs),fs))
                    a=[]
                    for seed in seeds:
                        hi,lo,_=encode(x,name,sos,bits,seed)
                        e=(hi+lo)[8192:]
                        q=e[guard:guard+n] if view=='full' else fft.irfft(fft.rfft(e)*g)[guard:guard+n]
                        a.append(interp+q)
                    a=np.array(a);avg=a.mean(0);peak=n//2+3;noise=a-avg
                    rows.append(dict(rate=fs,bits=bits,name=name,view=view,seeds=len(a),
                        single_rms=np.sqrt(np.mean(a*a)),coherent_rms=np.sqrt(np.mean(avg**2)),
                        incoherent_rms=np.sqrt(np.mean(noise*noise)),coherent_pre=max(abs(avg[:peak])),coherent_post=max(abs(avg[peak:])),
                        pre_energy=np.mean(np.sum(a[:,:peak]**2,axis=1))/fs,post_energy=np.mean(np.sum(a[:,peak:]**2,axis=1))/fs))
                    if fs==768000 and bits==32:
                        traces[name+'_'+view]=np.stack([np.sqrt(np.mean(a.reshape(len(a),-1,8)**2,axis=(0,2))),np.sqrt(np.mean(avg.reshape(-1,8)**2,axis=1))])
    table('coherent-echo.csv',rows);np.savez_compressed(D/'coherent-envelope.npz',**traces)
if __name__=='__main__':main()
