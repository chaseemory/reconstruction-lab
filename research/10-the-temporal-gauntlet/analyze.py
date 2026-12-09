"""Summarize matched cases without treating extra seeds as extra independent stimuli."""
from paths import *
from collections import defaultdict
from banks import table
from scipy.stats import spearmanr
import csv,numpy as np
from fixtures import is_history
from observe import LABELS
NAMES=['rate','bits','design','view','cohort']
def db(x):return 20*np.log10(max(float(x),1e-300)) if x>0 else -np.inf
def rms(x):return np.sqrt(np.mean(x*x))
def filekey(p):
    sh,b,rate=p.stem.rsplit('-',2);return sh,int(b),int(rate)
def distributions(x):
    a=abs(x)
    if not len(a):return [np.nan]*6
    return [rms(a),np.median(a),np.quantile(a,.95),np.quantile(a,.99) if len(a)>=100 else np.nan,np.quantile(a,.999) if len(a)>=1000 else np.nan,max(a)]
def main():
    predicted={(int(r['fs']),int(r['bits']),r['name'],r['view']):r for r in csv.DictReader((D/'predictions.csv').open())}
    wave=[];timing=[];models=[];ranks=[];spread=[];bycase=[];topologies=[];worst=[]
    paths=sorted((D/'cases').glob('*.npz')) + sorted((D/'protected').glob('*.npz'))
    for fs in (705600,768000):
        for bits in (24,32):
            groups=defaultdict(list)
            sourcepaths=[p for p in paths if filekey(p)[2]==fs]
            for fileid,p in enumerate(sourcepaths):
                sh,b,_=filekey(p)
                with np.load(p) as d:
                    k=d['keys'];t=d['timing'];v=d['wave'];views=d['views'];names=d['names']
                mask=k[:,1]==bits;k=k[mask];t=t[mask];v=v[mask]
                # Interpolation-only reference for every particular offset, view and bit-depth cohort.
                base=np.zeros((256,len(views),6));i=k[:,2]==0;base[k[i,0],k[i,4]]=t[i,:,0]
                dt=t[:,:,0]-base[k[:,0],k[:,4]]
                h=np.array([is_history(sh,b,int(o)) for o in k[:,0]])
                flags=np.column_stack((h,np.full(len(k),sh.startswith('hold')),np.isin(k[:,3],[0,11,97,541]),k[:,0],k[:,3],np.full(len(k),fileid)))
                for j,name in enumerate(names):
                    for g,view in enumerate(views):
                        m=(k[:,2]==j)&(k[:,4]==g)
                        # measured scales, conditioning, root statuses and convenient compact identity
                        groups[str(name),str(view)].append((flags[m],v[m][:,:,[0,2,7,8,9,10,11,12,13]],
                            t[m,:,0],dt[m],t[m,:,1],t[m,:,2],t[m,:,5]))
                        if name in ('standard','flat','deep','retune360','reach400R','free18n48') and view in ('full','interior-audio') and m.any():
                            m=m&np.isin(k[:,3],[0,11,97,541])
                            bycase.append(dict(fs=fs,bits=bits,design=name,view=view,shape=sh,nominal=b,actual_hz=b*fs/768000 if b else .9809*fs/32,crest_rms_s=rms(t[m,0,0][np.isfinite(t[m,0,0])]) if np.isfinite(t[m,0,0]).any() else np.nan,median_curvature=np.nanmedian(abs(t[m,0,2])) if np.isfinite(t[m,0,2]).any() else np.nan))
            for (name,view),chunks in groups.items():
                flags,v,tt,dt,linear,den,status=[np.concatenate(parts) for parts in zip(*chunks)]
                mult=(flags[:,2]>0)
                pred=predicted.get((fs,bits,name,view))
                for cohort,select in [('historical',mult&(flags[:,0]>0)),('expanded',mult),('holdout',mult&(flags[:,1]>0))]:
                    if not select.any():continue
                    key=dict(zip(NAMES,(fs,bits,name,view,cohort)))
                    for stage,j in [('quant',0),('total',1)]:
                        vals=v[select,j];pk=np.argmax(vals[:,1]);row=flags[select][pk]
                        wave.append(dict(**key,stage=stage,records=len(vals),equal_case_rms_dbfs=db(rms(vals[:,0])),median_rms_dbfs=db(np.median(vals[:,0])),peak_dbfs=db(vals[pk,1]),worst_case=sourcepaths[int(row[5])].stem,worst_offset=int(row[3]),worst_seed=int(row[4]),M0=np.mean(vals[:,2]),M2=np.mean(vals[:,3]),M4=np.mean(vals[:,4]),pre_peak=max(vals[:,5]),post_peak=max(vals[:,6]),pre_energy=np.mean(vals[:,7]),post_energy=np.mean(vals[:,8])))
                    for i,feature in enumerate(LABELS):
                        ts=status[select,i];entry=dict(**key,feature=feature,requested=len(ts))
                        for code,col in enumerate(('matched','missing','multiple','absent_reference','unresolved','wrong_orientation')):entry[col]=int(sum(ts==code))
                        topologies.append(entry)
                        m=select&np.isfinite(tt[:,i]);n=m.sum()
                        if not n:continue
                        for stage,raw in [('quant',dt[m,i]),('total',tt[m,i])]:
                            valid=np.isfinite(raw);err=raw[valid]
                            if not len(err):continue
                            values=distributions(err);ix=np.argmax(abs(err));row=flags[m][valid][ix]
                            timing.append(dict(**key,stage=stage,feature=feature,matched=len(err),**dict(zip(['rms_s','median_abs_s','p95_s','p99_s','p999_s','worst_abs_s'],values)),rms_Ts=values[0]*fs/16,rms_bits=-np.log2(values[0]*fs/16) if values[0]>0 else np.inf,worst_case=sourcepaths[int(row[5])].stem,worst_off=int(row[3]),worst_seed=int(row[4])))
                        if pred and i in (0,2,4) and np.all(np.isfinite(dt[m,i])):
                            order={0:1,2:0,4:2}[i];scale=np.sqrt(float(pred['normalized_M'+str(2*order)]))
                            emp=dt[m,i]*fs/16*den[m,i]
                            predicted_t=scale/(abs(den[m,i])*fs/16)
                            models.append(dict(**key,feature=feature,records=n,normalized_observed_rms=rms(emp),normalized_predicted_rms=scale,ratio_db=db(rms(emp)/scale),predicted_timing_rms_s=rms(predicted_t),measured_timing_rms_s=rms(dt[m,i]),linear_relative_rms=rms(tt[m,i]-linear[m,i])/max(rms(tt[m,i]),1e-300),p99_to_rms=np.quantile(abs(emp),.99)/max(rms(emp),1e-300)))
                # Separately characterize the deliberately expanded seed set, once per case.
                for fid in np.unique(flags[~mult,5]):
                    sm=(flags[:,5]==fid)&(flags[:,3]==44)
                    for i in (0,2,4):
                        ok=sm&np.isfinite(tt[:,i])
                        if ok.any():spread.append(dict(rate=fs,bits=bits,design=name,view=view,case=sourcepaths[int(fid)].stem,off=44,feature=LABELS[i],seeds=int(sm.sum()),valid=int(ok.sum()),seed_mean=np.mean(tt[ok,i]),seed_sd=np.std(tt[ok,i]),seed_rms=rms(tt[ok,i]),seed_max=max(abs(tt[ok,i]))))
            print(fs,bits,len(wave),flush=True)
    for fs in (705600,768000):
        for b in (24,32):
            for which in ('historical','holdout','expanded'):
                for view in ('full','audio','source','interior-audio','interior-source','protected-audio','protected-source','lp40','lp55','lp120'):
                    for feature in ('peak','rise0','slope'):
                        rr=[r for r in models if (r['rate'],r['bits'],r['cohort'],r['view'],r['feature'])==(fs,b,which,view,feature)]
                        if len(rr)<3:continue
                        obs=[r['normalized_observed_rms'] for r in rr];src=[predicted[fs,b,r['design'],view] for r in rr]
                        ranks.append(dict(rate=fs,bits=b,cohort=which,view=view,feature=feature,banks=len(rr),**{'rho_M'+str(m):spearmanr(obs,[float(p['M'+str(m)]) for p in src]).statistic for m in (0,2,4)}))
    for file,data in [('waveform-summary.csv',wave),('timing-summary.csv',timing),('prediction-check.csv',models),('rank-correlations.csv',ranks),('seed-spread.csv',spread),('stimulus-summary.csv',bycase),('topology.csv',topologies)]:table(file,data)
if __name__=='__main__':main()
