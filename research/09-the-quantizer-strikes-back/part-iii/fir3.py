"""Extend the previous smooth log-spectrum FIR design at fixed 40 kHz guard."""
from study import *
from fir_frontier import impulse
from scipy.fft import rfft,rfftfreq
def main():
    rows=[]
    for fs in RATES:
        N=131072;f=rfftfreq(N,1/fs);idx=f<=20000
        for cap in CAPS:
            for width in [2500,7500,15000]:
                # The desired plateau gain is affine in the imposed low plateau loss.
                a=impulse(fs,41500,1,width,width)[1];b=impulse(fs,41500,101,width,width)[1]
                loss=1+100*(cap-.15-a)/(b-a)
                h,gain=impulse(fs,41500,loss,width,width)
                for n in [512,1024,2048,4096,8192,16384]:
                    t=h[:n+1].copy();t[n//2:]*=.5+.5*np.cos(np.linspace(0,np.pi,len(t)-n//2))
                    power=abs(rfft(t,N))**2
                    edge=abs(np.exp(-2j*np.pi*np.arange(len(t))*20000/fs)@t)**2
                    aud=db(np.trapezoid(np.r_[power[idx],edge],np.r_[f[idx],20000])/20000)
                    rows.append(dict(fs=fs,cap=cap,width=width,order=n,loss=loss,pred24=flat(fs,24)+aud,
                        pred32=flat(fs,32)+aud,guard=db(max(power[f<=40000])),peak=db(max(power)),total=db(t@t),
                        l1=sum(abs(t)),evaluation_floor_flag=aud < -260,stereo_products_per_second=2*n*fs))
    save('fir-extended.csv',rows)
if __name__=='__main__':main()
