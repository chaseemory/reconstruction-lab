"""Parameterized analog shelving spectral factors, bilinearly mapped to monic digital SOS."""
from base import *
from scipy import signal
from itertools import product
ORDERS=tuple(range(1,17))+(20,24,32)
DEPTH=np.unique(np.r_[np.arange(.5,12,.5),np.arange(12,65,1),np.arange(65,183,2)])
TILTS=((0,0,0),(1,28000,65000),(1,24000,180000),(2,24000,240000),(2,45000,130000),(1,20000,340000))
FIELDS='order fc k depth tilt J0 J2 J4 audio source preserved smooth protected_audio protected_source peak draw2 draw5 draw10'.split()
def analog(n,k,depth):
    theta=(np.arange(n)+.5)*np.pi/n
    if k==0:
        poles=-np.sin(theta)+1j*np.cos(theta)
        return poles*10**(-depth[:,None]/(20*n)),np.broadcast_to(poles,(len(depth),n))
    def roots(q):
        mu=np.arcsinh(q)[:,None]/n
        return -np.sinh(mu)*np.sin(theta)+1j*np.cosh(mu)*np.cos(theta)
    return roots(np.full(len(depth),k)),roots(k*10**(depth/20))
def tilt_sos(fs,tilt):
    n,p,z=TILTS[tilt]
    return [[-np.exp(-2*np.pi*z/fs),0.,-np.exp(-2*np.pi*p/fs),0.]]*n
def sections(fs,n,fc,k,depth,tilt):
    z,p=analog(n,k,np.array([depth]));t=np.tan(np.pi*fc/fs)
    def digital(v):
        a=(1+t*v)/(1-t*v)
        return a[0]
    z,p=digital(z),digital(p)
    result=[]
    for i in range((n+1)//2):
        real=i==n//2 and n%2
        def row(v):return [-v[i].real,0.] if real else [-2*v[i].real,abs(v[i])**2]
        result.append(row(z)+row(p))
    return np.array(result+tilt_sos(fs,tilt))
def envelope(P,f,fs,width):
    # Integrate on contiguous equal-width ultrasonic bands. The last band ends at Nyquist.
    count=max(2,round((fs/2-fs/32)/width))
    cut=np.searchsorted(f,np.linspace(fs/32,fs/2,count+1))
    means=np.add.reduceat(P[:,cut[0]:],cut[:-1]-cut[0],axis=1)/np.diff(cut)
    gain=db(means)
    return np.max(np.maximum.accumulate(gain,axis=1)-gain,axis=1)
def scan(fs,n):
    N=2048;f=(np.arange(N)+.5)*fs/(2*N);m=np.ones(N)/N;A=masks(f,fs);W=objective(f,fs)
    for key,edge in [('audio',20000),('source',fs/32),('preserved',fs/32*.9809)]:
        A[key]=np.clip(edge*N/(fs/2)-np.arange(N),0,1)
    weights=np.row_stack([W,*[a/a.mean() for a in A.values()]])/N if hasattr(np,'row_stack') else np.vstack([W,*[a/a.mean() for a in A.values()]])/N
    tilts=[abs(response(tilt_sos(fs,i),f,fs))**2 for i in range(len(TILTS))]
    for fc in np.unique(np.r_[20000*np.array([.85,1.,1.08,1.2]),fs/32*np.array([.95,1.,1.07,1.18,1.35])]):
        x=np.tan(np.pi*f/fs)/np.tan(np.pi*fc/fs);t=np.tan(np.pi*fc/fs)
        for k in (0,.25,2.,20.):
            z,p=analog(n,k,DEPTH)
            logg=2*np.sum(np.log(abs(1-t*p))-np.log(abs(1-t*z)),axis=1)
            if k==0:
                logc=2*n*np.log(x)
                logpower=np.logaddexp(logc,-DEPTH[:,None]*np.log(10)/10)-np.logaddexp(logc,0)
            else:
                C=np.where(x<=1,np.cos(n*np.arccos(np.minimum(x,1))),np.cosh(n*np.arccosh(np.maximum(x,1))))
                c2=C**2
                logpower=np.log(c2+k*k)-np.log(c2+k*k*10**(DEPTH[:,None]/10))
            prototype=np.exp(logg[:,None]+logpower)
            for j in range(len(TILTS)):
                P=prototype*tilts[j];mom=P@weights.T
                meta=np.broadcast_to([n,fc,k,j],(len(DEPTH),4))
                yield np.column_stack((meta[:,:3],DEPTH,meta[:,3],mom[:,:3],-db(mom[:,3:]),db(P.max(axis=1)),*[envelope(P,f,fs,width) for width in (2500,5000,10000)]))
def main():
    for fs,n in product(RATES,ORDERS):
        path=D/'checkpoints'/f'grid-{fs}-{n}.npz'
        if path.exists():continue
        a=np.concatenate(list(scan(fs,n)));tmp=path.with_suffix('.pending.npz')
        np.savez_compressed(tmp,fields=FIELDS,values=a);tmp.replace(path)
        print(fs,n,len(a),flush=True)
if __name__=='__main__':main()
