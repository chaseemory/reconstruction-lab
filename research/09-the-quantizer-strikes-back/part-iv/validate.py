"""Matched native code, long-meter, downstream polynomial and one-channel reset tests."""
from finalist import banks_for
from shared import *
from highmeter import meter
from runtime3 import init_large, Quant
from measure import psd,residual,stimulus
import hashlib
import os

N=131072
WARM=32768
NEW=('reach14','reach400','ensemble420','ensemble31','matchedReach','reach400R')
def audible_psd(x,fs):
    f,p=psd(x,np.zeros_like(x),fs)
    return db(p[f<=20000].sum()*f[1])

def recovery(s,fs,b):
    x=stimulus('multitone',8192,fs,b)
    end=4096
    bad=x.copy();bad[end-32:end,0]=1.25
    clipped=Quant(s,b,4,seed=97)
    y,_=clipped.process(bad)
    clean=Quant(s,b,4,seed=97).process(x)[0]
    # Reset the separate stream on its last pre-comparison frame with an overload.
    control=x.copy();control[end-1,0]=1.25
    single=Quant(s,b,4,seed=97).process(control)[0]
    return dict(clips=int(clipped.stats()[0]),faults=int(clipped.stats()[1]),
                unaffected_differences=int(np.count_nonzero(y[:,1]!=clean[:,1])),
                post_reset_differences=int(np.count_nonzero(y[end:]!=single[end:])))

def main():
    init_large();rows=[];nonlinear=[];overload=[];spectra={}
    music=list(csv.DictReader((HERE.parent/'music-sources.csv').open()))
    for fs in RATES:
        source=next(r for r in music if int(r['fs'])==fs)
        filename=Path(os.getenv('IX_MUSIC','/tmp/quantizer-ix'))/f"music-{source['id']}.npy"
        audio=None
        if filename.exists():
            audio=np.load(filename)
            assert hashlib.sha256(audio.tobytes()).hexdigest()==source['peq_sha256']
        for bits in (24,32):
            banks=banks_for(fs,bits)
            subset={k:banks[k] for k in ('deep','free18n48',*NEW)}
            for signal,seeds in [('multitone',(11,97,541)),('quiet',(97,)),('music',(541,))]:
                if signal=='music' and audio is None:continue
                x=audio[:N+WARM] if signal=='music' else stimulus(signal,N+WARM,fs,bits)
                for seed in seeds:
                    reference_rms=None
                    for label,s in subset.items():
                        q=Quant(s,bits,4,seed=seed);y,_=q.process(x)
                        h,l=residual(x[WARM:],y[WARM:],bits)
                        e=h+l
                        f,p=psd(h,l,fs)
                        buf=np.ascontiguousarray(np.column_stack((h[:,0],l[:,0]))).tobytes()
                        measured,dc,_=meter(N,fs,0,buf)
                        key=dict(design=label,fs=fs,bits=bits,signal=signal,seed=seed)
                        row=dict(**key,frames=N,stationary_dbfs=float(measured),record_mean=float(dc),
                                 total_dbfs=db(np.mean(e*e)),clips=int(q.stats()[0]),faults=int(q.stats()[1]))
                        for a,z in zip(EDGES[1:],(*EDGES[2:],fs/2)):
                            row[band_key(a,z,fs)]=db(p[(f>=a)&(f<z)].sum()*f[1])
                        rows.append(row)
                        if signal=='multitone':
                            if seed==11 and bits==32:
                                spectra[f'{fs}_f']=f;spectra[f'{fs}_{label}']=p
                            rms=np.sqrt(np.mean(e*e))
                            if label=='deep':reference_rms=rms
                            xx=x[WARM:]
                            for treatment,scale in [('absolute',1),('equal-total',reference_rms/rms)]:
                                d=e*scale
                                sn=(.002*xx+.0003*xx**2)*d
                                nn=(.001+.0003*xx)*d*d+.0001*d**3
                                nonlinear.append(dict(**key,treatment=treatment,scale=scale,
                                    signal_noise=audible_psd(sn,fs),noise_noise=audible_psd(nn,fs),
                                    noise_noise_ac=audible_psd(nn-nn.mean(axis=0),fs)))
            for label in NEW:overload.append(dict(design=label,fs=fs,bits=bits,**recovery(banks[label],fs,bits)))
            save('runtime.csv',rows);save('nonlinear.csv',nonlinear);save('overload.csv',overload)
            np.savez_compressed(HERE/'measured-psd.npz',**spectra)
            print(fs,bits,len(rows),flush=True)
if __name__=='__main__':main()
