from experiments import *
def trial(job):
    k,b=job;summary=[];rows=[]
    for sh,bw,off in [(s,w,o) for s,w in OLD for o in (0,44,160)]:
        sig0=sig(sh,bw);h=grid(sig0,off);feat=features(sh,bw)
        for xb in (44,56,60,64,66,72,80,88):
            x=rounded(h[::16],'fixed',xb)
            for cb in (64,66,76,80,88,110):
                dot=conv(x,k,b,16,'fixed',cb);ob=cb if cb>=xb else xb
                y=np.array([quant_exact(v,2*S,'fixed',ob) for v in dot],object)
                e=residual(y,S,h);r=lab.Residual(e,sig0.L);tt=lab.temporal(sig0,feat,off,r)
                rows.append(dict(k=k,beta=b,shape=sh,hz=bw,off=off,xb=xb,cb=cb,ob=ob,products=math.ceil(xb/22)*math.ceil(cb/22)*k,rms=np.sqrt(np.mean(e**2)),peak_s=tt['peak_s'],slope_s=tt['slope_s'],zero_s=np.fmax(abs(tt['rise0_s']),abs(tt['fall0_s']))))
    save(f'mixed-{k}.csv',rows)
if __name__=='__main__':
    configs=[(1236,36.90625)]+[(int(r['k']),float(r['beta'])) for r in csv.DictReader((D/'filter-frontier.csv').open()) if int(r['target']) in (360,400,450)]
    with ProcessPoolExecutor(max_workers=2) as pool:list(pool.map(trial,configs))
