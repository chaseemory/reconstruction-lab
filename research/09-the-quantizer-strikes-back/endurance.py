"""Fast-forward 20 minutes per format; retain periodic residuals and deterministic output fingerprints."""
from measure import *
import platform,time
def main():
    rows=[];samples=[];hashes=[]
    for p in getchoices():
        fs,b=p['fs'],p['bits']
        if fs<700000:continue
        q=Quant(p['sos'],b,4,seed=104729);N=16384
        x=[stimulus(k,N,fs,b) for k in ['quiet','edge','noise','fade','dc','multitone','silence','threshold','sparse']]
        # Generate a separate fingerprint from exact dyadics, independent of host libm.
        t=np.arange(8192,dtype=np.int64)
        ref=np.ascontiguousarray(np.stack([((t*31337)%65537-32768)*2.**-16,((t*19973)%65539-32769)*2.**-16],axis=1))
        for mode in (0,2,4):
            qq=Quant(p['sos'],b,mode,q=40,seed=104729);y,_=qq.process(ref)
            hashes.append(dict(fs=fs,bits=b,mode=mode,sha256_s32le=hashlib.sha256(y.astype('<i4').tobytes()).hexdigest()))
        blocks=math.ceil(1200*fs/N);digest=hashlib.sha256();start=time.thread_time();peak=0
        for i in range(blocks):
            z=x[(i//11)%len(x)];sample=i%997==0 or i==blocks-1
            y,trace=q.process(z,trace=sample)
            digest.update(y[::1024].astype('<i4').tobytes())
            if sample:
                r=measure(z,y,fs,b);peak=max(peak,r['instantaneous_peak'])
                samples.append(dict(fs=fs,bits=b,block=i,input_family=(i//11)%len(x),**r))
        clips,faults,state,fb=q.stats();assert clips==faults==0
        rows.append(dict(fs=fs,bits=b,blocks=blocks,stereo_frames=blocks*N,audio_seconds=blocks*N/fs,elapsed_thread_cpu=time.thread_time()-start,
                         clips=int(clips),faults=int(faults),sampled_state_peak=state,sampled_feedback_peak=fb,sampled_error_peak=peak,strided_sha256=digest.hexdigest()))
        save('endurance-m1.csv',rows);save('endurance-samples.csv',samples);save('fingerprints-m1.csv',hashes)
if __name__=='__main__':
    import math
    main()
