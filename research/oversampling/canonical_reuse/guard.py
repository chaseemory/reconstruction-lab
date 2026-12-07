"""Check whether trading 0.415 percentage points of Nyquist buys a better shared packed bank."""
from deployment_search import *
def main():
    rows=[]
    for b in (*BETAS,39,40):
        if b in (39,40):master(b)
        for f in F:
            h=taps(b,f);d=effective_delta(h,f)
            if b in (39,40):e=response(h,f,stem(b)+f'-{f}')
            else:e=np.fromfile(T/(stem(b)+f'-{f}.grid'),'<f8')
            M=2*(len(e)-1);z=np.zeros(M);z[:len(h)]=d/f
            e+=fft.rfft(np.roll(z,-(len(h)//2))).real
            for g in [11.5,20]:
                rows.append(dict(beta=b,factor=f,**spectrum(h,f,e,g)))
    table('guard-comparison',rows)
if __name__=='__main__':main()
