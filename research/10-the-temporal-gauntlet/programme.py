"""Private, un-EQ'd Standard music and complete-history isolated analytical pulse controls."""
from fixtures import *
from observe import *
from banks import table
from scipy import signal as dsp
import argparse, subprocess, hashlib
from native import residual
def measured_bands(x,fs):
    n=len(x);z=fft.rfft(x);f=fft.rfftfreq(n,1/fs);guard=8192;core=x[guard:-guard]
    out=dict(rms=np.sqrt(np.mean(core**2)),peak=max(abs(core)),mean=np.mean(core))
    for view in ('interior-audio','interior-source','lp40','lp55','lp120'):
        proj=fft.irfft(z*transfer(view,f,fs),n=n)[guard:-guard]
        out[view]=np.sqrt(np.mean(proj**2))
    return out
def music(path):
    measured=[]
    inputs=json.loads(Path(path).read_text());log=list(csv.DictReader((labpath(8,'ordinary_decibels')/'music-sources.csv').open()))
    for i,t in enumerate(inputs):
        fs=int(t['sample_rate'])*16
        audio=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t['start']),'-i',t['path'],'-t','8','-map','0:a:0','-f','f64le','-'])
        src=np.frombuffer(audio,'<f8').reshape(-1,2)[:262144]
        assert hashlib.sha256(src.tobytes()).hexdigest()==log[i]['decoded_sha256']
        rendered=np.column_stack([standard(.5*src[:16384,c].copy()) for c in range(2)])
        x=rendered[16384:-16384].copy()
        for b in (24,32):
            for name,s,*_ in candidates(fs,b):
                if name=='standard':continue
                if name=='nearest':
                    words=np.rint(x*2**(b-1)).astype('i4');stat=[0,0]
                else:
                    q=Quant(s,b,4,seed=97);words=q.process(x)[0];stat=q.stats()
                assert stat[0]==stat[1]==0
                hi,lo=residual(x,words,b)
                for ch in range(2):measured.append(dict(id=i,fs=fs,bits=b,design=name,channel=ch,frames=len(x)-16384,clips=0,faults=0,**measured_bands((hi+lo)[:,ch],fs)))
    table('music.csv',measured)
def isolated():
    rows=[];traces={}
    for bw in (14000,20000,23500):
        for off in (0,44,128,191):
            # The sinc-squared ideal has infinite tails. Generate every input needed by the FIR.
            raw_t=np.arange(-4096,4096)
            def values(index,mul):
                from math import gcd
                den=48000*mul;period=2*den//gcd(bw,2*den)
                with vi.mp.workprec(220):
                    sincargs=[vi.mp.sinpi(vi.mp.mpf(bw)*(j-vi.mp.mpf(off)*mul/256)/den) for j in range(period)]
                    scale=vi.mp.pi*bw/den
                    def sample(j):
                        a=(int(j)-vi.mp.mpf(off)*mul/256)*scale
                        return (sincargs[int(j)%period]/a)**2/2 if a else vi.mp.mpf('.5')
                    data=[sample(j) for j in index];high=np.array(list(map(float,data)))
                    tail=np.array([float(v-a) for v,a in zip(data,high)])
                    return high,tail
            x,_=values(raw_t,1);y=standard(x)
            ix=np.arange(-16384,16384)
            h,l=values(ix,16);center=y[65536+ix];ei=(center-h)-l
            for fs in (705600,768000):
                for bits in (24,32):
                    for name,s,*_ in candidates(fs,bits):
                        for seed in ([0] if name in ('nearest','standard') else [11,97,541]):
                            trace=y[65536-16384-8192:65536+16384];qh,ql,stat=encode(trace,name,s,bits,seed)
                            e=ei+qh[8192:]+ql[8192:]
                            for view in ('full','interior-audio','interior-source'):
                                v=e if view=='full' else fft.irfft(fft.rfft(e)*transfer(view,fft.rfftfreq(len(e),1/fs),fs))
                                v=v[8192:-8192];split=8192+round(off/16)
                                pre=v[:split];post=v[split:];back=np.r_[v[:2048],v[-2048:]]
                                rows.append(dict(fs=fs,bits=bits,band_nominal=bw,off=off,seed=seed,design=name,view=view,pre_peak=max(abs(pre)),post_peak=max(abs(post)),pre_energy=pre@pre/fs,post_energy=post@post/fs,background_rms=np.sqrt(np.mean(back**2)),clips=int(stat[0]),faults=int(stat[1])))
                                if (fs,bits,bw,off,seed) in ((768000,32,20000,44,11),(768000,32,20000,44,0)):
                                    traces[name+'_'+view]=v.reshape(-1,32).std(axis=1)
            table('isolated.csv',rows)
    np.savez_compressed(D/'echo-envelopes.npz',**traces)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--music');args=ap.parse_args();init_large()
    if args.music:music(args.music)
    else:isolated()
