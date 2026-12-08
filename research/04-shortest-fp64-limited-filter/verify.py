"""Certify pass/stop intervals of all four directly packed, effective FIRs."""
from reference import *
import math
from collections import defaultdict

def audit(k,b,a,band,threshold,pad=32):
    ds=design(k,b,a); rows=[]
    for f in FACTORS:
        h,q,hi,lo,c=subsets(ds,f)
        M=1<<(pad*f*k-1).bit_length();e=response(hi,lo,f,M)
        n=len(h);norm=(np.sum(abs(hi))+np.sum(abs(lo)))/f
        step=np.pi*(n-1)/M; allow=512*np.finfo(float).eps**2*(np.log2(M)+1)*norm+1e-32
        ix=math.ceil(band*M/(2*f));jx=math.floor((2-band)*M/(2*f))
        check=lambda x,t:oracle(hi,n,f,x,t)+oracle(lo,n,f,x,0)
        errs=[];bounds=[]
        for v,start,target in [(e[:ix+1],0,1),(e[jx:],jx,0)]:
            j=start+int(np.argmax(abs(v)))
            errs.append(abs(e[j]-check(j/M,target)))
            bounds.append(bound(v,norm,step,allow))
        assert max(errs)<allow
        measured=max(abs(e[:math.floor(band*M/(2*f))+1]).max(),abs(e[math.ceil((2-band)*M/(2*f)):]).max())
        rows.append(dict(grid_witness=measured,k=k,beta=b,shape=a,band=band,factor=f,M=M,target=threshold,
                         pass_bound=bounds[0],stop_bound=bounds[1],
                         pass_edge=check(band/(2*f),1),stop_edge=check((2-band)/(2*f),0),
                         mpfr_check=max(errs),pass_db=db(bounds[0]),stop_db=db(bounds[1])))
    return rows

def run():
    data=read('screen')
    agg=[];front=[];memo={}
    for band in BANDS:
        for t in TARGETS:
            # Include marginal screening misses since the coarse grid guard rounds outwards.
            candidates=[]
            for r in data:
                k=int(r['k']); b=float(r['beta']);a=float(r['shape'])
                if int(r['target'])==t and float(r['guard'])<=k*(1-band)/2+16*k/int(r['grid'])+.00001:
                    candidates.append((k,float(r['guard']),b,a))
            # Baseline direct design at its nominal bandwidth is included at every point.
            candidates.append((4096,11.5,36.,0.))
            found=None
            for k,g,b,a in sorted(set(candidates)):
                key=(k,b,a,band,t)
                if key not in memo:
                    v=audit(k,b,a,band,t)
                    for pad in (64,128):
                        if max(max(z['pass_bound'],z['stop_bound']) for z in v)<=10**(-t/20):break
                        if max(max(z['grid_witness'],abs(z['pass_edge']),abs(z['stop_edge'])) for z in v)>10**(-t/20):break
                        v=audit(k,b,a,band,t,pad)
                    memo[key]=v;agg.extend(v)
                v=memo[key];pb=max(r['pass_bound'] for r in v);sb=max(r['stop_bound'] for r in v)
                if max(pb,sb)<=10**(-t/20):
                    found=(k,b,a,pb,sb);break
            row=dict(band=band,target=t,verified=int(found is not None))
            if found:
                k,b,a,pb,sb=found
                row.update(k=k,beta=b,shape=a,N16=16*k+1,pass_db=db(pb),stop_db=db(sb))
            front.append(row);table('frontier',front);table('certifications',agg)
            print(row,flush=True)
if __name__=='__main__':run()
