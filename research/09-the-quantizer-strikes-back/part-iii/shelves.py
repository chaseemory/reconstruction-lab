"""Optimize a cascade of two monic SOS banks in one NTF, placing a second stop shelf at the guard edge."""
from study import *
from scipy.signal import cheby2,zpk2sos
from scipy.optimize import minimize
import gzip
def sos(fs,n,rs,edge):
    z,p,_=cheby2(n,rs,edge,btype='highpass',fs=fs,output='zpk')
    return zpk2sos(z,p,1)[:,[1,2,4,5]]
def pair(fs,n,m,x):
    r1,r2,e1,e2=x
    return np.vstack([sos(fs,n,r1,e1),sos(fs,m,r2,e2)])
def main():
    allrows=[]; runs=[]; shortlist=[]
    for fs in RATES:
        pool=[]
        for n in [8,12,16,20,24,28,32,40,48,64,80]:
            for m in [3,5,8,12,16,24]:
                for rs in range(60,481,20):
                    for gs in [12,18,24,30,36,48]:
                        # Cheap sum of cached section log responses on the screening mesh.
                        x=(rs,gs,20000,40000)
                        _,f,_=mesh(fs,96)
                        dbH=screen(fs,n,rs,20000)+screen(fs,m,gs,40000)
                        p=10**(dbH/10)
                        aud=db(np.trapezoid(p[:97],dx=1/96))
                        g=max(dbH[:289]); pk=max(dbH)
                        if pk<=40:pool.append(dict(fs=fs,n=n,m=m,rs=rs,gs=gs,edge1=20000,edge2=40000,peak=pk,guard=g,audio_gain=aud))
        # Refine independent roots through both section stop attenuations and edge frequencies.
        for cap in [9,12,15,18,21,24,30,36]:
            for guard in [0,-3,-6,-12,-20]:
                options=[r for r in pool if r['peak']<=cap and r['guard']<=guard]
                if not options:continue
                r=min(options,key=lambda r:r['audio_gain']);n,m=r['n'],r['m']
                def evaluate(x):return metrics(pair(fs,n,m,x),fs,192)
                def constraints(x):
                    u=evaluate(x);return [cap-.02-u['peak'],guard-.02-u['g40000']]
                x0=[r['rs'],r['gs'],r['edge1']/1000,r['edge2']/1000]
                expand=lambda t:[t[0],t[1],t[2]*1000,t[3]*1000]
                opt=minimize(lambda t:evaluate(expand(t))['audio_gain'],x0,method='SLSQP',
                    bounds=[(25,700),(3,100),(18,21),(38,43)],constraints=[dict(type='ineq',fun=lambda t:constraints(expand(t)))],
                    options={'maxiter':45,'ftol':1e-5})
                x=expand(opt.x)
                s=pair(fs,n,m,x);meas=metrics(s,fs,8192)
                initial=metrics(pair(fs,n,m,expand(x0)),fs,8192)
                if (meas['peak']>cap or meas['g40000']>guard or
                    (initial['peak']<=cap and initial['g40000']<=guard and initial['audio_gain']<meas['audio_gain'])):
                    x=expand(x0);s=pair(fs,n,m,x);meas=initial
                if meas['peak']>cap or meas['g40000']>guard:continue
                a,b,c,d=x;row=dict(fs=fs,n=n,m=m,rs=a,gs=b,edge1=c,edge2=d,cap=cap,ceiling=guard,**meas)
                runs.append(row)
                if (cap,guard) in [(12,0),(18,0),(24,-6),(36,0)]:
                    shortlist.append(dict(**row,policy=f'shelf{cap}',sos=s.tolist(),radius=radius(s)))
        print(fs,[(r['policy'],r['n']+r['m'],round(r['audio_gain'],1)) for r in shortlist if r['fs']==fs],flush=True)
        allrows+=pool
        save('shelves.csv',runs)
        (P/'shelves.json').write_text(json.dumps(shortlist,indent=2)+'\n')
        with gzip.open(P/'shelf-screen.csv.gz','wt') as f:
            w=csv.DictWriter(f,list(allrows[0]));w.writeheader();w.writerows(allrows)
@lru_cache(maxsize=4096)
def screen(fs,n,rs,edge):
    _,f,_=mesh(fs,96)
    with np.errstate(divide='ignore'):
        return 20*np.log10(abs(transfer(sos(fs,n,rs,edge),f,fs)))
if __name__=='__main__':main()
