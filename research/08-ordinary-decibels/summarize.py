from filters import *
from collections import Counter,defaultdict
import gzip
def main():
    with gzip.open(D/'transients.csv.gz','rt') as io:tr=list(csv.DictReader(io))
    metrics=['wave_rms','wave_peak','relative_rms','peak_amplitude_error','d1_relative','d2_relative','d3_relative','peak_s','zero_s','slope_s','rise_time_s','decay_time_s','fwhm_s','pair_separation_s']
    cohorts=defaultdict(list);statuses=Counter()
    for r in tr:
        vals=[abs(float(r[k])) for k in ('rise0_s','fall0_s') if r.get(k) and np.isfinite(float(r[k]))];r['zero_s']=max(vals,default=np.nan)
        b=float(r['band']);m=r['name'];sh=r['shape'];off=int(r['off'])
        groups=['all']
        if b<=14000:groups.append('through14k')
        if b<=18000:groups.append('through18k')
        if b<=20000:groups.append('through20k')
        if b in (14000,18000,20000,23500):groups.append('edge'+str(int(b)))
        if (sh,b) in ref.OLD and off in ref.OFF:groups.append('historical')
        if sh.startswith('hold'):groups.append('heldout')
        if b>23500:groups.append('near-nyquist')
        for g in groups:
            cohorts[m,g].append(r)
            for feat in ('peak','peak2','slope','rise0','fall0','rise50','fall50'):
                statuses[m,g,feat,r.get(feat+'_status') or 'absent-in-reference']+=1
    rows=[]
    for (m,g),rs in cohorts.items():
        for k in metrics:
            a=np.array([float(r.get(k) or 'nan') for r in rs]);ok=np.isfinite(a);ix=np.flatnonzero(ok)
            if not len(ix):continue
            v=abs(a[ok]);j=ix[v.argmax()];q=rs[j];ts=k.endswith('_s')
            rel=v.max()*(48000 if ts else 1)
            rows.append(dict(name=m,cohort=g,metric=k,cases=len(rs),valid=len(ix),median=np.median(v),p95=np.percentile(v,95),p99=np.percentile(v,99) if len(v)>=100 else '',worst=max(v),worst_db=db(rel),timing_bits=-np.log2(rel) if ts and rel else '',shape=q['shape'],band=q['band'],off=q['off']))
    save('transient-summary.csv',rows);save('feature-status.csv',[dict(name=m,cohort=g,feature=k,status=s,count=n) for (m,g,k,s),n in statuses.items()])
    # Recalculate each first-order prediction's discrepancy on the same features.
    lin=[]
    for (m,g),rs in cohorts.items():
        for feat,base in [('peak','peak'),('rise0','rise0')]:
            points=[(float(r[feat+'_s']),float(r[base+'_linear_s'])) for r in rs if r.get(feat+'_s') and r.get(base+'_linear_s') and r[feat+'_status'] in ('tracked','certified')]
            points=[(a,b) for a,b in points if np.isfinite(a+b) and abs(a)>1e-30]
            if points:
                a,b=np.array(points).T;lin.append(dict(name=m,cohort=g,feature=feat,count=len(a),median_relative_disagreement=np.median(abs((a-b)/a)),p95_relative_disagreement=np.percentile(abs((a-b)/a),95),max_absolute_s=max(abs(a-b))))
    save('perturbations.csv',lin)
    stds=read('verification.csv');fdata=read('frequency.csv');echo=read('echo.csv');pcm=read('analytical-pcm.csv')
    native=read('filters.csv');mus=read('music.csv');pm=read('music-pcm.csv')
    result=[];ag=[]
    for n in native:
        m=n['name'];r=dict(n);r['status']='actual software' if m in ('Standard','SoX') else 'independent representative'
        r['stored_stage_coefficients']={'sharp-K':402,'SoX':1242,'Standard':618*16}.get(m,int(n['active']))
        r['bank_bytes']=8*r['stored_stage_coefficients']
        r['execution']='outside-in FP64 folded kernel' if m=='Standard' else ('SoX CLI two-stage rate effect' if m=='SoX' else 'SciPy direct effective prototype')
        r['phase']='minimum' if m.endswith('-M') else 'linear'
        r['pass_edge_hz_48k']=48000*float(n['pb']);r['stop_edge_hz_48k']=48000*float(n['sb'])
        r['pass_edge_hz_44k1']=44100*float(n['pb']);r['stop_edge_hz_44k1']=44100*float(n['sb'])
        r['direct_products_mono_per_input']={'sharp-K':643,'SoX':1653,'Standard':9270}.get(m,int(n['active']))
        v=next(q for q in stds if q['name']==m and q['fs']=='48000')
        r['input_copy_count_512']=v['exact_original_count'];r['input_copy_peak_512']=v['original_peak']
        for band in ('own','common','20k'):
            b=next(q for q in fdata if q['name']==m and q['fs']=='48000' and q['band']==band)
            for k in ['pass_amp_error_db','ripple_pp_db','complex_db','image_max_db','edge_hz']:r[band+'_'+k]=b[k]
        for g in ['common','full']:
            b=next(q for q in echo if q['name']==m and q['band']==g and q['region']=='total' and q['stim']=='cheb140')
            for k in ('pre_db','post_db','energy'):r[g+'_'+k]=b[k]
        for b in [q for q in rows if q['name']==m and q['cohort']=='edge20000']:
            k=b['metric'];r['transient20k_'+k]=b['worst']
            if k.endswith('_s'):r[k+'_bits']=b['timing_bits'];r[k+'_dB']=b['worst_db']
        for bit in ('24','32'):
            b=next(q for q in pcm if q['name']==m and q['bits']==bit and q['reference']=='Standard' and q['cohort']=='historical')
            for k in ('n','different','percent','all_rms','max_abs'):r['analytical'+bit+'_'+k]=b[k]
        for mode in ('original','15k','20k'):
            v=[q for q in mus if q['name']==m and q['mode']==mode]
            energy=np.mean([float(q['rms'])**2 for q in v]);base=np.mean([float(q['rms'])**2/10**(float(q['relative_db'])/10) for q in v])
            b=dict(name=m,mode=mode,channels=len(v),rms_dbfs=db(np.sqrt(energy)),peak_dbfs=db(max(float(q['peak']) for q in v)),relative_db=db(np.sqrt(energy/base)),channel_min_db=min(float(q['relative_db']) for q in v),channel_max_db=max(float(q['relative_db']) for q in v))
            for bit in ('24','32'):
                parts=[q for q in pm if q['name']==m and q['mode']==mode and q['reference']=='Standard' and q['bits']==bit]
                total=sum(int(q['n']) for q in parts);b[bit+'_percent']=100*sum(int(q['different']) for q in parts)/total
                b[bit+'_rms_lsb']=np.sqrt(sum(int(q['n'])*float(q['all_rms'])**2 for q in parts)/total);b[bit+'_max_lsb']=max(int(q['max_abs']) for q in parts)
            ag.append(b)
            if mode=='original':r.update({'music_'+k:v for k,v in b.items() if k not in ('name','mode')})
        result.append(r)
    save('comparison.csv',result);save('music-summary.csv',ag)
if __name__=='__main__':main()
