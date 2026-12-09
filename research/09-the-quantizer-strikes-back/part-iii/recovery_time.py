"""Verify exact cold-state equivalence and measure conditional projected recovery above the meter floor."""
from runtime3 import *
from free_qual import selected
from scipy.signal import firwin,oaconvolve
def main():
    init_large();rows=[];stats=[]
    for name,fs,b,s in list(policies(True))+list(selected()):
        if fs!=768000 or name not in ('deep','lowgain','bounded18n32','free18n32','free18n48'):continue
        key=dict(policy=name,fs=fs,bits=b);N=65536;pre=16384;win=256;half=4096
        fir=firwin(2*half+1,20000,fs=fs,window=('kaiser',39))
        control=stimulus('multitone',N,fs,b)*.3
        for event,length in [('one',1),('alternating',128),('sustained',2048),('nonfinite',3)]:
            end=pre+length;sig=control.copy()
            sig[pre:end,0]=np.resize([1.1,-1.1] if event=='alternating' else [1.1],length)
            if event=='nonfinite':sig[pre:end,0]=[np.nan,np.inf,-np.inf]
            ref=np.nan_to_num(np.clip(sig,-1,1-2.**(1-b)),nan=0,posinf=0,neginf=0)
            if event=='nonfinite':ref[pre:end,0]=0
            times=[];peaks=[];wrong=0;right=0;worst_after=0
            for seed in [7,11,23,31,67,109,271,607]:
                q=Quant(s,b,4,seed=seed);y=q.process(sig)[0]
                coldseed=(seed+2*end*0x9e3779b97f4a7c15)&(2**64-1)
                cold=Quant(s,b,4,seed=coldseed).process(sig[end:])[0]
                yc=Quant(s,b,4,seed=seed).process(control)[0]
                wrong+=np.count_nonzero(cold[:,0]!=y[end:,0]);right+=np.count_nonzero(yc[:,1]!=y[:,1])
                e=sum(residual(ref,y,b))[:,0];ec=sum(residual(control,yc,b))[:,0]
                proj=oaconvolve(e,fir,mode='same');base=oaconvolve(ec,fir,mode='same')
                # Each seed has a separate nominal envelope under the identical meter.
                rms=lambda a:np.sqrt(np.mean(a.reshape(-1,win)**2,axis=1))
                nominal=rms(base[8192:57344]);cutoff=2*np.quantile(nominal,.99)
                vals=rms(proj[end:end+16384]);over=np.flatnonzero(vals>cutoff)
                t=(over[-1]+1)*win if len(over) else 0;times.append(t);peaks.append(max(abs(proj[end-half:end+half])))
                worst_after=max(worst_after,max(vals[half//win:])/cutoff)
                stats.append(dict(**key,event=event,seed=seed,window_samples=win,analysis_half=half,
                    stationary99_rms=np.quantile(nominal,.99),last_window_end_over_2x99=t,
                    after_last_event_peak=peaks[-1],after_half_over_ratio=max(vals[half//win:])/cutoff))
            rows.append(dict(**key,event=event,frames=length,seeds=len(times),cold_start_different_codes=wrong,
                unaffected_different_codes=right,last_over_samples_max=max(times),last_over_us=max(times)*1e6/fs,
                analysis_half_us=half*1e6/fs,max_over_ratio_after_half=worst_after,event_projected_peak=max(peaks)))
        save('recovery-time.csv',rows);save('recovery-windows.csv',stats)
if __name__=='__main__':main()
