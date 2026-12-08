from experiments import *
from response import *
def main():
    # Include ordinary PCM and binary32 numerical regimes on the same fixed band.
    configs=[];low=[]
    for t in (140,160,200,240,280,300):
        cut=.9809;b=round(t/8.685889638*16)/16;k=2*math.ceil((b/np.pi)/(1-cut))+12
        rr=bands(k,b,cut,pad=32);bound=max(max(r['pass_bound'],r['stop_bound']) for r in rr)
        low.extend(dict(target=t,**r) for r in rr);configs.append((t,k,b,bound))
    save('lower-targets.csv',low)
    for fn in ('filter-frontier','extended-frontier'):
        for r in csv.DictReader((D/(fn+'.csv')).open()):
            if float(r['cut'])==.9809:configs.append((int(r['target']),int(r['k']),float(r['beta']),-int(r['target'])))
    rows=[]
    for target,k,b,bound in sorted(configs):
        for sh,bw,off in [('edge-rich',23500,44),('edge-rich',23500,160),('background',5000,44),('background',5000,160)]:
            s=sig(sh,bw);h=grid(s,off);ide=conv(h[::16],k,b,16,'ideal',0)
            finite=residual(ide,2*S,h)
            for name in ('pcm16','q24x64','q32x64','pcm-f32','f64-dd','q56x64','q64','q72','q80','q96','double-double','binary128-rn-dot','q128'):
                y,_=result(h,k,b,16,name);num=residual(y,S,ide,2*S)
                rows.append(dict(target=target,k=k,beta=b,method=name,shape=sh,hz=bw,off=off,finite_rms=np.sqrt(np.mean(finite**2)),numerical_rms=np.sqrt(np.mean(num**2)),ratio_db=db(np.linalg.norm(finite)/np.linalg.norm(num))))
        save('subordination.csv',rows)
if __name__=='__main__':main()
