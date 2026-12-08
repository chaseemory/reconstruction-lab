"""Compare complete native floating output with the unrounded effective dot."""
from experiments import *
def main():
    rows=[]
    for sh,bw in [*OLD,('exact-edge',0)]:
        s=sig(sh,bw)
        for off in ([0,7,16,44,64,128,191,255] if sh=='exact-edge' else OFF):
            h=grid(s,off,16)
            for name in ('ddv','double-double'):
                _,parts=result(h,1236,36.90625,16,name)
                delta=parts['arith_vs_rn_dot']+parts['round_exact_dot']
                e=np.ldexp(np.asarray(delta,float),-2*S)
                rows.append(dict(method=name,shape=sh,hz=s.band,off=off,rms=float(np.sqrt(np.mean(e*e))),peak=float(np.max(abs(e)))))
    assert len(rows)==282
    save('floating-runtime.csv',rows)
if __name__=='__main__':main()
