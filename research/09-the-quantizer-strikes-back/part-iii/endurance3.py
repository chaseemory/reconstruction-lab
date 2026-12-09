"""Continuous M1 stereo state; mixed input, strided code hash, periodic metering."""
from runtime3 import init_large
from stability import *
from measure import Quant,stimulus,measure
import hashlib,math,time,os
def main():
    init_large();rows=[];samples=[]
    bounded='--bounded' in sys.argv
    free='--free' in sys.argv
    from free_qual import selected
    extended='--overnight' in sys.argv
    suffix=('-free' if free else '-bounded' if bounded else '') + ('-overnight' if extended else '')
    for name,fs,b,s in (selected() if free else policies(bounded)):
        if bounded:
            if name!='bounded18n32':continue
        elif not free and (fs<700000 or name not in ('deep','lowgain')):continue
        if extended and (fs<700000 or name not in ('deep','free18n48')):continue
        q=Quant(s,b,4,seed=1000003 if extended else 104729);N=32768
        shapes=['quiet','edge','noise','fade','dc','multitone','silence','threshold','sparse']
        signals=[stimulus(k,N,fs,b) for k in shapes]+[stimulus('near-rail',N,fs,b)*.999]
        seconds=(8*3600 if name=='deep' else 2*3600) if extended else (3600 if name=='deep' else 1200)
        digest=hashlib.sha256();blocks=math.ceil(seconds*fs/N);st=time.thread_time()
        for i in range(blocks):
            j=(i//11)%len(signals);x=signals[j];sample=i%1901==0 or i==blocks-1
            y,t=q.process(x,sample)
            digest.update(y[::997].astype('<i4').tobytes())
            if sample:
                samples.append(dict(policy=name,fs=fs,bits=b,block=i,shape=(shapes+['inside-rail'])[j],**measure(x,y,fs,b)))
        clips,faults,state,fb=q.stats()
        rows.append(dict(policy=name,fs=fs,bits=b,seconds=blocks*N/fs,stereo_frames=blocks*N,
            clips=clips,faults=faults,sampled_state=state,sampled_feedback=fb,strided_sha=digest.hexdigest(),cpu_seconds=time.thread_time()-st))
        save(f'endurance{suffix}.csv',rows);save(f'endurance-checkpoints{suffix}.csv',samples)
        print(rows[-1],flush=True)
if __name__=='__main__':main()
