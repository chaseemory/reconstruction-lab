"""Independent continuous quadrature, plateau asymptotes, curvature and hump diagnostics."""
from base import *
from ideal import solve
from scipy import integrate,optimize
def independent(alpha,S,power,strict):
    q=10**(-S/10);m=power
    outer_mean=(1-alpha**(m+1))/(1-alpha)
    def parts(t):
        lam=np.exp(t)
        # log normalizer integrated over two disjoint intervals, avoiding endpoint singularities
        logi=integrate.quad(lambda u:np.log((m+1)*u**m+lam),0,alpha,epsabs=1e-14)[0]
        logo=(1-alpha)*np.log(outer_mean) if strict else (1-alpha)*np.log(m+1)+m*(-1-alpha*np.log(alpha)+alpha)
        C=np.exp(logi+logo)
        avg=C*integrate.quad(lambda u:1/((m+1)*u**m+lam),0,alpha)[0]/alpha
        return C,avg,lam
    if not m and S==0:return 1.
    t=optimize.brentq(lambda t:np.log(parts(t)[1]/q),-18,75)
    c,avg,lam=parts(t)
    return c*(1-alpha)+c*integrate.quad(lambda u:(m+1)*u**m/((m+1)*u**m+lam),0,alpha)[0]
def main():
    check=[];humps=[];knees=[];ref=rows('ideal.csv')
    for fs in RATES:
        for S in (0,6,20,60,120):
            for m in (0,2,4):
                for shape in ('strict','free'):
                    w=np.eye(3)[m//2];r,f,p=solve(fs,'source',S,w,shape=='strict',n=128)
                    value=independent(1/16,S,m,shape=='strict');check.append(dict(fs=fs,S=S,objective=m,shape=shape,continuous=value,discrete=r['objective'],error_db=db(r['objective']/value)))
                    if m and shape=='free':
                        f,mass=grid(fs,128);mask=f>=fs/32;u=f[mask];z=p[mask];j=np.argmax(z);use=z>=max(z)/2
                        humps.append(dict(fs=fs,S=S,objective=m,peak_db=db(max(z)),peak_hz=u[j],half_power_start=u[use][0],half_power_end=u[use][-1],
                            power_20_40=db(np.sum((mass*p)[(f>=20000)&(f<40000)])),power_40_80=db(np.sum((mass*p)[(f>=40000)&(f<80000)])),
                            source_suppression=r['source'],J0_db=db(r['J0']),J2_db=db(r['J2']),J4_db=db(r['J4'])))
        for pol in POLICIES:
            for shape in ('free','strict'):
                for obj in ('M0','M2','M4','mean','minimax'):
                    a=sorted([r for r in ref if r['fs']==str(fs) and r['policy']==pol and r['envelope']==shape and r['objective_name']==obj],key=lambda r:float(r['S']))
                    x=np.array([float(r['S']) for r in a]);y=np.array([float(db(float(r['objective']))) for r in a])
                    for axis,z in [('dB',y),('power-ratio',10**(y/10))]:
                        scale=(z-z.min())/(max(z)-min(z));xx=x/max(x)
                        d=np.gradient(scale,xx);curv=abs(np.gradient(d,xx))/(1+d**2)**1.5
                        for i in range(len(x)):
                            knees.append(dict(fs=fs,policy=pol,shape=shape,objective=obj,axis=axis,target=x[i],value=z[i],slope=np.gradient(z,x)[i],curvature=curv[i],interior_max=bool(0<i<len(x)-1 and i==np.argmax(curv[1:-1])+1)))
    write('independent-limits.csv',check);write('ideal-humps.csv',humps);write('knee-sensitivity.csv',knees)
if __name__=='__main__':main()
