"""Stationary, two-limb residual metering and selected downstream controls."""
from base import *
from runtime3 import init_large,Quant
from measure import psd,residual,stimulus
from highmeter import meter
from importlib.util import spec_from_file_location,module_from_spec
from paths import IV,IX
import os
spec=spec_from_file_location('part4_validation',IV/'validate.py');old=module_from_spec(spec);spec.loader.exec_module(old)
def main():
    init_large();single='--single-section' in sys.argv;extra=single or '--extra' in sys.argv;extra_names=('one_strict','one_relaxed') if single else ('gentle','twopole')
    subset=lambda name:[r for r in rows(name) if r['name'] not in extra_names]
    data=subset('stationary.csv') if extra else [];recovery=subset('overload.csv') if extra else [];nonlinear=subset('nonlinear.csv') if extra else []
    spectra=dict(np.load(D/'actual-psd.npz')) if extra else {}
    for fs in RATES:
        source=next(r for r in csv.DictReader((IX/'music-sources.csv').open()) if int(r['fs'])==fs)
        fn=Path(os.getenv('IX_MUSIC','/tmp/quantizer-ix'))/('music-'+source['id']+'.npy')
        music=np.load(fn) if fn.exists() else None
        if music is not None:assert hashlib.sha256(music.tobytes()).hexdigest()==source['peq_sha256']
        banks={'flat':np.empty((0,4)),**{r['name']:np.array(r['sos']) for r in (json.loads((D/('one-section.json' if single else 'challengers.json')).read_text()) if extra else all_banks()) if r['fs']==fs}}
        for b in (24,32):
            n=131072;warm=32768
            for sig,seeds in [('multitone',(11,97,541)),('quiet',(11,97,541)),('music',(97,))]:
                if sig=='music' and music is None:continue
                x=music[:warm+n] if sig=='music' else stimulus(sig,warm+n,fs,b)
                for seed in seeds:
                    flat_rms=None
                    for name,s in banks.items():
                        q=Quant(s,b,4,seed=seed);y=q.process(x)[0]
                        h,l=residual(x[warm:],y[warm:],b);e=h+l;f,p=psd(h,l,fs);df=f[1];clip,fault=q.stats()[:2];assert clip==fault==0
                        ident=dict(fs=fs,bits=b,signal=sig,seed=seed,name=name);r=dict(**ident,clips=clip,faults=fault,mean=np.mean(e),peak=np.max(abs(e)),peak_density_dbfs_hz=db(max(p)),broadband_dbfs=db(np.mean(e**2)))
                        for k,a in masks(f,fs).items():r[k+'_dbfs']=db((p*a).sum()*df)
                        for j,w in enumerate(objective(f,fs)):r['J'+str(2*j)]=float((p*w).sum()*df*2**(2*b))
                        if sig=='multitone' and seed==11:
                            buf=np.ascontiguousarray(np.stack([h[:,0],l[:,0]],1)).tobytes();r['independent_audio_dbfs']=float(meter(n,fs,0,buf)[0])
                            if b==32:spectra[str(fs)]=f;spectra[f'{fs}_{name}']=p
                            rms=np.sqrt(np.mean(e**2))
                            if name=='flat':flat_rms=rms
                            for treatment,scale in [('absolute',1),('equal-power',flat_rms/rms)]:
                                d=e*scale;xx=x[warm:];sn=(.002*xx+.0003*xx**2)*d;nn=(.001+.0003*xx)*d*d+.0001*d**3
                                if not extra or name!="flat":nonlinear.append(dict(**ident,treatment=treatment,signal_noise=old.audible_psd(sn,fs),noise_noise=old.audible_psd(nn,fs),noise_noise_ac=old.audible_psd(nn-nn.mean(axis=0),fs)))
                        if not extra or name!="flat":data.append(r)
            for name,s in banks.items():
                v=old.recovery(s,fs,b);assert v['faults']==v['post_reset_differences']==v['unaffected_differences']==0
                if not extra or name!="flat":recovery.append(dict(fs=fs,bits=b,name=name,**v))
            write('stationary.csv',data);write('overload.csv',recovery);write('nonlinear.csv',nonlinear);np.savez_compressed(D/'actual-psd.npz',**spectra)
if __name__=='__main__':main()
