"""Complement target-driven IIR sweep with FIRs designed from an ultrasonic budget."""
from fir_frontier import impulse
from fir_runtime import *
def main():
    rows=[];best={}
    for fs in rates:
        f=fft.rfftfreq(32768,1/fs);j=np.searchsorted(f,20000);g=np.searchsorted(f,40000)
        for cap in [3,6,12,18,24,36]:
            for width in (2500,7500,15000):
                def proto(loss):return impulse(fs,41000,loss,width,min(width,fs/2-41000))
                # Mean log gain is affine in the specified plateau loss.
                g1=proto(1)[1];g2=proto(2)[1];loss=1+(cap-.4-g1)/(g2-g1)
                if loss<=1:continue
                h=proto(loss)[0]
                for n in (32,64,128,256,512):
                    k=np.arange(n+1);t=h[:n+1].copy();t[n//2:]*=.5+.5*np.cos(np.linspace(0,np.pi,n//2+1))
                    power=abs(fft.rfft(t,32768))**2
                    pad=(2*np.pi/32768)**2*np.sum(k*k*abs(t))/8
                    guard=20*np.log10(np.sqrt(max(power[:g+1]))+pad);peak=20*np.log10(np.sqrt(max(power))+pad)
                    if guard>0 or peak>cap:continue
                    edge=abs(np.exp(-2j*np.pi*20000*k/fs)@t)**2
                    reduction=db(np.trapezoid(np.r_[power[:j],edge],np.r_[f[:j],20000])/20000)
                    row=dict(fs=fs,cap=cap,order=n,width=width,pred24=flat(fs,24)+reduction,pred32=flat(fs,32)+reduction,peak_bound=peak,guard_bound=guard,total_gain=db(t@t))
                    rows.append(row)
                    ix=fs,cap
                    if ix not in best or reduction<best[ix][0]:best[ix]=reduction,row,t
    save('budget-fir.csv',rows)
    # Exercise the best protected 18 dB design at each rate on real integer output.
    out=W/'fir-budget.so';subprocess.run(['c++','-O3','-mcpu=native','-ffp-contract=off','-std=c++17','-shared','-fPIC',D/'fir.cpp','-o',out],check=True)
    l=ct.CDLL(str(out));l.fir_create.argtypes=[P,I,I,ct.c_uint64];l.fir_create.restype=P;l.fir_run.argtypes=[P,P,P,I];l.fir_destroy.argtypes=[P]
    trials=[]
    for (fs,cap),(_,r,h) in best.items():
        if cap!=18:continue
        for b in (24,32):
            x=stimulus('multitone',2**18,fs,b);y=np.empty(x.shape,'i4');state=l.fir_create(ptr(h),len(h)-1,b,39)
            start=time.thread_time();l.fir_run(state,ptr(x),ptr(y),len(x));cpu=time.thread_time()-start;l.fir_destroy(state)
            trials.append(dict(**r,bits=b,m1_cpu_pct=cpu/len(x)*fs*100,**measure(x,y,fs,b)))
    save('budget-fir-runtime.csv',trials)
if __name__=='__main__':main()
