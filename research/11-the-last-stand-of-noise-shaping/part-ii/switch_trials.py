"""Event-aligned noise, common-prefix splice and paired seed uncertainty for all switches."""
from lifecycle import *
def main():
    init_large();rows=[];bounds=[];rng=np.random.default_rng(553)
    for fs in RATES:
        for b in (24,32):
            N=65536;event=32768;window=512
            x=stimulus('multitone',N,fs,b);data=defaultdict(list)
            for seed in range(3001,3033):
                warm={};cold={}
                for name in PROFILES:
                    w=stream(name,fs,b,seed).process(x)[0];c=stream(name,fs,b,seed,event).process(x[event:])[0]
                    warm[name]=np.ldexp(w.astype(float),1-b)-x
                    cold[name]=np.ldexp(c.astype(float),1-b)-x[event:]
                for src,dest in permutations(PROFILES,2):
                    for policy,post in [('reset',cold[dest]),('prewarm',warm[dest][event:])]:
                        diff=np.vstack([warm[src][:event]-warm[dest][:event],post-warm[dest][event:]])
                        for view in ('full','protected-source','protected-audio'):
                            ref=warm[dest] if view=='full' else template(dest,view,warm,fs,seed,b)
                            difference=diff if view=='full' else proj(diff,fs,view)
                            times=np.arange(-4,41)*window+event
                            px=np.array([np.mean((ref[t:t+window]+difference[t:t+window])**2) for t in times])
                            py=np.array([np.mean(ref[t:t+window]**2) for t in times])
                            data[src,dest,policy,view].append((px,py))
            for (a,c,policy,view),pairs in data.items():
                power=np.asarray(pairs);ix=rng.integers(0,len(power),(512,len(power)))
                mean=power.mean(0);boot=power[ix].mean(1)
                z=db(mean[0]/mean[1]);lo,hi=np.quantile(db(boot[:,0]/boot[:,1]),[.025,.975],axis=0)
                windows=np.arange(-4,41);within=(lo>=-1)&(hi<=1)
                threshold=next((int(j) for j in range(41) if np.all(within[j+4:])),None)
                k=dict(fs=fs,bits=b,source=a,dest=c,policy=policy,view=view)
                bounds.append(dict(**k,first_sustained_window=threshold,last_tested_window=40,window_frames=window,duration_if_resolved_ms=threshold*window/fs*1000 if threshold is not None else None,max_initial_excess_db=max(z[4:8])))
                for j,w in enumerate(windows):rows.append(dict(**k,window=int(w),frames=window,seeds=32,actual_dbfs=db(mean[0,j]),continuous_dest_dbfs=db(mean[1,j]),ratio_db=z[j],lo95=lo[j],hi95=hi[j]))
    save('switch-windows.csv',rows);save('switch-recovery.csv',bounds)
_cache={}
def template(dest,view,warm,fs,seed,b):
    key=(fs,seed,b)
    if key!=getattr(template,'key',None):_cache.clear();template.key=key
    if (dest,view) not in _cache:_cache[dest,view]=proj(warm[dest],fs,view)
    return _cache[dest,view]
from collections import defaultdict
if __name__=='__main__':main()
