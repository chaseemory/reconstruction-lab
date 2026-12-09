"""Peak-constrained ideal spectra, analytic step checks and quadrature convergence."""
from ideal import *
def main():
    out=[];compare=[]
    for fs in RATES:
        for cap in (.25,.5,1,2,3,6,10,12,18,24):
            for S in (0,3,6,10,15,20,25,30,40,60,90,120,150):
                for lab,weight in [('M2',[0,1,0]),('M4',[0,0,1]),('mean',[1/3]*3)]:
                    try:r,f,p=solve(fs,'source',S,weight,False,cap)
                    except (ValueError,AssertionError):r=dict(status='infeasible or numerical boundary')
                    else:r['status']='solved'
                    out.append(dict(fs=fs,S=S,cap=cap,name=lab,**r))
        for k in ('audio','source'):
            alpha=(20000 if k=='audio' else fs/32)/(fs/2)
            for S in TARGETS:
                p1=10**(-S/10);p2=p1**(-alpha/(1-alpha));r,_,_=solve(fs,k,S,[1,0,0])
                exact=alpha*p1+(1-alpha)*p2
                compare.append(dict(fs=fs,policy=k,S=S,J0_closed=exact,J0_quadrature=r['J0'],difference=r['J0']-exact,upper_plateau_db=db(p2)))
    write('peak-bounds.csv',out);write('analytic-check.csv',compare)
if __name__=='__main__':main()
