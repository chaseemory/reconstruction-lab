"""Consolidate coefficient certificates, signal results and native release-to-finish traces."""
from shared import HERE,load,write
from trace_stats import collect
from conditions import ELIGIBLE
from collections import defaultdict
import gzip,json
import numpy as np

def magnitude(rows,field):
    vals=[abs(float(r[field])) for r in rows if field in r and np.isfinite(float(r[field]))]
    return max(vals,default=float('nan'))

def designs():
    out=[]
    for path in sorted((HERE/'designs').glob('*/cert.csv')):
        label=int(path.parent.name);nominal=load(path);usable=load(path.parent/'usable.csv')
        k=int(nominal[0]['k']);edge=int(usable[0]['edge_label'])/10000
        out.append(dict(label=label,nominal=label/10000,edge=edge,k=k,beta=nominal[0]['beta'],
                        **{'taps_'+str(f):f*k+1 for f in (2,4,8,16)},
                        nominal_pass_db=max(float(r['pass_db']) for r in nominal),nominal_stop_db=max(float(r['stop_db']) for r in nominal),
                        pass_db=max(float(r['pass_db']) for r in usable),stop_db=max(float(r['stop_db']) for r in usable),
                        pass_Hz_44100=22050*edge,stop_Hz_44100=44100-22050*edge,pass_Hz_48000=24000*edge,
                        stop_Hz_48000=48000-24000*edge,delay_ms_48000=k/96,products_stereo_frame=15*k,
                        compact_bytes=60*k,lane_bytes=64*k,history_bytes=16*k))
    write('recipes.csv',out)
    return out

def numeric():
    result=[];cases=[]
    for d in sorted((HERE/'validation').glob('*')):
        if not (d/'attribution.csv').exists() or not (d/'exact-attribution.csv').exists():continue
        label=int(d.name);at=defaultdict(dict)
        for r in load(d/'attribution.csv'):
            if r['within_own']=='1':
                at[int(r['factor']),r['shape'],r['band_hz']][r['stage']]=float(r['rms'])
        for r in load(d/'exact-attribution.csv'):
            if r['recipe']=='candidate':
                at[int(r['factor']),'exact edge',r['edge_fraction']][r['stage']]=float(r['rms'])
        for (f,name,band),v in at.items():
            cases.append(dict(label=label,factor=f,stimulus=name,band=band,**v,finite_to_effective=v['finite']/v['effective_coefficient'],finite_to_arithmetic=v['finite']/v['arithmetic']))
        ts=[r for r in load(d/'transients.csv') if r['factor']=='16' and r['within_own']=='1']
        edge=[r for r in load(d/'exact-edge.csv') if r['factor']=='16']
        e=[r for r in edge if r['recipe']=='candidate'];ref=[r for r in edge if r['recipe']=='canonical']
        echo=[r for r in load(d/'echo.csv') if r['stimulus']=='cheb140' and r['region']=='all']
        own=[r for r in echo if r['projection']=='own'];eo=next(r for r in own if r['factor']=='16')
        a=at[16,'exact edge',e[0]['edge_fraction']]
        dt=load(d/'dither.csv');dt=[r for r in dt if r['within_own']=='1']
        result.append(dict(label=label,edge_fraction=e[0]['edge_fraction'],ordinary_cases16=len(ts),
                           waveform_rms_worst16=magnitude(ts,'rms'),waveform_peak_worst16=magnitude(ts,'peak'),
                           exact_rms_median16=np.median([float(r['rms']) for r in e]),
                           canonical_exact_rms_median16=np.median([float(r['rms']) for r in ref]),
                           exact_peak_worst16=magnitude(e,'peak'),finite_edge_rms16=a['finite'],effective_edge_rms16=a['effective_coefficient'],
                           arithmetic_edge_rms16=a['arithmetic'],raw_edge_rms16=a['coefficient'],pack_edge_rms16=a['packing'],
                           pre_all_factors_worst_db=max(float(r['pre_db']) for r in own),post_all_factors_worst_db=max(float(r['post_db']) for r in own),
                           projected_energy16=float(eo['energy']),
                           full_pre_db16=next(r['pre_db'] for r in echo if r['projection']=='full' and r['factor']=='16'),
                           paired_24_codes=sum(int(r['samples']) for r in dt),different_24_vs_canonical=sum(int(r['different_vs_base']) for r in dt),
                           **{'worst_'+key:magnitude(ts+e,key) for key in ('peak_s','rise0_s','rise_time_s','decay_time_s','fwhm_s','pair_separation_s','slope_s','max_rising_slope_error_per_s','peak_amplitude_error')},
                           worst_zero_s=max(magnitude(ts+e,'rise0_s'),magnitude(ts+e,'fall0_s')),
                           worst_ordinary_derivative16=magnitude(ts,'derivative')))
    write('numerical.csv',result);write('stage-comparison.csv',cases)
    return result

def hardware():
    rows=collect(); groups=defaultdict(list)
    for row in rows:groups[row['label'],row['block']].append(row)
    result=[]
    for (label,block),group in sorted(groups.items()):
        long=[r for r in group if r['blocks']*block/48000>=90]
        eligible=[r for r in group if r['condition'] in ELIGIBLE]
        for scope,chosen in [('all',group),('long',long),('eligible',eligible),
                             ('eligible-long',[r for r in long if r['condition'] in ELIGIBLE])]:
            if not chosen:continue
            signals=[]
            for r in chosen:
                p=HERE/'results'/r['cohort']/f"{label}-r{r['rep']}.bin.gz"
                signals.append(np.frombuffer(gzip.decompress(p.read_bytes()),'<i8').reshape(-1,2))
            data=np.concatenate(signals);finish=data[:,1];worst=int(np.argmax(finish))
            qt=np.percentile(finish,[99,99.9,100],method='inverted_cdf')/1000
            result.append(dict(label=label,block=block,scope=scope,reps=len(chosen),seconds=len(data)*block/48000,
                               blocks=len(data),cpu_avg=np.average([r['cpu'] for r in chosen],weights=[r['blocks'] for r in chosen]),
                               cpu_max=max(r['cpu'] for r in chosen),p99_us=qt[0],p999_us=qt[1],max_us=qt[2],
                               worst_rep_p999_us=max(r['finish_99.9'] for r in chosen),
                               misses=sum(r['misses'] for r in chosen),worst_wake_us=data[worst,0]/1000,
                               worst_work_us=(data[worst,1]-data[worst,0])/1000))
    write('streaming.csv',result)
    return result
if __name__=='__main__':designs();numeric();hardware()
