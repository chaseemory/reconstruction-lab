"""Measured density, coherent echo and response curves on independent continuous streams."""
from fixtures import *
from banks import response,table
from scipy import fft
def main():
    init_large();saved={};echo=[]
    for fs in (705600,768000):
        for b in (24,32):
            n=16384;count=8;hop=n//2
            taper=np.sin(np.pi*(np.arange(n)+.5)/n)**24
            f=fft.rfftfreq(n,1/fs);saved[f'f{fs}']=f
            sig=stimulus('asymmetric',20000);h,l=sig.grid(1536,44);y=standard(h[::16].copy())
            x=y[np.arange(-8192,(count-1)*hop+n)%len(y)]
            for name,s,*_ in candidates(fs,b):
                if name=='standard':continue
                out=[]
                for seed in (11,97,541):
                    hi,lo,_=encode(x,name,s,b,seed);e=(hi+lo)[8192:]
                    segments=np.array([e[i*hop:i*hop+n]*taper for i in range(count)])
                    power=abs(fft.rfft(segments))**2/(fs*(taper@taper));power[:,1:-1]*=2
                    out.append(power.mean(0))
                tag=f'{fs}_{b}_{name}'
                saved['measured_'+tag]=np.mean(out,axis=0)
                if name!='nearest':saved['predicted_'+tag]=abs(response(s,f,fs))**2*2.**(-2*b)/(fs/2)
    np.savez_compressed(D/'density.npz',**saved)
if __name__=='__main__':main()
