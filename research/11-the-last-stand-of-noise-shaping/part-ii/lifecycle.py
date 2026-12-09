"""Actual native stereo codes through mode or stream changes. Dither draws stay frame-indexed."""
from four import *
from measure import stimulus, residual
from fixtures import standard
from stability import certificate,ordering
from scipy import fft
from itertools import permutations
import sys
sys.path.insert(0,str(HERE/'implementation'))
from oracle import Quantizer
def stream(name,fs,b,seed,pos=0):
    q=Quant(bank(name,fs,b),b,4,seed=seed)
    if pos:
        # Scratch ABI has no random seek. Advance both streams and clear feedback.
        q.process(np.zeros((pos,2)));q.lib.reset(q.p)
    return q
def proj(x,fs,view):
    pad=8192
    a=np.pad(x,((pad,pad),(0,0)))
    return fft.irfft(fft.rfft(a,axis=0)*transfer(view,fft.rfftfreq(len(a),1/fs),fs)[:,None],n=len(a),axis=0)[pad:-pad]
def main():
    init_large();rs=[];st=[];vec=[];tests=[];traces={}
    for fs in RATES:
        for b in (24,32):
            event=12288;N=32768;seed=97
            x=stimulus('multitone',N,fs,b)
            # Additional controls use the native Standard reconstruction of an alternating step/impulse.
            z=np.zeros(1024);z[200:280]=.96;z[280:340]=-.96;z[700]=.99
            y=standard(z);peaks=np.column_stack((y,-y))
            for name in PROFILES:
                k=dict(fs=fs,bits=b,profile=name);q=stream(name,fs,b,seed)
                full=q.process(x)[0]
                p=stream(name,fs,b,seed);parts=np.split(x,[1,23,345,8191,12345]);chopped=np.concatenate([p.process(a)[0] for a in parts])
                assert np.array_equal(full,chopped)
                p=stream(name,fs,b,seed);scalar,tr=p.process(x,True)
                assert np.array_equal(scalar,full)
                assert not np.array_equal(tr[:,0,2],tr[:,1,2])
                # Reference packet spans ordinary and threshold cases, both rails and nonfinite words.
                special=np.array([[0.,-0.],[.5/2**(b-1),-.5/2**(b-1)],[1.,-1.],[1.1,.3],[-1.2,.2],[np.nan,.1],[np.inf,-np.inf]])
                packet=np.vstack([x[:40],special,x[40:64]]);q=stream(name,fs,b,seed);codes=q.process(packet)[0]
                gold=Quantizer(name,fs//16,fs,b,seed)
                ref=np.array([[gold.sample(float(v),c) for c,v in enumerate(pair)] for pair in packet],dtype='<i4')
                assert np.array_equal(codes,ref)
                vec.append(dict(**k,seed=seed,input_hex=[[v.hex() for v in pair] for pair in packet],codes=codes.tolist(),sha256=hashlib.sha256(codes.astype('<i4').tobytes()).hexdigest()))
                bad=x.copy();bad[1600:1750,0]=1.2;bad[2500:2600:2,0]=-1.2;bad[4800:4803,0]=[np.nan,-np.inf,np.inf]
                p=stream(name,fs,b,seed);out=p.process(bad)[0]
                assert np.array_equal(out[:,1],full[:,1]) and np.all(out[4800:4803,0]==0)
                oracle=stream(name,fs,b,seed,4803);after=oracle.process(x[4803:])[0]
                assert np.array_equal(out[4803:,0],after[:,0]);assert p.stats()[1]==3
                pq=stream(name,fs,b,seed);pw=pq.process(peaks)[0]
                tests.append(dict(**k,nonfinite_faults=int(p.stats()[1]),overloads=int(p.stats()[0]),unaffected_differences=0,after_reset_differences=0,partition_differences=0,scalar_simd_differences=0,dither_lr=np.corrcoef(tr[:,:,2].T)[0,1],max_observed_state_lsb=float(stream_state(name,fs,b,x)),oversampled_peak=np.max(abs(peaks)),oversample_clips=int(pq.stats()[0]),oversample_faults=int(pq.stats()[1])))
                if name=='Deep':
                    for order in ('original','reverse','balanced'):
                        sos=ordering(bank(name,fs,b),order,fs);cert,_=certificate(sos,direct=True)
                        q=Quant(sos,b,4,seed=seed);w,trace=q.process(x,True)
                        assert cert['certified'] and q.stats()[2]<=cert['max_state_bound'] and q.stats()[3]<=cert['feedback_bound']
                        st.append(dict(**k,order=order,bank_sha256=checksum(sos),state=q.stats()[2],feedback=q.stats()[3],code_differences=int(np.count_nonzero(w!=full)),**cert))
            for source,dest in permutations(PROFILES,2):
                for typ in ('profile','prewarm','overload-before','overload-after'):
                    z=x.copy()
                    if typ=='overload-before':z[event-16:event,0]=-1.3
                    if typ=='overload-after':z[event:event+16,0]=1.3
                    qa=stream(source,fs,b,seed);first=qa.process(z[:event])[0]
                    identical=stream(dest,fs,b,seed).process(z)[0]
                    history=event if typ=='prewarm' else 0
                    qb=stream(dest,fs,b,seed,event-history)
                    if history:qb.process(z[event-history:event])
                    last=qb.process(z[event:])[0]
                    if history:assert np.array_equal(last,identical[event:])
                    # Error contributed by reset relative to a continuously warm destination.
                    delta=np.zeros_like(z);delta[event:]=np.ldexp(last.astype(float)-identical[event:],1-b)
                    codes=np.vstack((first,last));err=np.ldexp(codes.astype(float),1-b)-np.clip(z,-1,1-2.**(1-b))
                    aud=proj(delta,fs,'protected-audio');src=proj(delta,fs,'protected-source')
                    win=256;diff=np.flatnonzero(np.any(delta[event:]!=0,axis=1))
                    row=dict(fs=fs,bits=b,source=source,dest=dest,event=typ,peak_dbfs=float(db(np.max(abs(err[event-256:event+256]))**2)),reset_peak_codes=int(np.max(abs(delta))*2**(b-1)),last_different_frame=int(diff[-1]) if len(diff) else -1,followup_frames=N-event,protected_audio_event_rms=np.sqrt(np.mean(aud[event-win:event+win]**2)),protected_source_event_rms=np.sqrt(np.mean(src[event-win:event+win]**2)),clips=int(qa.stats()[0]+qb.stats()[0]),faults=int(qa.stats()[1]+qb.stats()[1]))
                    for i in (0,1,2,4,8,16,32,64):
                        row[f'window_{i}_reset_rms']=np.sqrt(np.mean(delta[event+i*win:event+(i+1)*win]**2))
                    rs.append(row)
                    if (fs,b,typ)==(768000,32,'profile'):traces[source+'_'+dest]=np.sqrt(np.mean(aud.reshape(-1,128,2)**2,axis=(1,2)))
            # Same-rate gapless, discontinuity, mute, depth and rate changes. Reference new epochs at a known frame.
            for name in PROFILES:
                for kind in ('gapless','seek','mute','depth-change','rate-change'):
                    to_b=56-b if kind=='depth-change' else b
                    to_fs=(sum(RATES)-fs) if kind=='rate-change' else fs
                    q=stream(name,fs,b,seed);q.process(x[:event])
                    target=stream(name,to_fs,to_b,seed,event)
                    if kind=='gapless':ref=stream(name,fs,b,seed).process(x)[0][event:];got=q.process(x[event:])[0]
                    elif kind=='mute':
                        # Explicit zero-code bypass; advance RNG as rendered time elapses.
                        n=2048;mute=np.zeros((n,2),dtype='i4');q.process(np.zeros((n,2)));q.lib.reset(q.p)
                        got=q.process(x[event+n:])[0];ref=stream(name,fs,b,seed,event+n).process(x[event+n:])[0];assert not mute.any()
                    else:
                        # An adapter creates fresh destination state at the same RNG frame.
                        got=target.process(x[event:])[0]
                        ref=stream(name,to_fs,to_b,seed,event).process(x[event:])[0]
                    assert np.array_equal(got,ref)
                    rs.append(dict(fs=fs,bits=b,source=name,dest=name,event=kind,destination_hz=to_fs,destination_bits=to_b,reference_code_differences=0,followup_frames=len(got),first_frame=event))
    save('lifecycle.csv',rs);save('robustness.csv',tests);save('deep-ordering.csv',st)
    (HERE/'implementation/vectors.json').write_text(json.dumps(vec,separators=(',',':'))+'\n')
    np.savez_compressed(HERE/'transitions.npz',**traces)
def stream_state(name,fs,b,x):
    q=stream(name,fs,b,97);q.process(x,True);return q.stats()[2]
if __name__=='__main__':main()
