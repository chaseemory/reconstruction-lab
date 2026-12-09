"""Invert ideal worst-moment budgets with primal-dual brackets at each reported point."""
from ideal import *
from functools import lru_cache
def minimax(fs,pol,S,strict):
    @lru_cache(None)
    def active(a,b):
        w=np.maximum([a,b,1-a-b],0.);w/=sum(w)
        r,_,_=solve(fs,pol,S,w,strict,n=64);J=np.array([r[k] for k in ('J0','J2','J4')]);val=w@J
        return val,J
    for a,b in [(1.,0.),(0.,1.),(0.,0.)]:
        val,J=active(a,b)
        if max(J)-val<1e-10:return val,max(J)
    def calc(x):
        v,j=active(*x);return -np.log(v),-(j[:2]-j[2])/v
    sol=optimize.minimize(calc,[.5,.2],jac=True,bounds=[(0,1)]*2,constraints=[dict(type='ineq',fun=lambda x:1-sum(x))],method='SLSQP',options=dict(ftol=1e-13,maxiter=100))
    val,J=active(*sol.x);return val,max(J)
def main():
    result=[]
    for fs in RATES:
        for pol in POLICIES:
            for shape in ('free','strict'):
                for target in (.25,.5,1,2,3,6,10):
                    def test(s):
                        lo,hi=minimax(fs,pol,s,shape=='strict')
                        return db(lo)-target
                    s=optimize.brentq(test,0,240,xtol=1e-7)
                    val,J=minimax(fs,pol,s,shape=='strict')
                    result.append(dict(fs=fs,policy=pol,envelope=shape,budget_db=target,ideal_suppression_db=s,dual_db=db(val),primal_db=db(J),duality_gap_db=db(J/val)))
    write('ideal-at-budget.csv',result)
if __name__=='__main__':main()
