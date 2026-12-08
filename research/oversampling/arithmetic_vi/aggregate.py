"""Archive typed case arrays; summarize matched cohorts and paired differences."""
from common_vi import *
import gzip,itertools
METRICS=['wave_rms','wave_peak','relative_rms','rt_wave_rms','rt_wave_peak','d1_relative','d2_relative','d3_relative','peak_s','zero_s','slope_s','rise_time_s','decay_time_s','fwhm_s','pair_separation_s','d0_image_fraction','d1_image_fraction','d2_image_fraction','rt_d0_image_fraction','rt_lag1','rt_spur_fraction']
def archive():
    for path in (TMP/'trials').glob('*/*/*.jsonl.gz'):
        dest=D/'cases'/path.relative_to(TMP/'trials').parent;dest.mkdir(parents=True,exist_ok=True)
        final=dest/(path.name.split('.')[0]+'.npz')
        rows=[json.loads(line) for line in gzip.open(path,'rt')]
        keys=set.union(*(set(r) for r in rows))
        arrays={k:np.array([r.get(k,np.nan) for r in rows]) for k in sorted(keys)}
        arrays['zero_s']=np.fmax(abs(arrays.get('rise0_s',np.nan)),abs(arrays.get('fall0_s',np.nan)))*np.ones(len(rows))
        np.savez_compressed(final,**arrays)
def records(cohort,p):
    keys=['method','shape','hz','off','f','eligible','samples','code_diff_dot',*METRICS]
    chunks={key:[] for key in keys}
    for path in sorted((D/'cases'/cohort/p).glob('*.npz')):
        with np.load(path) as data:
            for key in keys:chunks[key].append(data[key] if key in data else np.full(len(data['f']),np.nan))
    return {key:np.concatenate(v) for key,v in chunks.items()}
def compute():
    stats=[];paired=[];dot=[]
    for p in PROFILES:
        source={c:records(c,p) for c in ('corpus','edge','hold','screen') if (D/'cases'/c/p).exists()}
        # Archive-comparable window: exactly the seven historical signals plus eight exact-edge shifts.
        from trials import OLD,OFF
        a=source['corpus'];sel=np.zeros(len(a['f']),bool)
        for sh,b in OLD:sel|=(a['shape']==sh)&(a['hz']==b)&np.isin(a['off'],OFF)
        b=source['edge'];which=b['shape']=='exact-edge'
        source['historical']={k:np.concatenate([v[sel],b[k][which]]) for k,v in a.items()}
        for cohort,r in source.items():
            for f,eligible in itertools.product(np.unique(r['f']),(True,False)):
                mask=(r['f']==f)&(r['eligible']==eligible)
                if not any(mask):continue
                base=mask&(r['method']=='outside')
                for m in np.unique(r['method'][mask]):
                    take=mask&(r['method']==m);info=dict(profile=p,cohort=cohort,f=int(f),inband=int(eligible),method=m)
                    assert all(np.array_equal(r[key][base],r[key][take]) for key in ('hz','shape','off'))
                    dot.append(dict(**info,samples=int(sum(r['samples'][take])),different=int(sum(r['code_diff_dot'][take]))))
                    for metric in METRICS:
                        v=abs(r[metric][take]);valid=np.isfinite(v)
                        if not valid.any():
                            stats.append(dict(**info,metric=metric,count=0,missing=len(v)));continue
                        q=v[valid];idx=np.flatnonzero(take)[np.nanargmax(v)]
                        row=dict(**info,metric=metric,count=len(q),missing=len(v)-len(q),median=np.median(q),p95=np.quantile(q,.95),p99=np.quantile(q,.99) if len(q)>=100 else np.nan,worst=max(q),shape=r['shape'][idx],hz=r['hz'][idx],off=r['off'][idx])
                        if metric.endswith('_s') and row['worst']:
                            frac=row['worst']*48000
                            row.update(worst_as=row['worst']*1e18,worst_zs=row['worst']*1e21,normalized=frac,worst_db=db(frac),bits=-math.log2(frac))
                        stats.append(row)
                        b=abs(r[metric][base]);valid&=np.isfinite(b)
                        x=v[valid];y=b[valid]
                        if not len(y):continue
                        tol=3e-28 if metric.endswith('_s') else 0.
                        improve=x<y-tol;regress=x>y+tol
                        good=(x>tol)&(y>tol)
                        ratio=20*np.log10(x[good]/y[good])
                        paired.append(dict(**info,metric=metric,pairs=len(y),improved=int(sum(improve)),regressed=int(sum(regress)),tied=int(len(y)-sum(improve)-sum(regress)),ratio_count=len(ratio),ratio_db_p05=np.quantile(ratio,.05) if len(ratio) else np.nan,ratio_db_median=np.median(ratio) if len(ratio) else np.nan,ratio_db_p95=np.quantile(ratio,.95) if len(ratio) else np.nan))
    save('summary.csv',stats);save('paired.csv',paired);save('rounded-dot-agreement.csv',dot)
if __name__=='__main__':archive();compute()
