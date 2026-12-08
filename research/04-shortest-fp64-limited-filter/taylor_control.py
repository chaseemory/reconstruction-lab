"""Independent 80-decimal Taylor window control, initialized using the prior sweep."""
from reference import *
from scipy import signal
import math
def taylor(k,nbar,sll):
    n=16*k+1; m=n//2
    aa=mp.acosh(mp.power(10,mp.mpf(sll)/20))/mp.pi
    s2=nbar**2/(aa**2+(mp.mpf(nbar)-mp.mpf('.5'))**2)
    weights=[]
    for j in range(1,nbar):
        top=(-1)**(j+1)*mp.fprod(1-j*j/(s2*(aa*aa+(i-mp.mpf('.5'))**2)) for i in range(1,nbar))
        den=2*mp.fprod(1-mp.mpf(j*j)/(i*i) for i in range(1,nbar) if i!=j)
        weights.append(top/den)
    phase=[mp.mpf(1)]*(nbar-1);steps=[mp.expj(2*mp.pi*j/n) for j in range(1,nbar)]
    center=1+2*sum(weights);vals=[mp.mpf(0)]*n
    for j in range(m+1):
        if j==0:vals[m]=mp.mpf(1)
        elif j%16:
            w=(1+2*sum(v*mp.re(z) for v,z in zip(weights,phase)))/center
            vals[m+j]=vals[m-j]=mp.sincpi(mp.mpf(j)/16)*w
        phase=[a*b for a,b in zip(phase,steps)]
    h=np.array([float(z) for z in vals]);tail=np.array([float(z-float(z)) for z in vals])
    panel=np.zeros((k//2,16))
    for j in range(k//2):
        for p in range(1,8):
            a,b=vals[j*16+16-p],vals[j*16+p]
            panel[j,p-1]=float((a+b)/2);panel[j,p+7]=float((a-b)/2)
        panel[j,7]=float(vals[j*16+8])
    return h,panel.ravel(),tail
def run():
    rows=[]
    for nb in (16,32,48):
        for level in (320,340,360):
            k=240;d=taylor(k,nb,level)
            for f in FACTORS:
                h,q,hi,lo,c=subsets(d,f);m=1<<(32*f*k-1).bit_length()
                e=response(hi,lo,f,m);ny=m/(2*f);band=BANDS[0]
                rows.append(dict(k=k,nbar=nb,sidelobe=level,factor=f,pass_grid_db=db(max(abs(e[:math.floor(ny*band)+1]))),stop_grid_db=db(max(abs(e[math.ceil(ny*(2-band)):])))))
            table('taylor',rows)
if __name__=='__main__':run()
