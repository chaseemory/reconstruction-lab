"""Refine fixed-budget endpoints on dense stored-bank responses and verify dominance witnesses."""
from base import *
from frontier_xi import data
from shelf_search import sections,envelope
from elliptic_xi import ellipticbank
from verify_xi import imported
from functools import lru_cache
from scipy import signal,stats
@lru_cache(6)
def shard(name):
    with np.load(D/name) as z:return {k:z[k] for k in z.files}
@lru_cache(4)
def elliptics():return rows('elliptic-grid.csv')
def reconstruct(fs,label,index):
    if label.startswith('bank:'):return next(s for n,s,*_ in imported(fs,32) if n==label[5:])
    if label.startswith('elliptic:'):
        r=elliptics()[int(label.split(':')[1])]
        return ellipticbank(fs,int(r['n']),float(r['fc']),float(r['k']),float(r['depth']),float(r['mod']))
    if label.startswith('pole-'):
        name,j=label.split(':');return np.array(json.loads((D/'checkpoints'/name).read_text())[int(j)]['sos'])
    d=shard(label);v=d['values'][index];n=int(v[0])
    if '/grid-' in label:return sections(fs,n,v[1],v[2],v[3],int(v[4]))
    p=v[1];c=d['coefficients'][index];num=np.polynomial.polynomial.polymul([p,1],c/np.sqrt(1-p*p));num[0]+=1
    u=np.roots(num[::-1]);z=(1+p*u)/(p+u);s=signal.zpk2sos(z,np.full(n,p),1.)
    return s[:,[1,2,4,5]]
@lru_cache(12000)
def assessed(fs,label,index):
    s=reconstruct(fs,label,index);f,m=grid(fs,144);fq=np.linspace(0,fs/2,8193);P=abs(response(s,f,fs))**2;u=abs(response(s,fq,fs))**2
    r=rawstats(P,m,objective(f,fs),masks(f,fs));r['draw5']=float(envelope(u[None,:],fq,fs,5000)[0]);r['peak']=db(max(u));r['sha256']=checksum(s);return r
def target(r,pol):return min(r['audio'],r['source']+3) if pol=='joint' else r[pol]
def main():
    answers=[];corr=[];dominance=[]
    for fs in RATES:
        v,n,files,ids=data(fs);worst=db(v[:,:3].max(1));dg=v[:,11]
        for pol in POLICIES:
            sup={'audio':v[:,3],'source':v[:,4],'joint':np.minimum(v[:,3],v[:,4]+3),'smooth':v[:,6]}[pol]
            for env in ('free','strict','relaxed','soft'):
                drawlim={'free':1e6,'soft':1e6,'strict':.001,'relaxed':1.}[env]
                score=sup-(.5*dg if env=='soft' else 0)
                for cap in (.25,.5,1.,2.,3.,6.,10.):
                    chosen=set()
                    for slack in (-.02,0,.01):
                        eligible=np.flatnonzero((worst<=cap+slack+1e-7)&(dg<=drawlim+.002))
                        if not len(eligible):continue
                        ns=min(12,len(eligible));top=eligible[np.argpartition(-score[eligible],ns-1)[:ns]];chosen.update(top)
                    best=None
                    for i in sorted(chosen):
                        r=assessed(fs,files[i],int(ids[i]));J=db(max(r[k] for k in ('J0','J2','J4')))
                        if J>cap+2e-6 or r['draw5']>drawlim+.000001:continue
                        S=target(r,pol);merit=S-(.5*r['draw5'] if env=='soft' else 0)
                        if best is None or merit>best[0]:
                            best=merit,dict(fs=fs,policy=pol,envelope=env,budget_db=cap,achieved=S,worst_db=J,order=int(n[i]),file=files[i],index=int(ids[i]),**r)
                    if best:answers.append(best[1])
            for S in (6,15,30,60,100):
                for shape,dmax in [('strict',.001),('relaxed',1.),('free',np.inf)]:
                    sel=(abs(sup-S)<=.25)&(dg<=dmax);a=db(v[sel,:3])
                    if len(a)>2:corr.append(dict(fs=fs,policy=pol,target=S,tolerance=.25,envelope=shape,records=len(a),spearman_J2_J4=stats.spearmanr(a[:,1],a[:,2]).statistic,
                        max_worst_minus_J4_db=max(a.max(1)-a[:,2]),median_worst_minus_J4_db=np.median(a.max(1)-a[:,2])))
        for r in rows('dominance.csv'):
            if int(r['fs'])!=fs or not r['file']:continue
            z=assessed(fs,r['file'],int(r['index']))
            ref=next(x for x in rows('measured-response.csv') if x['fs']==str(fs) and x['name']==r['name'] and x['bits']==r['bits'])
            ok=all(z[k]+.0001>=float(ref[k]) for k in ('audio','source')) and all(db(z[k])<=float(ref[k+'_db'])+.0001 for k in ('J0','J2','J4'))
            dominance.append(dict(fs=fs,bits=r['bits'],name=r['name'],engineering=r['engineering'],file=r['file'],index=r['index'],spectral_dominance=ok,**z))
    write('verified-budgets.csv',answers);write('moment-coupling.csv',corr);write('dominance-check.csv',dominance)
if __name__=='__main__':main()
