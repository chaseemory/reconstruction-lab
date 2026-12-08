from experiments import *
def triple(x):
    aa=dd(x);ab=undd(aa);return np.concatenate((aa,np.ldexp(np.array(x-ab,float),-S)[...,None]),axis=-1)
def join3(x):
    return undd(x[...,:2])+np.array([rn(n,d.bit_length()-1-S) for n,d in (float(a).as_integer_ratio() for a in x[...,2].flat)],object).reshape(x.shape[:-1])
def main():
    subprocess.run(['clang++','-O3','-ffp-contract=off','-dynamiclib','-I/opt/homebrew/include',D/'soft.cpp','-L/opt/homebrew/lib','-lmpfr','-o',T/'soft.so'],check=True)
    fn=ct.CDLL(str(T/'soft.so')).stagesoft;fn.argtypes=[I]*4+[P]*4
    rows=[]
    for k,b in [(1236,36.90625),(2256,67.5625)]:
        for sh,bw,off in [('background',5000,160),('asymmetric',20000,160),('hold3',1000,44)]:
            s=sig(sh,bw);h=grid(s,off);feat=features(sh,bw)
            for form,bits in [('float',113),('dd',53)]:
                x=rounded(h[::16],form,bits);st=triple(x[(np.arange(k+len(x))-k//2)%len(x)]);hh,p=panels(k,b,16,form,bits);cc=triple(p)
                y=np.zeros((len(h),3));errs=np.zeros((len(h),4))
                fn(106 if form=='dd' else 113,k,16,len(x),ptr(st),ptr(cc),ptr(y),ptr(errs))
                full=join3(y);raw=conv(x,k,b,16,form,bits)
                observed=residual(full,S,raw,2*S)
                assert max(abs(errs.sum(axis=1)-observed))<1e-56+max(abs(observed))*2e-14
                if form=='dd':assert np.array_equal(full,result(h,k,b,16,'double-double')[0])
                for key,e in [('total',residual(full,S,h)),('all_arithmetic',observed),*zip(['input_pair','multiply','accumulate','phase_merge'],errs.T)]:
                    rows.append(dict(k=k,beta=b,shape=sh,hz=bw,off=off,format=form,bits=bits,stage=key,**measure(s,feat,off,e)))
                save('floating-stages.csv',rows)
if __name__=='__main__':main()
