from native7 import *
import hashlib
def main():
    subprocess.run(['clang++','-O3','-ffp-contract=off','-std=c++17','-mcpu=cortex-a72','-dynamiclib',D/'native.cpp','-framework','Accelerate','-I/opt/homebrew/include','-o',T/'a72.so'],check=True)
    other=ct.CDLL(str(T/'a72.so'));other.intphase.argtypes=lib().intphase.argtypes;other.ddvector.argtypes=lib().ddvector.argtypes
    rows=[]
    for profile,(k,b,_) in vi.PROFILES.items():
        for f in (2,4,8,16):
            s=sig('asymmetric',20000);h=grid(s,44,f);n=s.L
            for m,ib,cb in [('intphase',66,88),('intphase',80,80),('ddv',53,53)]:
                x=rounded(h[::f],'dd' if m=='ddv' else 'fixed',ib);hist=x[(np.arange(k+n)-k//2)%n]
                app=Native(k,b,f,m,ib,cb,cb,hist);y=app.run(n);z=np.empty_like(y)
                if m=='ddv':other.ddvector(k,f,n,ptr(app.x),ptr(app.c),ptr(z))
                else:other.intphase(k,f,n,app.x.shape[-1],app.c.shape[0],ib,cb,cb,ptr(app.x),ptr(app.c),ptr(z))
                assert y.tobytes()==z.tobytes()
                rows.append(dict(profile=profile,f=f,mode=m,xb=ib,cb=cb,stereo_words=y.size,digest=hashlib.sha256(y.tobytes()).hexdigest()))
    save('scheduling-builds.csv',rows)
if __name__=='__main__':main()
