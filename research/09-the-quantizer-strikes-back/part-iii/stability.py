"""A posteriori l1 bounds for the actual stored state-space realization."""
from study import P, RATES, bank, metrics, save
import json
import sys
import csv
import numpy as np
from scipy import signal

EPS=2.**-52
def policies(new=True):
    low=list(csv.DictReader((P.parent/'low-gain.csv').open()))
    for r in json.loads((P.parent/'finalists.json').read_text()):
        fs,b=r['fs'],r['bits']
        if fs not in RATES:continue
        label='deep' if r['policy']=='cap18' else 'compact'
        yield label,fs,b,np.array(r['sos']).reshape(-1,4)
        if label=='compact' and fs>=700000:
            t=next(t for t in low if int(t['fs'])==fs and int(t['bits'])==b)
            yield 'lowgain',fs,b,bank(fs,int(t['order']),t['kind'],float(t['rp']),float(t['rs']))
    if new:
        for r in json.loads((P/'bounded.json').read_text()):
            if r['policy'] not in ('bounded18n32','bounded18n48'):continue
            for b in [24,32]:yield r['policy'],r['fs'],b,np.array(r['sos'])
def ordering(s,method,fs):
    if method=='original':return np.ascontiguousarray(s)
    if method=='reverse':return np.ascontiguousarray(s[::-1])
    z=np.exp(-2j*np.pi*np.linspace(0,.5,1025))
    responses=[(1+r[0]*z+r[1]*z*z)/(1+r[2]*z+r[3]*z*z) for r in s]
    remaining=list(range(len(s))); idx=[]; prod=np.ones_like(z)
    while remaining:
        j=min(remaining,key=lambda k:max(abs(prod*responses[k])))
        idx.append(j);prod*=responses[j];remaining.remove(j)
    return s[idx]
def matrix(s):
    n=2*len(s);A=np.zeros((n,n));B=np.zeros(n)
    for j,(b,c,a,d) in enumerate(s):
        i=2*j;u=b-a;v=c-d
        A[i,:i:2]=u;A[i+1,:i:2]=v
        A[i,i:i+2]=[-a,1];A[i+1,i]=-d;B[i:i+2]=[u,v]
    return A,B
def certificate(s,early=False,direct=False):
    if not len(s):return {},[]
    A,B=matrix(s);n=len(A)
    # Include all state coordinates, all section input prefixes, and total feedback.
    H=np.vstack([np.eye(n),[[int(i%2==0 and i<2*j) for i in range(n)] for j in range(len(s)+1)]])
    X=np.eye(n);G=np.zeros_like(A);g=np.zeros(len(H))
    k=0
    while True:
        G+=abs(X);g+=abs(H@(X@B))
        X=A@X;k+=1
        if k>=128 and k%64==0 and np.linalg.norm(X,np.inf)<1e-12:break
        if early and k>=4096 and k%256==0 and np.linalg.norm(X,np.inf)<1e-4:break
        if k>=(16384 if early else 32768):break
    # Positive reductions inflated for roundoff in the bounds themselves.
    inflate=1+64*(k+n)*EPS
    norm=lambda x: float(np.linalg.norm(x,np.inf))*inflate
    N=norm(G);an=norm(A);bn=norm(B)
    eta=norm(X)+4*n*EPS*an*N+1e-290
    if eta>=1:return dict(certified=False,defect=eta),[]
    GN=N/(1-eta)*inflate
    err=bn*(GN*eta+8*n*EPS*N)*inflate+1e-290
    hnorm=abs(H).sum(axis=1)
    if direct:
        # The innovation has a specific input column B. Certifying this
        # separately avoids the gain of entirely different injection directions.
        v=B.copy();summed=np.zeros(n);g=np.zeros(len(H))
        for i in range(k):
            summed+=abs(v);g+=abs(H@v);v=A@v
        defect_b=norm(v)+4*n*EPS*norm(abs(A)@summed)+1e-290
        err=(GN*defect_b+4*n*EPS*norm(summed))*inflate
    gg=(g*inflate+hnorm*err)*inflate
    e=1.50000001
    # A uniform additive error per coordinate per step, allowing FMA, separate
    # multiply, prefix and feedback sums, gradual underflow and either stereo lane.
    alpha=64*(len(s)+4)**2*EPS
    s0=e*max(gg[:n]);small=GN*alpha
    if small>=1:return dict(certified=False,defect=eta),[]
    S=(s0+small)/(1-small)*inflate+1e-280
    bound=(e*gg+hnorm*GN*alpha*(1+S))*inflate+1e-280
    fb=bound[-1]*(1+4*n*EPS)+1e-280
    innov_error=16*EPS*(fb+5)
    certified=innov_error<e-1.5 and S<1e100
    rows=[dict(section=j+1,state1_lsb=bound[2*j],state2_lsb=bound[2*j+1],
               input_lsb=e+bound[n+j]+alpha*(1+S)) for j in range(len(s))]
    return dict(certified=bool(certified),iterations=k,defect=eta,small_gain=small,
        max_state_bound=S,feedback_bound=fb,output_residual_bound=fb+e+innov_error,
        positive_rail_reserve=fb+e+innov_error+1,negative_rail_reserve=fb+e+innov_error,
        innovation_upper=e,l1_ntf_upper=1+gg[-1],arithmetic_state_disturbance_bound=alpha*(1+S)),rows
def main():
    cert=[]; detail=[]; roots=[];cache={}
    for name,fs,b,s in policies('--historical' not in sys.argv):
        if not len(s):continue
        for method in ['original','reverse','balanced']:
            a=ordering(s,method,fs);key=dict(policy=name,fs=fs,bits=b,ordering=method)
            k=a.tobytes()
            if k not in cache:cache[k]=certificate(a)
            result,rows=cache[k];cert.append(dict(**key,**result));detail.extend(dict(**key,**r) for r in rows)
            if method=='original':
                for j,row in enumerate(a):
                    for kind,poly in [('pole',row[2:]),('zero',row[:2])]:
                        for z in np.roots([1,*poly]):
                            roots.append(dict(**key,section=j+1,kind=kind,real=z.real,imag=z.imag,radius=abs(z),
                                              frequency_hz=np.angle(z)*fs/(2*np.pi)))
    save('stability.csv',cert);save('section-bounds.csv',detail);save('roots.csv',roots)
if __name__=='__main__':main()
