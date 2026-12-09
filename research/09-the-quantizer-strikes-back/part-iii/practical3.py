"""Bound order and pole radius before selection; independently refine both physical edges."""
from shelves import *
def main():
    data=[];best=[]
    for fs in RATES:
        rows=[]
        for n in [8,12,16,20,24,28,32,40]:
            for m in [3,5,8,12,16,24]:
                if n+m>48:continue
                for rs in range(60,481,20):
                    for gs in [12,18,24,30,36,48]:
                        resp=screen(fs,n,rs,20000)+screen(fs,m,gs,40000)
                        rows.append(dict(n=n,m=m,rs=rs,gs=gs,peak=max(resp),guard=max(resp[:289]),
                                         audio_gain=db(np.trapezoid(10**(resp[:97]/10),dx=1/96))))
        for cap,limit in [(12,32),(18,32),(18,48),(24,48),(30,48),(36,48)]:
            pool=[r for r in rows if r['peak']<=cap and r['guard']<=0 and r['n']+r['m']<=limit]
            if not pool:continue
            for r in sorted(pool,key=lambda z:z['audio_gain'])[:4]:
                n,m=int(r['n']),int(r['m']);x0=[r['rs'],r['gs'],20,40]
                def s(t):return pair(fs,n,m,[t[0],t[1],1000*t[2],1000*t[3]])
                def measure(t):return metrics(s(t),fs,256)
                def check(t):
                    u=measure(t);return [cap-.03-u['peak'],-.03-u['g40000'],.998-radius(s(t))]
                opt=minimize(lambda t:measure(t)['audio_gain'],x0,method='SLSQP',bounds=[(30,590),(5,100),(18.5,21.5),(38,43)],
                        constraints=[dict(type='ineq',fun=check)],options=dict(maxiter=30,ftol=1e-4))
                for x in [x0,opt.x]:
                    h=s(x);v=metrics(h,fs,4096);rad=radius(h)
                    if v['peak']>cap or v['g40000']>0 or rad>.998:continue
                    data.append(dict(fs=fs,n=n,m=m,cap=cap,limit=limit,rs=x[0],gs=x[1],edge1=x[2]*1000,edge2=x[3]*1000,radius=rad,**v))
            valid=[r for r in data if r['fs']==fs and r['cap']==cap and r['limit']==limit]
            if valid:
                r=min(valid,key=lambda r:r['audio_gain'])
                best.append(dict(**r,policy=f"bounded{cap}n{limit}",sos=pair(fs,r['n'],r['m'],[r['rs'],r['gs'],r['edge1'],r['edge2']]).tolist()))
        save('bounded-search.csv',data);(P/'bounded.json').write_text(json.dumps(best,indent=2)+'\n')
        print(fs,[(r['policy'],round(r['audio_gain'],2)) for r in best if r['fs']==fs],flush=True)
if __name__=='__main__':main()
