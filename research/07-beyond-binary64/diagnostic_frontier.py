"""Compare wide and practical kernels on identical 14 ordinary historical cases."""
from tables import FIELDS, read, stats, groups
from soft import *
from dither import outside, lattice
from exact_vi import evaluate
def main():
    k,b=1236,36.90625
    lib113=ct.CDLL(str(T/'soft-fast.so'))
    lib113.prepare113.argtypes=[I,I,I,P,P];lib113.prepare113.restype=P
    lib113.run113.argtypes=[P,I,I,I,P];lib113.free113.argtypes=[P]
    panel=triple(panels(k,b,16,'float',113)[1])
    rows=[]
    def record(method,k,error):
        row=measure(s,features(sh,bw),off,error)
        rows.append(dict(method=method,k=str(k),shape=sh,hz=bw,off=off,**row))
    for sh,bw in OLD:
        s=sig(sh,bw)
        for off in (44,160):
            h=grid(s,off);x=rounded(h[::16],'float',53)
            for mode in ('outside','tail4','full'):
                record(mode,k,residual(outside(x,k,mode),S,h))
            dot=evaluate('Standard',16,np.ldexp(np.asarray(x,float),-S),None,'packed')[0]
            record('rn-f64-dot',k,residual(lattice(dot),S,h))
            record('rn-f64-signal',0,residual(rounded(h,'float',53),S,h))
            record('mathematical-finite',k,residual(conv(h[::16],k,b,16,'ideal',0),2*S,h))
            xx=rounded(h[::16],'float',113)
            history=triple(xx[(np.arange(k+s.L)-k//2)%s.L]);out=np.zeros((s.L*16,3))
            context=lib113.prepare113(k,16,s.L,ptr(history),ptr(panel))
            lib113.run113(context,k,16,s.L,ptr(out));lib113.free113(context)
            record('binary128-mpfr',k,residual(join3(out),S,h))
            for method,kk,bb in [('q64',k,b),('q80',k,b),('double-double',k,b),('ddv',k,b),('q66x88',1490,44.5625),('q80',1682,50.3125),('q96',2256,67.5625),('q128',3026,90.625),('binary128-rn-dot',k,b)]:
                y,_=result(h,kk,bb,16,method)
                record(method,kk,residual(y,S,h))
    save('diagnostic-matched.csv',rows)
    cpu={(r['method'],r['k']):float(r['warm_occupancy']) for r in read(D/'architecture-comparison.csv') if r['warm_occupancy']}
    last=read(D/'final-cost.csv')
    cpu['q128','3026']=np.median([float(r['occupancy']) for r in last if r['k']=='3026' and r['method']=='fastB128'])
    cpu['binary128-mpfr',str(k)]=np.median([float(r['occupancy']) for r in read(D/'binary128-native.csv')])
    summary=[]
    for (method,kk),rs in groups(rows,['method','k']).items():
        assert len(rs)==14
        for metric in FIELDS:
            summary.append(dict(method=method,k=kk,metric=metric,m1_cpu_per_audio=cpu.get((method,kk),''),cohort=14,**stats(rs,metric)))
    save('diagnostic-comparison.csv',summary)
if __name__=='__main__':main()
