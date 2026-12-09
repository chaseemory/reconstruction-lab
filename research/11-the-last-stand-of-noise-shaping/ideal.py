"""Discrete KKT relaxation; analytic monic normalization, optional PAVA and peak clipping."""
from base import *
from scipy import optimize
from itertools import product
def solve(fs,policy,S,weights,monotone=False,cap=np.inf,n=40):
    f,m=grid(fs,n);A=masks(f,fs);W=objective(f,fs);w=np.asarray(weights)@W
    terms=budgets(policy,S);a=np.stack([A[k] for k,v in terms]);target=np.array([m@A[k]*10**(-v/10) for k,v in terms]);u=10**(cap/10) if np.isfinite(cap) else np.inf
    sel=f>=(20000 if policy=='audio' else fs/32)
    def spectrum(loglam):
        q=w+np.asarray(loglam)@a
        if monotone:q=q.copy();q[sel]=optimize.isotonic_regression(q[sel],weights=m[sel],increasing=False).x
        lq=np.log(q);c=m@lq
        if np.isfinite(u) and c-min(lq)>np.log(u):
            c=optimize.brentq(lambda h:m@np.minimum(np.log(u),h-lq),c,c+max(lq)-min(lq)+20)
        return np.exp(np.minimum(np.log(u),c-lq))
    def res(l):return np.log(((a*m)@spectrum(l))/target)
    L=np.zeros(len(terms))
    for i in range(len(terms)):
        if res(L)[i]>1e-11:
            def fn(v):
                t=L.copy();t[i]=np.exp(v);return res(t)[i]
            if fn(95)>0:raise ValueError('cap infeasible')
            L[i]=np.exp(optimize.brentq(fn,-50,95))
        if max(res(L))<=1e-9 and np.all((L==0)|(abs(res(L))<1e-8)):break
    if any((L>0)&(abs(res(L))>1e-8)):
        # Each single active constraint is a possible optimum at a nested boundary.
        for i in range(2):
            one=np.zeros(2);vec=np.eye(2)[i]
            if res(one)[i]<=0:continue
            v=optimize.brentq(lambda v:res(vec*np.exp(v))[i],-50,95);one=vec*np.exp(v)
            if max(res(one))<1e-8:L=one;break
        else:
            sol=optimize.least_squares(lambda v:res(np.exp(v)),np.log(np.maximum(L,1)),bounds=(-65,95),gtol=1e-13,ftol=1e-13,xtol=1e-13,max_nfev=300)
            L=np.exp(sol.x)
    P=spectrum(L);err=max(0.,max(res(L)));assert err<1e-6 and abs(m@np.log(P))<2e-9,(fs,policy,S,err)
    stats=rawstats(P,m,W,A)
    return dict(**stats,objective=float(m@(P*w)),log_mean=float(m@np.log(P)),violation=err),f,P
def main():
    out=[];spectra={}
    for fs,policy in product(RATES,POLICIES):
        path=f'checkpoints/ideal-{fs}-{policy}.csv'
        for S in TARGETS:
            for shape in ('free','strict'):
                for lab,weight in [('M0',[1,0,0]),('M2',[0,1,0]),('M4',[0,0,1]),('mean',[1/3]*3)]:
                    r,f,p=solve(fs,policy,S,weight,shape=='strict');out.append(dict(fs=fs,policy=policy,S=S,envelope=shape,objective_name=lab,cap='inf',**r))
                    if fs==768000 and policy=='source' and S in (0,20,60,120):
                        spectra[f'{shape}_{lab}_{S}']=p;spectra['frequency']=f
                # Max of the concave dual over the unit simplex gives the minimax value.
                def dual(x):
                    weight=[x[0],x[1],1-sum(x)]
                    if min(weight)<-1e-12:return 1e4+abs(min(weight))
                    weight=np.maximum(weight,0);r,_,_=solve(fs,policy,S,weight,shape=='strict');return -np.log(r['objective'])
                choices=[np.array([1.,0]),np.array([0.,1]),np.array([0.,0])]
                # Test vertex optimality first; most strictly monotone solutions maximize J4.
                for i,v in enumerate(choices):
                    weight=np.eye(3)[i];r,_,_=solve(fs,policy,S,weight,shape=='strict')
                    if max(r[k] for k in ('J0','J2','J4'))<r['objective']*(1+1e-8):break
                else:
                    result=optimize.minimize(dual,[.5,.2],bounds=[(0,1)]*2,constraints=[dict(type='ineq',fun=lambda x:1-sum(x))],method='SLSQP',options=dict(ftol=1e-11,maxiter=60))
                    v=result.x;weight=np.maximum([*v,1-sum(v)],0);weight/=sum(weight);r,_,_=solve(fs,policy,S,weight,shape=='strict')
                out.append(dict(fs=fs,policy=policy,S=S,envelope=shape,objective_name='minimax',cap='inf',dual_weights=str(list(map(float,weight))),primal_gap=max(r[k] for k in ('J0','J2','J4'))-r['objective'],**r))
        write(path,[r for r in out if r['fs']==fs and r['policy']==policy])
    write('ideal.csv',out);np.savez_compressed(D/'ideal-spectra.npz',**spectra)
if __name__=='__main__':main()
