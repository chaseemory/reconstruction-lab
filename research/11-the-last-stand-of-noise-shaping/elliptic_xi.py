"""Additional Cauer shelving controls with a shared elliptic selectivity parameter."""
from base import *
from scipy import signal
from shelf_search import envelope
def ellipticbank(fs,n,fc,k,depth,modulus):
    def roots(k):
        a=10*np.log1p(k**-2)/np.log(10);b=10*np.log1p(k**-2/modulus)/np.log(10)
        _,p,_=signal.ellipap(n,a,b)
        t=p*np.tan(np.pi*fc/fs)
        return (1+t)/(1-t)
    sos=signal.zpk2sos(roots(k),roots(k*10**(depth/20)),1)
    return np.ascontiguousarray(sos[:,[1,2,4,5]])
def main():
    fgrid={fs:grid(fs,48) for fs in RATES};data=[];fail=[]
    for fs in RATES:
        f,m=fgrid[fs];fq=np.linspace(fs/32,fs/2,1025)
        A=masks(f,fs);W=objective(f,fs)
        for n in (2,4,6,8,12,16,20):
            for frac in (.9,1.,1.13):
                for depth in (3,6,12,16,24,32,40,55,80,100,130,155):
                    for mod in (1e-4,1e-9):
                        par=dict(fs=fs,n=n,fc=frac*fs/32,k=2.,depth=depth,mod=mod)
                        try:
                            s=ellipticbank(fs,n,par['fc'],2.,depth,mod)
                            p=abs(response(s,f,fs))**2;pu=abs(response(s,fq,fs))**2
                            if not np.all(np.isfinite(p)):raise ValueError('nonfinite response')
                            data.append(dict(**par,**rawstats(p,m,W,A),**{'draw'+str(k):envelope(pu[None,:],fq,fs,k)[0] for k in (2500,5000,10000)}))
                        except (ValueError,FloatingPointError) as e:fail.append(dict(**par,reason=str(e)))
    write('elliptic-grid.csv',data)
    (D/'elliptic-failures.json').write_text(json.dumps(fail))
if __name__=='__main__':main()
