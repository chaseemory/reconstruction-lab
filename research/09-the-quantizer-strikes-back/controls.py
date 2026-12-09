"""Test the binomial NTF against real PCM and the separate high-precision sine-power integral."""
from diagnostics import *
def main():
    mp.mp.dps=65;rows=[]
    for fs in (192000,384000,768000):
        for b in (24,32):
            x=stimulus('multitone',262144,fs,b)
            for n in (1,2,4,6,8,10,12,16):
                s=bank(fs,n,'dc');h=mp.quad(lambda u:(2*mp.sin(mp.pi*u/fs))**(2*n),[0,20000])/20000
                q=Quant(s,b);y,_=q.process(x)
                rows.append(dict(fs=fs,bits=b,order=n,quad_dbfs=flat(fs,b)+float(10*mp.log10(h)),peak_gain=20*n*np.log10(2),
                    total_gain=db(float(math.comb(2*n,n))),guard_gain=20*n*np.log10(2*np.sin(np.pi*40000/fs)),clips=q.stats()[0],**measure(x,y,fs,b)))
    save('difference-controls.csv',rows)
if __name__=='__main__':
    import math
    main()
