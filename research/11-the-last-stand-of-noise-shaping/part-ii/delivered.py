"""Matched stereo code streams, stationary spectra, nonlinear and private programme controls."""
from four import *
from spectral import labels,weight
from highmeter import meter
from measure import stimulus,psd,residual
from fixtures import standard
from paths import IX,labpath
from itertools import combinations
from collections import defaultdict
import subprocess, os, argparse
N=131072;WARM=32768
def fixtures(fs,b,manifest):
    for kind in ('multitone','quiet','silence'):
        yield kind,kind,stimulus(kind,WARM+N,fs,b),WARM
    for p in table(IX/'music-sources.csv'):
        if int(p['fs'])!=fs:continue
        file=Path(os.getenv('IX_MUSIC','/tmp/quantizer-ix'))/('music-'+p['id']+'.npy')
        if file.exists():
            x=np.load(file);assert checksum(x)==p['peq_sha256']
            yield 'peq-'+p['id'],'post-PEQ',x[:WARM+N],WARM
    if manifest:
        hashes=table(labpath(8,'ordinary_decibels')/'music-sources.csv')
        for i,r in enumerate(json.loads(Path(manifest).read_text())):
            if int(r['sample_rate'])*16!=fs:continue
            buf=subprocess.check_output(['ffmpeg','-v','error','-ss',str(r['start']),'-i',r['path'],'-t','8','-map','0:a:0','-f','f64le','-'])
            x=np.frombuffer(buf,'<f8').reshape(-1,2)[:262144];assert checksum(x)==hashes[i]['decoded_sha256']
            y=np.column_stack([standard(.5*x[:16384,c].copy()) for c in (0,1)])[16384:-16384].copy()
            yield f'music-{i}','music',y,8192
            if i in (0,1):yield f'music-{i}-quiet','attenuated music',y*2**-12,8192
def moment_rows(f,p,fs,b,domain):
    w=weight(domain,f,fs);df=f[1];out={}
    for j in range(3):
        power=(p*(2*np.pi*f)**(2*j)*w).sum()*df
        # Exact trapezoidal white PSD normalization on this same bin mask.
        g=(2*np.pi*f)**(2*j)*w;flat=2.**(-2*b)*(g.sum()-.5*(g[0]+g[-1]))/(len(f)-1)
        out[f'M{2*j}']=power;out[f'J{2*j}']=power/flat
    return out
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--music');opt=ap.parse_args();init_large()
    for fs in RATES:
        for b in (24,32):
            directory=HERE/'stream-results'/f'{fs}-{b}';directory.mkdir(parents=True,exist_ok=True)
            measures=[];bandrows=[];pairrows=[];hist=[];nl=[];momdiff=[];bytype=defaultdict(list)
            for fid,kind,x,warm in fixtures(fs,b,opt.music):
                xs=x[warm:-8192] if 'music' in kind else x[warm:];end=warm+len(xs)
                for seed in (11,97,541):
                    codes={};res={};rms={};spec={}
                    for which in (seed,seed+1000003):
                        for name in PROFILES:
                            q=Quant(bank(name,fs,b),b,4,seed=which);y=q.process(x)[0][warm:end]
                            assert not any(q.stats()[:2]);codes[name,which]=y
                            if which!=seed:continue
                            h,l=residual(xs,y,b);e=h+l;res[name]=e;rms[name]=np.sqrt(np.mean(e**2))
                            f,p=psd(h,l,fs);spec[name]=p
                            bytype[kind,name].append(p)
                            key=dict(fixture=fid,kind=kind,fs=fs,bits=b,profile=name,seed=seed)
                            mean=np.mean(e,axis=0);mag=abs(e);r=dict(**key,frames=len(e),clips=0,faults=0,mean_left=mean[0],mean_right=mean[1],rms=rms[name],peak=mag.max(),median=np.median(mag),p95=np.quantile(mag,.95),p99=np.quantile(mag,.99),p999=np.quantile(mag,.999),density_peak_dbfs_hz=db(p.max()),density_peak_hz=f[p.argmax()])
                            # Synchronous projections on the three probe tones and their 2nd/3rd harmonics.
                            if kind=='multitone':
                                for freq in (997,1994,2991,8011,16022,17897):
                                    ph=np.exp(-2j*np.pi*freq*np.arange(len(e))/fs)
                                    r[f'coherent_{freq}_real']=2*np.dot(e[:,0],ph).real/len(e)
                                    r[f'coherent_{freq}_imag']=2*np.dot(e[:,0],ph).imag/len(e)
                                if seed==11 and name=='Deep':
                                    buf=np.ascontiguousarray(np.stack([h[:,0],l[:,0]],axis=1)).tobytes()
                                    for lab,rate in [('audio',fs),('source',640000)]:
                                        v,dc,_=meter(len(e),rate,0,buf);r['mp_'+lab+'_dbfs']=float(v);r['mp_record_dc']=float(dc)
                            measures.append(r)
                            for lab in labels(fs):bandrows.append(dict(**key,band=lab,**moment_rows(f,p,fs,b,lab)))
                    for name in PROFILES:
                        for treatment,scale in [('absolute',1.),('equal-total',rms['TPDF']/rms[name])]:
                            d=res[name]*scale;sn=(.002*xs+.0003*xs**2)*d;nn=(.001+.0003*xs)*d*d+.0001*d**3
                            row=dict(fixture=fid,fs=fs,bits=b,seed=seed,profile=name,treatment=treatment,scale=scale)
                            for label,a in [('signal_noise',sn),('noise_noise_dc',nn),('noise_noise_ac',nn-nn.mean(axis=0))]:
                                fn,pn=psd(a,np.zeros_like(a),fs);row[label+'_dbfs']=db(pn[fn<=20000].sum()*fn[1])
                            nl.append(row)
                    for shared in (True,False):
                        pairs=list(combinations(PROFILES,2))+([] if shared else [(n,n) for n in PROFILES])
                        for a,c in pairs:
                            delta=codes[c,seed if shared else seed+1000003].astype('i8')-codes[a,seed]
                            vals,counts=np.unique(delta,return_counts=True);ad=np.abs(delta);nz=np.count_nonzero(delta)
                            key=dict(fixture=fid,fs=fs,bits=b,seed=seed,a=a,c=c,draws='shared' if shared else 'independent')
                            e=np.ldexp(delta.astype(float),1-b);fp,pp=psd(e,np.zeros_like(e),fs)
                            row=dict(**key,samples=delta.size,differ=nz,positive=int((delta>0).sum()),negative=int((delta<0).sum()),max_codes=ad.max(),mean_abs=ad.mean(),p50=np.median(ad),p95=np.quantile(ad,.95),p99=np.quantile(ad,.99),rms_codes=np.sqrt(np.mean(delta.astype(float)**2)),rms_fs=np.sqrt(np.mean(e**2)),peak_fs=abs(e).max())
                            for v in ('full','audio','source','protected-audio','protected-source','lp40','lp55','lp120'):
                                mr=moment_rows(fp,pp,fs,b,v);row[v+'_dbfs']=db(mr['M0'])
                                momdiff.append(dict(**key,view=v,**mr))
                            pairrows.append(row);hist.extend(dict(**key,c_minus_a=int(val),count=int(num)) for val,num in zip(vals,counts))
                            bytype[kind,'pair_'+a+'_'+c+'_'+key['draws']].append(pp)
                print(fs,b,fid,flush=True)
            for file,records in [('statistics',measures),('bands',bandrows),('pairs',pairrows),('code-histogram',hist),('nonlinear',nl),('difference-moments',momdiff)]:
                save(directory/(file+'.csv'),records)
            spectra={'frequency':f}
            for (label,name),pp in bytype.items():spectra[label+'_'+name]=np.mean(pp,axis=0)
            np.savez_compressed(directory/'density.npz',**spectra)
if __name__=='__main__':main()
