from experiments import *
from scipy.stats import chi2
def lattice(vals):
    return np.array([rn(n,d.bit_length()-1-S) for n,d in (float(v).as_integer_ratio() for v in vals)],object)
def outside(x,k,mode):
    y=vi.render(np.ldexp(np.asarray(x,float),-S),'Standard',16,mode)
    return lattice(y)
def thresholds(y,scale,bits):
    den=1<<(scale-bits+1);a=(y+den//2)//den
    if max(abs(a))>=(1<<(bits-1))-1:raise OverflowError()
    # For an integer draw d, d>=ceil(t) is exactly equivalent to d>=t.
    def ceil(t):return -((-t)//den)
    low=ceil(((a*den-den//2-y)<<52));hi=ceil(((a*den+den//2-y)<<52))
    return np.asarray(np.stack([a,low,hi],axis=-1),'i8')
def cdf(t):
    # P(U-V<t) for U,V uniform on the integers [0,M).
    M=1<<52;t=max(-M,min(M,int(t)))
    return ((M+t)*(M+t-1)//2 if t<=0 else M*M-(M-t)*(M-t+1)//2)
def main():
    subprocess.run(['clang++','-O3','-dynamiclib',D/'dither.cpp','-o',T/'dither.so'],check=True)
    fn=ct.CDLL(str(T/'dither.so')).compare;fn.argtypes=[I,I,I,ct.c_uint64,P,P,ct.c_char_p,I,I]
    loc=D/'dither-locations.csv';loc.write_text('cohort_id,seed,bits,method_index,rep,output_index,dither,baseline,candidate\n')
    rows=[];k=1236;b=36.90625
    for cohort in (0,1):
        seed=786123
        for sh,bw in OLD:
            s=sig(sh,bw)
            for off in OFF:
                h=grid(s,off);src=rounded(h[::16],'fixed',24) if cohort else rounded(h[::16],'float',53)
                seq=[('outside',outside(src,k,'outside'),S),('tail4',outside(src,k,'tail4'),S)]
                if cohort:
                    ideal=ideal_source(src,16)
                    for cb in (64,80,96):
                        p=conv(src,k,b,16,'fixed',cb)
                        seq.append((f'pcm24-exact-c{cb}',p,2*S))
                    seq.append(('ideal-source',ideal,2*S))
                else:
                    for name,kk,bb in [('q66x76',1336,39.9375),('q66x88',1490,44.5625),('q64x88',1490,44.5625),('q64',k,b),('q72',k,b),('q80',k,b),('double-double',k,b),('ddv',k,b),('q72-400',1490,44.5625),('q80-450',1682,50.3125),('q96-600',2256,67.5625)]:
                        seq.append((name,result(h,kk,bb,16,name.split('-450')[0].split('-600')[0].split('-400')[0])[0],S))
                    from exact_vi import evaluate
                    src64=np.ldexp(np.asarray(src,float),-S)
                    seq.extend([('full',outside(src,k,'full'),S),('rn-f64-dot',lattice(evaluate('Standard',16,src64,None,'packed')[0]),S),('rn-f64-signal',rounded(h,'float',53),S)])
                    seq.append(('exact-q80',conv(rounded(h[::16],'fixed',80),k,b,16,'fixed',80),2*S));seq.append(('analytical',h,S))
                n=len(h);m=len(seq);reps=1024
                for bits in (24,32):
                    ts=np.stack([thresholds(y,sc,bits) for _,y,sc in seq],axis=1)
                    counts=np.zeros((m,2),'u8');fn(n,m,reps,seed,ptr(ts),ptr(counts),str(loc).encode(),bits,cohort)
                    for j,(name,_,_) in enumerate(seq[1:],1):
                        # For each sample both quantizers are monotone in d. Small differences
                        # imply that absolute expected code difference equals probability of a change.
                        delta=[]
                        for a,t in zip(ts[:,0,:],ts[:,j,:]):
                            mean=(int(t[0])-int(a[0]))*2**104+cdf(a[1])+cdf(a[2])-cdf(t[1])-cdf(t[2])
                            delta.append(abs(mean))
                        rows.append(dict(cohort=cohort,seed=seed,shape=sh,bw=bw,off=off,method=name,index=j,bits=bits,N=n*reps,minus=int(counts[j,0]),plus=int(counts[j,1]),expected=sum(delta)*reps/2**104))
                seed+=1
            save('dither-cases.csv',rows)
    report=[]
    for cohort,bits,name in sorted({(r['cohort'],r['bits'],r['method']) for r in rows}):
        g=[r for r in rows if (r['cohort'],r['bits'],r['method'])==(cohort,bits,name)]
        n=sum(r['N'] for r in g);a=sum(r['minus'] for r in g);b=sum(r['plus'] for r in g);d=a+b
        report.append(dict(cohort=cohort,bits=bits,method=name,N=n,negative=a,positive=b,zero=n-d,different=d,expected=sum(r['expected'] for r in g),fraction=d/n,poisson95_lo=chi2.ppf(.025,2*d)/2/n if d else 0,poisson95_hi=chi2.ppf(.975,2*d+2)/2/n,rms_FS=np.sqrt(d/n)*2**(1-bits),peak_FS=int(d>0)*2**(1-bits)))
    save('dither-summary.csv',report)
if __name__=='__main__':main()
