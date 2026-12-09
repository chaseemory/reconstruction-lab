from runtime3 import *
from scipy import signal
from scipy.special import ndtri
import math
def qualify():
    rows=[]; conditional=[]; events=[]; recovery=[]; worst=[]
    free='--free' in sys.argv
    from free_qual import selected
    for name,fs,b,s in (selected() if free else candidates()):
        if not len(s) or (not free and name not in ('lowgain','deep','bounded18n32')):continue
        key=dict(policy=name,fs=fs,bits=b)
        step=2.**(1-b);N=65536
        signals={k:stimulus(k,N,fs,b) for k in ['silence','dc','quiet','fade','edge','sparse','threshold','noise','multitone','near-dc','near-rail']}
        signals['negative_dc']=np.full((N,2),-.37);signals['sub_lsb']=np.full((N,2),.125*step)
        signals['alternating']=np.repeat((.99*(-1.)**np.arange(N))[:,None],2,axis=1)
        for src in csv.DictReader((P.parent/'music-sources.csv').open()):
            if int(src['fs'])==fs:
                from pathlib import Path
                z=Path('/tmp/quantizer-ix')/f"music-{src['id']}.npy"
                if z.exists():signals['music'+src['id']]=np.load(z,mmap_mode='r')[:N]
        for shape,x in signals.items():
            for seed in [13,167,1031,4099]:
                q=Quant(s,b,seed=seed);y,t=q.process(x,True)
                e=t[:,:,0];clips,faults,state,fb=q.stats();f,v=psd(*residual(x,y,b),fs)
                # Classical white-innovation spectral-line threshold, familywise 1%.
                ed=e[:,0]-e[:,0].mean();line=2*abs(np.fft.rfft(ed)[1:])/len(e)
                limit=2*np.std(ed)*np.sqrt(np.log(len(line)/.01)/len(e))
                cor=lambda a,c: np.mean((a-a.mean())*(c-c.mean()))/(max(1e-100,a.std()*c.std()))
                rows.append(dict(**key,shape=shape,seed=seed,n=len(x),clips=clips,faults=faults,
                    state_lsb=state,fb_lsb=fb,innovation_std=e.std(),mean=e.mean(),stereo_corr=cor(e[:,0],e[:,1]),
                    input_corr=cor(x[:,0],e[:,0]),lag1=cor(ed[:-1],ed[1:]),maxline_lsb=max(line),
                    maxline_hz=(1+np.argmax(line))*fs/len(e),ideal_white_familywise_limit_lsb=limit,**bands(f,v)))
                if shape in ['noise','threshold','fade','silence','multitone']:
                    frac=np.remainder(np.ldexp(x,b-1)+t[:,:,1],1)
                    for j in range(8):
                        obs=e[(frac>=j/8)&(frac<(j+1)/8)]
                        if len(obs):conditional.append(dict(**key,shape=shape,seed=seed,bin=j,count=len(obs),mean=obs.mean(),second=np.mean(obs**2)))
        # Clip and measure the very first affected sample and its vicinity; no taper.
        half=2048; fir=signal.firwin(2*half+1,20000,fs=fs,window=('kaiser',25))
        base=stimulus('multitone',N,fs,b)*.3;on=N//2
        for pattern,length in [('one',1),('burst',31),('sustained',4096),('alternating',1024),('intermittent',2048),('both',64),('nan',1),('gain_release',512),('inside',512),('outside',512)]:
            x=base.copy();idx=np.arange(on,on+length,13 if pattern=='intermittent' else 1)
            x[idx,0]=1.2
            if pattern=='alternating':x[idx[1::2],0]=-1.2
            if pattern=='both':x[idx,1]=-1.2
            if pattern=='nan':x[idx,0]=np.nan
            if pattern=='gain_release':x[on+length:]*=.001
            if pattern in ('inside','outside'):
                bound,rr=certificate(s,early=True)
                reserve=bound['positive_rail_reserve']
                x[idx,0]=1-step*(reserve if pattern=='inside' else 1)
            ref=np.nan_to_num(np.clip(x,-1,1-step),nan=0.)
            q=Quant(s,b,4,seed=739); y0,_=q.process(x[:on]);acc=[y0];reset_at=[]
            for j in range(on,on+length+128):
                before=q.stats()[:2];yy,_=q.process(x[j:j+1]);acc.append(yy)
                if np.any(q.stats()[:2]>before):reset_at.append(j)
            z,_=q.process(x[on+length+128:]);acc.append(z);y=np.concatenate(acc)
            clean=Quant(s,b,4,seed=739).process(base if pattern!='gain_release' else np.concatenate([base[:on+length],base[on+length:]*.001]))[0]
            h,l=residual(ref,y,b)
            rr=h[:,0]+l[:,0]; projected=signal.oaconvolve(rr,fir,mode='same')
            end=on+length
            for shift in [-half,-256,0,256,1024,2048,4096,8192]:
                a=end+shift;block=projected[a:a+256]
                recovery.append(dict(**key,pattern=pattern,offset_after_end=shift,window=256,rms=np.sqrt(np.mean(block**2)),peak=max(abs(block))))
            events.append(dict(**key,pattern=pattern,frames=length,resets=len(reset_at),last_reset_rel=reset_at[-1]-on if reset_at else '',
                right_changes=int(sum(clean[:,1]!=y[:,1])),additional_peak_lsb=max(abs(rr[on:end+4096]))/step,
                event_sample_lsb=rr[on]/step,projected_peak=max(abs(projected[on-half:end+half])),post_state_clips=q.stats()[0],faults=q.stats()[1]))
        # Prefix innovation impulse matched in sign; independent, bounded-input LTI stress control.
        A,B=matrix(s);C=np.tile([1.,0],len(s));u=B.copy();h=[]
        for j in range(8192):h.append(C@u);u=A@u
        hist=1.5*np.sign(h[::-1]);z=np.zeros_like(B)
        for e in hist:z=A@z+B*e
        worst.append(dict(**key,steps=len(h),forced_feedback=C@z,l1_constructed=1.5*sum(abs(np.array(h)))))
        for file,data in [('robustness.csv',rows),('conditional.csv',conditional),('clip.csv',events),('recovery.csv',recovery),('innovation-stress.csv',worst)]:save(file.replace('.csv','-free.csv') if free else file,data)
        print(key,flush=True)
if __name__=='__main__':
    init_large();qualify()
