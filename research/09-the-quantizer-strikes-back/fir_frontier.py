"""Finite approximations to the log-area bound. Unit feed-through, single feedback FIR."""
from design import *
from scipy.fft import rfft,irfft

def smooth(f,x,w):
    return .5-.5*np.cos(np.pi*np.clip((f-x)/w,0,1))
def impulse(fs,guard,loss,w1,w2):
    n=65536;f=np.fft.rfftfreq(n,1/fs)
    a=1-smooth(f,20000,w1)
    u=smooth(f,guard,w2)
    # Normalize mean log amplitude exactly on the discrete contour.
    gain=((len(f)-1)+(loss-1)*np.trapezoid(a))/np.trapezoid(u)-1
    logs=(-1-(loss-1)*a+(gain+1)*u)*(np.log(10)/20)
    cep=irfft(logs);cep[0]=0;cep[1:n//2]*=2;cep[n//2+1:]=0
    h=irfft(np.exp(rfft(cep)));h[0]=1.
    return h,gain
def main():
    rows=[];selected={}
    for fs in rates:
        ny=fs/2
        for b in (24,32):
            best=[]
            for guard in guards:
                for target in (-280,-330,-340):
                    loss=max(1,flat(fs,b)-target+4)
                    for width in (2500,7500,15000):
                        w1=min(width,max(1000,guard-20000));w2=min(width,ny-guard)
                        # -1 dB guard margin provided by delaying the positive gain ramp.
                        g=guard+min(1500,(ny-guard)/4)
                        h,gain=impulse(fs,g,loss,w1,min(w2,ny-g))
                        for n in (32,64,128,256,512,1024,2048,4096):
                            # Raised-cosine truncation of the tail reduces ripple in the low plateau.
                            taps=h[:n+1].copy();taps[n//2:]*=.5+.5*np.cos(np.linspace(0,np.pi,n+1-n//2))
                            N=16384;f=np.fft.rfftfreq(N,1/fs);pw=abs(rfft(taps,N))**2
                            ib=f<=20000;ga=f<=guard
                            # Include exact physical endpoints in both integrations and masks.
                            omega=np.exp(-2j*np.pi*np.array([20000,guard])/fs)
                            edge=abs(np.exp(-2j*np.pi*np.outer([20000,guard],np.arange(n+1))/fs)@taps)**2
                            rms=flat(fs,b)+db(np.trapezoid(np.r_[pw[ib],edge[0]],np.r_[f[ib],20000])/20000)
                            gm=db(max(pw[ga].max(),edge.max()));peak=db(pw.max())
                            row=dict(fs=fs,bits=b,target=target,guard=guard,width=width,order=n,predicted=rms,peak_gain=peak,total_gain=db(np.trapezoid(pw,f)/ny),guard_peak=gm,log_design_peak=gain,l1=sum(abs(taps)))
                            rows.append(row)
                            if rms<=target and gm<=0 and guard==40000 and target==-330:best.append((row,taps))
            if best:
                low=min(r['peak_gain'] for r,_ in best)
                r,t=min(((r,h) for r,h in best if r['peak_gain']<low+2),key=lambda v:(v[0]['order'],v[0]['peak_gain']))
                selected[str(fs)+'-'+str(b)]={**r,'h':t.tolist()}
    save('fir-frontier.csv',rows);(D/'fir-selected.json').write_text(json.dumps(selected)+'\n')
if __name__=='__main__':main()
