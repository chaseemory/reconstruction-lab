from native7 import *
def check():
    build_native();rng=np.random.default_rng(721)
    tests=[];ingress=[]
    enc=lib().encode;enc.argtypes=[I]*4+[P,P]
    for width in (24,32,56,64,66,80,88,96,128):
        for radix in (21,22):
            bound=1<<(width-1)
            values=np.array([-bound,-bound+1,-(1<<(radix-1)),0,(1<<(radix-1))-1,1<<(radix-1),bound-2,bound-1],object)
            ref=limbs(values,width,radix)
            words=32 if width<=32 else 64 if width<=64 else 128
            if words==128:
                raw=np.asarray([(v%(1<<64),(v>>64)%(1<<64)) for v in values],dtype='<u8')
            else:
                raw=np.asarray(values,dtype='i4' if words==32 else 'i8')
            dest=np.empty_like(ref);enc(words,len(values),ref.shape[-1],radix,ptr(raw),ptr(dest))
            assert np.array_equal(dest,ref)
            ingress.append(dict(width=width,radix=radix,exact=len(values)))
    save('ingress-check.csv',ingress)
    for prof,(k,b,cut) in vi.PROFILES.items():
        for f in (2,4,8,16):
            for m,xb,cb,ob in [('scalar',24,64,64),('scalar',56,64,80),('gemm',64,64,64),('gemm',80,80,80),('gemm',128,128,128),('neon',64,96,80),('intphase',24,64,64),('intphase',80,80,80),('fast',128,128,128),('fastB',66,88,88),('fastC',64,88,88)]:
                x=np.array([int.from_bytes(rng.bytes((xb+7)//8),'little')%2**xb-2**(xb-1) for _ in range(21)],object)
                x[:4]=[-2**(xb-1),2**(xb-1)-1,0,1]
                h=x<<(S-xb+1);history=h[(np.arange(k+len(h))-k//2)%len(h)]
                right=np.roll(h,1);st=np.stack([history,right[(np.arange(k+len(h))-k//2)%len(h)]],axis=1)
                a=Native(k,b,f,m,xb,cb,ob,st)
                full=np.empty((len(x)*f,2,5),'u8') if m not in ('scalar','intphase') else None
                out=integers(a.run(len(x),exact=full));y=out[:,0];p=conv(h,k,b,f,'fixed',cb)
                expected=np.array([max(-2**(ob-1),min(2**(ob-1)-1,rn(int(v),2*S-ob+1))) for v in p],object)
                assert np.array_equal(y,expected),(prof,f,m,next((i,y[i],expected[i]) for i in range(len(y)) if y[i]!=expected[i]))
                if full is not None:assert np.array_equal(integers(full)[:,0]<<(2*S-xb-cb+2),p)
                p2=conv(right,k,b,f,'fixed',cb);assert np.array_equal(out[:,1],np.array([max(-2**(ob-1),min(2**(ob-1)-1,rn(int(v),2*S-ob+1))) for v in p2],object))
                assert np.array_equal(y[::f],np.array([rn(int(v),xb-ob) for v in x],object))
                tests.append(dict(profile=prof,f=f,mode=m,xb=xb,cb=cb,ob=ob,checked=len(y),saturated=sum(abs(int(v))>=2**(2*S) for v in p)))
    save('native-verification.csv',tests)
if __name__=='__main__':check()
