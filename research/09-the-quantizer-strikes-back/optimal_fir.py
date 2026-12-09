"""80-decimal Levinson search for each order's minimum weighted integrated error."""
from design import *
import mpmath as mp
from scipy.fft import rfft

def designs(fs,maxorder,wa,wg,guard):
    # Autocorrelation of positive piecewise-constant weight, normalized in Hz.
    mp.mp.dps=80;ny=mp.mpf(fs)/2;g=mp.mpf(guard)/ny;a=mp.mpf(20000)/ny
    weight=[1+(wg-1)*g+(wa-wg)*a]+[((wg-1)*mp.sinpi(k*g)+(wa-wg)*mp.sinpi(k*a))/(k*mp.pi) for k in range(1,maxorder+1)]
    h=[mp.mpf(1)];err=weight[0]
    for k in range(1,maxorder+1):
        rho=-mp.fdot(h,weight[k:0:-1])/err
        h=[*h,0]+np.array([0,*reversed(h)],object)*rho
        err*=1-rho*rho
        if k in (4,6,8,10,12,14,16,18,20,24,28,32,40,48,64,80,96,128):
            yield np.array(h,float)

def main():
    rows=[];chosen={}
    for fs in rates:
        f=np.fft.rfftfreq(16384,1/fs);ib=f<=20000;gb=f<=40000;e=[]
        for ad in (100,130,150,170,190,210,240):
            for gd in (16,36,60,84):
                for h in designs(fs,128,mp.mpf(10)**(mp.mpf(ad)/10),mp.mpf(10)**(mp.mpf(gd)/10),40000):
                    p=abs(rfft(h,16384))**2
                    pe=abs(np.exp(-2j*np.pi*np.outer([20000,40000],np.arange(len(h)))/fs)@h)**2
                    r=dict(fs=fs,order=len(h)-1,wa_db=ad,wg_db=gd,suppression=db(np.trapezoid(np.r_[p[ib],pe[0]],np.r_[f[ib],20000])/20000),
                           guard=db(max(max(p[gb]),*pe)),peak_gain=db(max(p)),total_gain=db(sum(h*h)),l1=sum(abs(h)))
                    rows.append(r);e.append((r,h))
        for b in (24,32):
            ok=[(r,h) for r,h in e if r['guard']<-.1 and r['suppression']+flat(fs,b)<-332]
            if ok:
                peak=min(r['peak_gain'] for r,_ in ok)
                r,h=min(((r,h) for r,h in ok if r['peak_gain']<peak+3),key=lambda t:(t[0]['order'],t[0]['peak_gain']))
                chosen[f'{fs}-{b}']={**r,'bits':b,'predicted':r['suppression']+flat(fs,b),'h':h.tolist()}
    save('weighted-fir.csv',rows);(D/'weighted-selected.json').write_text(json.dumps(chosen,indent=2)+'\n')
if __name__=='__main__':main()
