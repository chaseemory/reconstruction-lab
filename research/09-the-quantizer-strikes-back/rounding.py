"""Signed linear replay of the actual SOP/FMA roundoffs, including the merge and forward sums."""
from diagnostics import *
import math

def replay(p):
    mp.mp.dps=85
    def m(x):return mp.mpf(float(x))
    fs,b=p['fs'],p['bits'];s=p['sos'];n=4096;scale=2**(b-1)
    x=stimulus('multitone',n,fs,b);rows=[]
    for mode in (0,1):
        y,tr=Quant(s,b,mode,seed=43).process(x,True)
        names=['ideal_NTF_innovation','packed_coeff','multiply','inner_fma','outer_fma','section_sum','feedback_sum','input_merge']
        def empty():return [[mp.mpf(0),mp.mpf(0)] for _ in s]
        histories={name:empty() for name in names[:6]}
        z=np.zeros((len(s),2));measured=[]
        for i in range(n):
            e,feedback,d=tr[i,0];assert feedback==sum(z[:,0],start=np.float64(0.))
            # Python built-in sum on floats can compensate; match serial C addition explicitly.
            contributions=[sum(z0 for z0,_ in histories[k]) for k in names[:6]]
            contributions.extend([m(feedback)-sum(m(a) for a in z[:,0]),m(y[i,0])-m(x[i,0])*scale-m(feedback)-m(e)])
            contributions[0]+=m(e)
            delivered=m(y[i,0])-m(x[i,0])*scale
            assert abs(delivered-sum(contributions))<mp.mpf('1e-65')
            measured.append([float(k/scale) for k in contributions])
            w=e;inputs={k:m(e) if j==0 else mp.mpf(0) for j,k in enumerate(names[:6])}
            for j,(B,C,A,D0) in enumerate(s):
                u,v=B-A,C-D0;z0,z1=z[j];inner=math.fma(-A,z0,z1);mul=-D0*z0
                y0=math.fma(u,w,inner);y1=math.fma(v,w,mul);nextw=w+z0
                errors={
                    'packed_coeff':[(m(u)-m(B)+m(A))*m(w),(m(v)-m(C)+m(D0))*m(w)],
                    'multiply':[0,m(mul)+m(D0)*m(z0)],
                    'inner_fma':[m(inner)+m(A)*m(z0)-m(z1),0],
                    'outer_fma':[m(y0)-m(u)*m(w)-m(inner),m(y1)-m(v)*m(w)-m(mul)]}
                for k in names[:6]:
                    wj=inputs[k];zj,tj=histories[k][j];eps=errors.get(k,(0,0))
                    histories[k][j]=[(m(B)-m(A))*wj-m(A)*zj+tj+eps[0],(m(C)-m(D0))*wj-m(D0)*zj+eps[1]]
                    inputs[k]=wj+zj+(m(nextw)-m(w)-m(z0) if k=='section_sum' else 0)
                z[j]=y0,y1;w=nextw
        arr=np.array(measured)
        for j,k in enumerate(names):
            a=arr[:,j];rows.append(dict(fs=fs,bits=b,mode=mode,term=k,frames=n,mean=a.mean(),rms_dbfs=db(np.mean(a*a)),peak_dbfs=db(max(abs(a))**2)))
    return rows
if __name__=='__main__':
    import itertools
    save('operation-errors.csv',itertools.chain.from_iterable(replay(p) for p in getchoices() if p['fs']==768000))
