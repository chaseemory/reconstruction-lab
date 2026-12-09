"""Weighted least-squares FIR and repeated-pole rational numerators in a Laguerre basis."""
from base import *
from scipy import linalg
from shelf_search import envelope
ORD=tuple(range(1,17))+(20,24)
FIELDS='order pole alpha metric band J0 J2 J4 audio source preserved smooth protected_audio protected_source peak draw2 draw5 draw10'.split()
def basis(f,fs,p,n):
    z=np.exp(-2j*np.pi*f/fs)
    return np.column_stack([z*np.sqrt(1-p*p)/(1-p*z)*((z-p)/(1-p*z))**k for k in range(n)]+[np.ones_like(z)])
def reduceqr(B,w):
    M=B*np.sqrt(w[:,None]);return np.linalg.qr(np.vstack((M.real,M.imag)),mode='r')
def main():
    for fs in RATES:
        f,m=grid(fs,40);W=objective(f,fs);A=masks(f,fs);fq=(np.arange(2048)+.5)*fs/4096
        for n in ORD:
            path=D/'checkpoints'/f'fit-{fs}-{n}.npz'
            if path.exists():continue
            data=[];coefs=[]
            for p in (0,.5,.8,.93):
                B=basis(f,fs,p,n);Q=basis(fq,fs,p,n)
                for band,(policy,mask) in enumerate([('audio',A['audio']),('source',A['source']),('joint',A['audio']+A['source']*.5),('smooth',A['smooth'])]):
                    Rp=reduceqr(B,m*mask)
                    for mi,w in enumerate([*W,W.mean(0)]):
                        R=reduceqr(B,w*m);alphas=np.arange(-8,158,4)
                        cs=[]
                        for alpha in alphas:
                            V=np.vstack((R,Rp*10**(alpha/20)))
                            c=np.linalg.lstsq(V[:,:-1],-V[:,-1],rcond=1e-14)[0]
                            cs.append(np.r_[c,1])
                        cs=np.array(cs);Ps=abs(cs@B.T)**2;Pu=abs(cs@Q.T)**2
                        norms=np.vstack([W,*[a/(m@a) for a in A.values()]])*m
                        moments=Ps@norms.T
                        data.extend(np.column_stack((np.tile([n,p],(len(cs),1)),alphas,np.tile([mi,band],(len(cs),1)),moments[:,:3],-db(moments[:,3:]),db(Pu.max(1)),*[envelope(Pu,fq,fs,u) for u in (2500,5000,10000)])))
                        coefs.extend(cs[:,:-1])
            tmp=path.with_suffix('.pending.npz');np.savez_compressed(tmp,fields=FIELDS,values=np.array(data),coefficients=np.array(coefs));tmp.replace(path)
            print(fs,n,len(data),flush=True)
if __name__=='__main__':main()
