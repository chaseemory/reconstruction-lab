"""Qualify the directly optimized +18 dB profiles with the same M1 and Pi fixtures."""
from highmeter import *
from stability import certificate
from guard import certify
from pathlib import Path
import hashlib,math
def selected():
    for r in json.loads((P/'free-sos.json').read_text()):
        if r['ceiling']==0 and r['cap']==18:
            for b in (24,32):yield r['policy'],r['fs'],b,np.array(r['sos'])
def main():
    init_large();rows=[];bounds=[];cache={}
    for label,fs,b,s in selected():
        k=(fs,s.tobytes())
        if k not in cache:
            v=metrics(s,fs,16384)
            c,detail=certificate(s,early=True);g=certify(s,fs,40000,0);p=certify(s,fs,fs/2,18)
            cache[k]=dict(**c,guard_verified=g[0],guard_upper_db=g[1],peak_verified=p[0],peak_upper_db=p[1],**v)
        bounds.append(dict(policy=label,fs=fs,bits=b,**cache[k]));save('free-bounds.csv',bounds)
        for seed in (11,31,97):
            x=stimulus('multitone',262144+32768,fs,b)
            for order in ['original','reverse','balanced']:
                a=ordering(s,order,fs);q=Quant(a,b,4,seed=seed);y,_=q.process(x)
                h,l=residual(x[32768:],y[32768:],b);buf=np.column_stack([h[:,0],l[:,0]]).tobytes()
                value,dc,count=meter(131072,fs,0,buf)
                rows.append(dict(policy=label,fs=fs,bits=b,seed=seed,ordering=order,stationary_dbfs=value,frames=len(h),
                                record_mean=dc,total_dbfs=10*np.log10(np.mean(h*h)),clips=q.stats()[0],faults=q.stats()[1]))
            save('free-runtime.csv',rows)
def stage(out,inputs):
    from stage3 import main as stage_main
    import stage3
    original=stage3.candidates
    def both():yield from original();yield from selected()
    stage3.candidates=both
    stage_main(out,inputs)
def refine():
    rows=[]
    for name,fs,b,s in selected():
        if b==32:
            c,detail=certificate(s)
            rows.append(dict(policy=name,fs=fs,**c))
    save('refined-free-bounds.csv',rows)
if __name__=='__main__':
    if '--stage' in sys.argv:stage(Path(sys.argv[2]),Path(sys.argv[3]))
    else:main();refine()
