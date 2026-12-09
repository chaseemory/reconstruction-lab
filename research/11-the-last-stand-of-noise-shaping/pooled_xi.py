"""Transfer dense-budget winners across normalized sample-rate families and re-evaluate physical masks."""
from recheck_xi import *
def main():
    initial=rows('verified-budgets.csv');out=[]
    for fs in RATES:
        f,m=grid(fs,144);A=masks(f,fs);W=objective(f,fs);fq=np.linspace(0,fs/2,8193);cache={}
        for pol in POLICIES:
            for env in ('free','strict','relaxed','soft'):
                for cap in (.25,.5,1,2,3,6,10):
                    best=None
                    for r in initial:
                        if float(r['budget_db'])>cap:continue
                        origin=int(r['fs']);key=(origin,r['file'],int(r['index']))
                        if key not in cache:
                            s=reconstruct(*key);p=abs(response(s,f,fs))**2;u=abs(response(s,fq,fs))**2
                            sr=rawstats(p,m,W,A);sr['peak']=float(db(max(u)));sr['draw5']=float(envelope(u[None,:],fq,fs,5000)[0])
                            sr['sos_sha256']=checksum(s);cache[key]=sr
                        z=cache[key];worst=db(max(z[k] for k in ('J0','J2','J4')))
                        if worst>cap+.000002 or z['draw5']>{'free':np.inf,'soft':np.inf,'strict':.001001,'relaxed':1.000001}[env]:continue
                        S=target(z,pol);merit=S-(.5*z['draw5'] if env=='soft' else 0)
                        if best is None or merit>best[0]:
                            best=merit,dict(fs=fs,policy=pol,envelope=env,budget_db=cap,achieved=S,worst_db=worst,order=r['order'],bank_origin_fs=origin,file=r['file'],index=r['index'],**z)
                    if best:out.append(best[1])
    write('pooled-budgets.csv',out)
if __name__=='__main__':main()
