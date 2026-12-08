from experiments import *
def fft(z):
    n=len(z)
    if n==1:return z
    radix=2 if n%2==0 else 3
    assert n%radix==0
    pieces=[fft(z[i::radix]) for i in range(radix)]
    w=mp.expj(-2*mp.pi/n);a=mp.mpc(1);out=[]
    for j in range(n):
        v=pieces[0][j%(n//radix)]+a*pieces[1][j%(n//radix)]
        if radix==3:v+=a*a*pieces[2][j%(n//radix)]
        out.append(v);a*=w
    return out
def rootcheck(s,off,feat,y,digits):
    with mp.workdps(digits):
        n=len(y);c=fft([mp.mpf(int(v))/2**S for v in y])[:n//2+1]
        c=[v*(1 if i in (0,n//2) else 2)/n for i,v in enumerate(c)]
        def val(t,m):
            w=2*mp.pi/s.L;z=mp.expj(w*t);v=mp.mpc(0)
            for i in reversed(range(len(c))):v=v*z+c[i]*(1j*w*i)**m
            return v.real
        out={}
        for key in ('peak','rise0','fall0','slope'):
            if key not in feat:continue
            anchor,m,_=feat[key]
            anchor=mp.findroot(lambda t:s.mval(t,m),anchor,df=lambda t:s.mval(t,m+1),solver='newton',tol=mp.mpf(10)**(-digits+10))
            t=anchor+mp.mpf(off)/256
            r=mp.findroot(lambda u:val(u,m),t,df=lambda u:val(u,m+1),solver='newton',tol=mp.mpf(10)**(-digits+10))
            out[key]=(r-t)/48000
        return out
def main():
    rows=[];sr=[]
    for sh,bw,off in [('background',5000,160),('asymmetric',20000,44),('hold3',1000,44)]:
        s=sig(sh,bw);feat=features(sh,bw);h=grid(s,off)
        with mp.workdps(115):
            for i in np.random.default_rng(713).choice(len(h),42,replace=False):
                z=s.mval(mp.mpf(int(i))/16-mp.mpf(off)/256);e=z-mp.mpf(int(h[i]))/2**S
                sr.append(dict(shape=sh,i=i,off=off,error=float(e)))
        for name,y in [('RN128',rounded(h,'float',113)),('Q128',rounded(h,'fixed',128)),('Q80',result(h,1682,50.3125,16,'q80')[0]),('Q128-800',result(h,3026,90.625,16,'q128')[0])]:
            numeric=measure(s,feat,off,residual(y,S,h));lo=rootcheck(s,off,feat,y,80);hi=rootcheck(s,off,feat,y,115)
            for key,v in hi.items():
                z=numeric[key+'_s'];rows.append(dict(shape=sh,bw=bw,off=off,mode=name,feature=key,measured=z,mp115_s=float(v),two_precision_difference_s=float(v-lo[key]),residual_estimator_error_s=float(z-v)))
        save('root-validation.csv',rows);save('synthesis-check.csv',sr)
if __name__=='__main__':main()
