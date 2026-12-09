"""Independent SOS optimization with analytic derivatives in stable real Schur coordinates."""
from base import *
from shelf_search import sections,envelope
from scipy import optimize
def make(x):
    v=np.tanh(x.reshape(-1,2));return np.column_stack((v[:,0]*(1+v[:,1]),v[:,1])).reshape(-1,4)
def inverse(s):
    v=s.reshape(-1,2);return np.arctanh(np.clip(np.column_stack((v[:,0]/(1+v[:,1]),v[:,1])).ravel(),-.999997,.999997))
def design(fs,n,cap,shape,trial):
    f,m=grid(fs,28);edge=fs/32
    edges=np.linspace(edge,fs/2,73);fq=(edges[:-1]+edges[1:])/2
    freq=np.r_[f,fq];z=np.exp(-2j*np.pi*freq/fs);q=m*(f<edge);q/=sum(q)
    W=np.vstack([q,objective(f,fs)*m]);N=len(f);gain=10**(cap/10)
    indices=np.triu_indices(len(fq),1)
    def calc(x):
        v=np.tanh(x.reshape(-1,2));a=v[:,0]*(1+v[:,1]);b=v[:,1]
        poly=1+a[:,None]*z+b[:,None]*z*z;sign=np.tile([1,-1],n//2)
        P=np.exp(2*np.sum(np.log(abs(poly))*sign[:,None],axis=0))
        dl=2*np.stack((((1-v[:,0]**2)*(1+v[:,1]))[:,None]*z/poly,(1-v[:,1]**2)[:,None]*z*(v[:,0,None]+z)/poly),axis=1).real*sign[:,None,None]
        dl=dl.reshape(len(x),-1).T
        sums=W@P[:N];d=(W*P[:N])@dl[:N]
        ln=np.log(P[N:]);der=dl[N:]
        if shape=='strict':
            ce=np.diff(ln)+1e-7;je=np.diff(der,axis=0)
        elif shape=='relaxed':
            drop=ln[indices[1]]-ln[indices[0]];idx=np.argmin(drop)
            ce=np.array([np.log(10)/10+drop[idx]]);je=(der[indices[1][idx]]-der[indices[0][idx]])[None,:]
        else:ce=np.zeros(0);je=np.zeros((0,len(x)))
        return np.log(sums[0]),d[0]/sums[0],np.r_[gain-sums[1:],ce],np.vstack((-d[1:],je))
    x0=inverse(sections(fs,n,edge*(.88+.04*trial),(.5,2.,10.)[trial],min(150,cap*15+2),0))
    cache=None;point=None
    def ev(x,i):
        nonlocal point,cache
        if point is None or not np.array_equal(point,x):point=x.copy();cache=calc(x)
        return cache[i]
    r=optimize.minimize(lambda x:ev(x,0),x0,jac=lambda x:ev(x,1),method='SLSQP',bounds=[(-6.5,6.5)]*len(x0),
       constraints=[dict(type='ineq',fun=lambda x:ev(x,2),jac=lambda x:ev(x,3))],options=dict(maxiter=120,ftol=1e-9))
    s=make(r.x);fq=np.linspace(0,fs/2,8193);pu=abs(response(s,fq,fs))**2
    f,m=grid(fs,160);P=abs(response(s,f,fs))**2;stats=rawstats(P,m,objective(f,fs),masks(f,fs))
    draw=float(envelope(pu[None,:],fq,fs,5000)[0]);radius=max(max(abs(np.roots([1,*p[2:]]))) for p in s)
    ok=db(max(stats[k] for k in ('J0','J2','J4')))<=cap+.001 and draw<=dict(strict=.001,relaxed=1.001,free=np.inf)[shape] and radius<=.99
    return dict(fs=fs,n=n,cap=cap,shape=shape,trial=trial,success=bool(r.success),status=str(r.message),iterations=r.nit,accepted=bool(ok),radius=radius,draw5=draw,draw2=float(envelope(pu[None,:],fq,fs,2500)[0]),draw10=float(envelope(pu[None,:],fq,fs,10000)[0]),**stats,sos=s.tolist())
def main():
    # Source bandwidth is exactly 1/16 of output Nyquist for both rates.
    for cap in (.25,1.,2.):
        for shape in ('free','relaxed','strict'):
            path=D/'checkpoints'/f'pole-{cap}-{shape}.json'
            if not path.exists():
                data=[design(768000,n,cap,shape,i) for n in (2,4,6) for i in range(3)]
                path.write_text(json.dumps(data))
    out=[r for p in sorted((D/'checkpoints').glob('pole-*.json')) for r in json.loads(p.read_text())]
    write('pole-search.csv',[{k:v for k,v in r.items() if k!='sos'} for r in out])
if __name__=='__main__':main()
