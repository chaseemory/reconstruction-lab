"""Paired feature populations, stage attribution and empirical moment predictions."""
from base import *
from collections import defaultdict
from archive import read_case
from fixtures import jobs,is_history,protected_case
from observe import LABELS
from scipy.stats import spearmanr
NEW=[r['name'] for r in all_banks() if r['fs']==768000]
def historical(group,stem):
    p=X/('cases' if group=='full' else 'protected')/(stem+'.npz')
    if p.exists():
        with np.load(p) as z:return {k:z[k] for k in ('keys','timing','wave','names','views')}
    return read_case(X/'records'/('cases' if group=='full' else 'protected')/(stem+'.zst'))
def lookup(d):
    return {(int(o),int(b),str(d['names'][name]),int(seed),int(v)):i for i,(o,b,name,seed,v) in enumerate(d['keys']) if seed in (0,11,97,541)}
def main():
    probs=rows('measured-response.csv');pred={(int(r['fs']),int(r['bits']),r['name']):r for r in probs}
    scale={(int(r['bits']),int(r['derivative'])):float(r['reference_scale']) for r in csv.DictReader((X/'resolution.csv').open())}
    groups=defaultdict(list);waves=defaultdict(list);comparisons=[];tails=[];powers=[];rates=[];statusrows=[]
    for fs in RATES:
        for (sh,b),oset in jobs().items():
            stem=f'{sh}-{b}-{fs}'
            for g in ('full','protected'):
                paths=list((D/'observations'/g).glob('*/*/'+stem+'.npz'))
                if not paths:continue
                old=historical(g,stem);oi=lookup(old);views=old['views'];mapnew={};new=[]
                for p in sorted(paths):
                    with np.load(p) as z:d={k:z[k] for k in ('keys','timing','wave','names','views')}
                    assert np.array_equal(views,d['views'])
                    mapnew.update({k:(len(new),j) for k,j in lookup(d).items()});new.append(d)
                for cohort in ('historical','holdout','extension'):
                    offsets=sorted(o for o in oset if (g=='full' or protected_case(sh,b,o)) and (('historical' if is_history(sh,b,o) else 'holdout' if sh.startswith('hold') else 'extension')==cohort))
                    if not offsets:continue
                    names=(list(old['names'])+NEW) if cohort!='extension' else ['standard','nearest','flat','retune360','feather','moderate']
                    for bits in (24,32):
                        for vi,view in enumerate(views):
                            tc=[];wc=[];coords=[(o,se) for o in offsets for se in (11,97,541)]
                            for name in names:
                                indices=[(o,bits,name,(0 if name in ('standard','nearest') else se),vi) for o,se in coords]
                                if name in NEW:
                                    a=[mapnew[k] for k in indices]
                                    tc.append(np.stack([new[d]['timing'][i] for d,i in a]));wc.append(np.stack([new[d]['wave'][i] for d,i in a]))
                                else:
                                    ix=[oi[k] for k in indices];tc.append(old['timing'][ix]);wc.append(old['wave'][ix])
                            ts=np.array(tc);allok=np.all(ts[:,:,:,5]==0,axis=0)
                            for i,name in enumerate(names):
                                key=(fs,bits,cohort,view,str(name));w=wc[i]
                                waves[key].append(w[:,:,[0,2,7,8,9,10,11,12,13]])
                                for j,ftr in enumerate(LABELS):
                                    t=ts[i,:,j];di=ts[0,:,j,0];delta=t[:,0]-di;lin=t[:,1]-ts[0,:,j,1]
                                    groups[key+(ftr,)].append(np.stack([t[:,0],delta,t[:,2],lin,t[:,5],allok[:,j]],1))
        # Reduce each rate before processing the next.
        for key,ls in waves.items():
            fs,bits,cohort,view,name=key;w=np.concatenate(ls);meta=dict(fs=fs,bits=bits,cohort=cohort,view=view,name=name)
            for idx,stage in enumerate(('quant','total')):
                v=w[:,idx];powers.append(dict(**meta,stage=stage,records=len(v),rms_dbfs=float(db(np.mean(v[:,0]**2))),peak=max(v[:,1]),M0=v[:,2].mean(),M2=v[:,3].mean(),M4=v[:,4].mean(),pre_peak=max(v[:,5]),post_peak=max(v[:,6]),pre_energy=v[:,7].mean(),post_energy=v[:,8].mean()))
        for key,ls in groups.items():
            fs,bits,cohort,view,name,feat=key;v=np.concatenate(ls);meta=dict(fs=fs,bits=bits,cohort=cohort,view=view,name=name,feature=feat)
            statusrows.append(dict(**meta,**{s:int(np.sum(v[:,4]==i)) for i,s in enumerate(('matched','missing','multiple','no_reference','unresolved','wrong_orientation'))}))
            for pop,ok in [('individual',np.isfinite(v[:,0])),('common',v[:,5].astype(bool))]:
                if not ok.any():continue
                for stage,j in [('total',0),('quant',1)]:
                    val=v[ok,j];val=val[np.isfinite(val)]
                    if not len(val):continue
                    r=np.sqrt(np.mean(val**2));a=abs(val)
                    tails.append(dict(**meta,population=pop,stage=stage,requested=len(v),valid=len(val),mean_s=val.mean(),rms_s=r,rms_input_periods=r*fs/16,
                        median_s=np.median(a),p95_s=np.quantile(a,.95),p99_s=np.quantile(a,.99) if len(a)>=100 else '',p999_s=np.quantile(a,.999) if len(a)>=1000 else '',worst_s=max(a)))
            if feat not in ('peak','rise0','slope') or (fs,bits,name) not in pred:continue
            ok=np.isfinite(v[:,1])&v[:,5].astype(bool)
            if not ok.any():continue
            j={'rise0':0,'peak':1,'slope':2}[feat];der=v[ok,2];v=v[ok];r=pred[fs,bits,name]
            normobs=np.sqrt(np.mean((v[:,1]*der*fs/16)**2));linear=np.sqrt(np.mean((v[:,1]-v[:,3])**2))
            f,m=grid(fs,64);G=abs(transfer(view,f,fs))**2;W=objective(f,fs)[j]
            if view in ('audio','source'):
                numerator=r[view]; # use direct spectrum for literal and guard, stationary prediction only
            # downstream ratios are referenced to their filtered flat moments
            if view=='full':J=float(r['J'+str(j*2)])
            elif view in ('protected-audio','protected-source','lp40','lp55','lp120'):J=float(r[view+'_J'+str(2*j)])
            else:
                st=bank_for(fs,bits,name);q=abs(response(st,f,fs))**2;J=(m*W*G)@q/((m*W)@G)
            normpred=np.sqrt(J*((m*W)@G)/(2*j+1))*2.**(-bits)*(16*np.pi)**j
            trms=np.sqrt(np.mean(v[:,1]**2));stationary_t=normpred*16/fs*np.sqrt(np.mean(1/der**2))
            comparisons.append(dict(**meta,matched=len(v),observed_normalized=normobs,predicted_normalized=normpred,model_ratio_db=float(db((normobs/normpred)**2)),
                 measured_s=trms,predicted_s=stationary_t,linear_discrepancy_fraction=linear/trms if trms else '',resolution=('below calibrated scale' if 'protected' in view and normobs<scale[bits,j] else 'resolved scale' if 'protected' in view else 'finite record')))
        groups.clear();waves.clear()
    write('waveform.csv',powers);write('timing.csv',tails);write('correspondence.csv',statusrows);write('moment-predictions.csv',comparisons)
    for fs in RATES:
        for bits in (24,32):
            for feat in ('peak','rise0','slope'):
                for view in ('full','protected-audio','protected-source','lp40','lp55','lp120'):
                    for cohort in ('historical','holdout'):
                        rr=[r for r in comparisons if (r['fs'],r['bits'],r['feature'],r['view'],r['cohort'])==(fs,bits,feat,view,cohort) and r['name'] in NEW]
                        if len(rr)>2:rates.append(dict(fs=fs,bits=bits,view=view,cohort=cohort,feature=feat,banks=len(rr),spearman=spearmanr([r['predicted_s'] for r in rr],[r['measured_s'] for r in rr]).statistic))
    write('unseen-ranks.csv',rates)
from functools import lru_cache
@lru_cache(None)
def bank_for(fs,b,name):
    from verify_xi import imported
    return next(s for n,s,*_ in imported(fs,b) if n==name)
if __name__=='__main__':main()
