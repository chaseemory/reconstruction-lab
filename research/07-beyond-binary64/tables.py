"""Aggregate archived measurements. Preserve per-case data and each metric's valid count."""
from common7 import *
from collections import defaultdict
import itertools
from finalists import CASES
from edge_precision import minimums
FIELDS=['wave_rms','wave_peak','relative_rms','d1_relative','d2_relative','d3_relative','peak_s','zero_s','slope_s','rise_time_s','decay_time_s','fwhm_s','pair_separation_s']
def read(p):
    with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as io:return list(csv.DictReader(io))
def groups(rows,keys):
    out=defaultdict(list)
    for r in rows:out[tuple(r[k] for k in keys)].append(r)
    return out
def val(r,k):
    if k=='zero_s':
        vals=[abs(float(r.get(a) or 'nan')) for a in ('rise0_s','fall0_s')]
        return max((v for v in vals if np.isfinite(v)),default=np.nan)
    return abs(float(r.get(k) or 'nan'))
def stats(rs,k):
    x=[val(r,k) for r in rs];i=[j for j,v in enumerate(x) if math.isfinite(v)]
    if not i:return {}
    ix=max(i,key=lambda j:x[j]);q=np.array([x[j] for j in i]);z=x[ix]
    return dict(count=len(i),worst=z,median=np.median(q),p95=np.quantile(q,.95),p99=np.quantile(q,.99) if len(q)>=100 else '',worst_db=db(z*(48000 if k.endswith('_s') else 1)),worst_shape=rs[ix].get('shape'),worst_band=rs[ix].get('hz'),worst_offset=rs[ix].get('off',rs[ix].get('shift256')))
def archive(pattern,name):
    paths=sorted(T.glob(pattern));headers=[]
    for p in paths:
        with gzip.open(p,'rt') as io:headers+=csv.DictReader(io).fieldnames
    keys=list(dict.fromkeys(headers))
    with gzip.open(D/name,'wt') as io:
        wr=csv.DictWriter(io,keys,lineterminator='\n');wr.writeheader()
        for p in paths:wr.writerows(read(p))
def main():
    for prefix in ('fir','corpus','precision'):archive(prefix+'-*.csv.gz',prefix+'-cases.csv.gz')
    reps=read(D/'precision-cases.csv.gz');curves=[]
    for (form,n,co),rs in groups([dict(r,co='shallow' if r['shape']=='hold3' else 'historical') for r in reps],['format','bits','co']).items():
        for metric in FIELDS:
            z=stats(rs,metric)
            if z:curves.append(dict(kind=form,bits=n,cohort=co,metric=metric,**z))
    save('precision-curves.csv',curves)
    threshold=[]
    erows=[r for p in D.glob('edge-precision-*.csv') for r in read(p)]
    for row in minimums():
        rs=[r for r in erows if r['fmt']==row['fmt'] and r['bits']==str(row['bits'])];v=stats(rs,row['metric'])
        threshold.append(dict(**row,exact_edge_worst_db=v.get('worst_db'),verified_141=bool(v and v['worst_db']<=-row['target'])))
    save('precision-thresholds.csv',threshold)
    allfir=read(D/'fir-cases.csv.gz');series=[];comparison=[]
    costs=read(D/'qualified-cost.csv') if (D/'qualified-cost.csv').exists() else []
    finals=read(D/'final-cost.csv') if (D/'final-cost.csv').exists() else []
    pace=read(D/'qualified-stream.csv') if (D/'qualified-stream.csv').exists() else []
    base_cost=np.median([float(r['occupancy']) for r in costs if r['method']=='outside']) if costs else np.nan
    cert=read(D/'effective-certificates.csv');echo=read(D/'broadband.csv');dith=read(D/'dither-summary.csv')
    for name,k,b in CASES:
        rs=[r for r in allfir if r['method']==name and r['k']==str(k) and r['f']=='16' and (r['shape'],float(r['hz'])) in OLD]
        edge=read(D/f'edge-{name}-{k}.csv')
        grp={key[0]:values for key,values in groups(rs+edge,['stage']).items()}
        total=grp['total'];assert len(total)==141,(name,k,len(total))
        metric={}
        for key in FIELDS:
            sk=stats(total,key)
            metric[key]=sk['worst'];series.append(dict(method=name,k=k,metric=key,**sk))
            if key.endswith('_s'):
                metric[key+'_db']=sk['worst_db'];metric[key+'_bits']=-math.log2(sk['worst']*48000)
        pr=[r for r in cert if r['method']==name and r['k']==str(k)];ec=[r for r in echo if r['method']==name and r['k']==str(k) and r['region']=='pass']
        mode={'double-double':'dd','ddv':'ddv'}.get(name,'fastB'+name[1:])
        if 'x' in name:mode='mix'+name[1:]
        cr=[r for r in finals if r['method']==mode and r['k']==str(k)]
        if not cr:cr=[r for r in costs if r['method']==mode and r['k']==str(k)]
        if not cr:cr=[r for r in read(D/'throughput.csv') if r['method']==mode and r['k']==str(k)]
        cpu=np.median([float(r['occupancy']) for r in cr]) if cr else np.nan
        col={'q72-1490':'q72-400','q80-1682':'q80-450','q96-2256':'q96-600'}.get(f'{name}-{k}',name)
        dc={int(r['bits']):r for r in dith if r['cohort']=='0' and r['method']==col}
        ps=[r for r in pace if r['method']==mode and r['k']==str(k)]
        denom=np.median([float(r['occupancy']) for r in (finals if cr and cr[0] in finals else costs) if r['method']=='outside'])
        xf,cf,of,_=__import__('experiments').CONFIG[name]
        comparison.append(dict(input_format=str(xf),coefficient_format=str(cf),output_format=str(of),method=name,k=k,taps=k*16+1,beta=b,pass_fraction=.9809,input_coeff_output=name,
            pass_bound_db=max(float(r['pass_bound']) for r in pr),stop_bound_db=max(float(r['stop_bound']) for r in pr),echo_db=max(max(float(r['pre_db']),float(r['post_db'])) for r in ec),
            finite_rms_133=stats(grp['finite'],'wave_rms')['worst'],coeff_rms_133=stats(grp['packed_coeff'],'wave_rms')['worst'],
            deviation_from_rn_dot_rms=stats(grp['arith_vs_rn_dot'],'wave_rms')['worst'],round_exact_dot_rms=stats(grp['round_exact_dot'],'wave_rms')['worst'],**metric,
            differing_24=dc.get(24,{}).get('different',''),differing_32=dc.get(32,{}).get('different',''),
            warm_occupancy=cpu,relative_cost=cpu/denom if costs else '',coefficient_bytes=cr[0]['coef_bytes'] if cr else '',history_bytes=cr[0]['history_bytes'] if cr else '',workspace_bytes=cr[0]['matrix_workspace_bytes'] if cr else '',
            tested_blocks=' '.join(r['block'] for r in ps),deadline_misses=' '.join(r['misses'] for r in ps)))
    save('comparison.csv',comparison);save('feature-summary.csv',series)
    cross=[]
    for (name,k),rs in groups([r for r in allfir if r['f']=='16' and r['off'] in ('44','160') and (r['shape'],float(r['hz'])) in [('edge-rich',23500),('background',5000)]],['method','k']).items():
        g=groups(rs,['stage']);get=lambda key:stats(g.get((key,),[]),'wave_rms').get('worst',np.nan)
        cross.append(dict(method=name,k=int(k),beta=rs[0]['beta'],cases=len(g.get(('total',),[])),finite=get('finite'),coefficient=get('packed_coeff'),input=get('input'),arithmetic_vs_rn=get('arith_vs_rn_dot'),output_rounding=get('round_exact_dot'),total=get('total'),post_fp64=get('post_fp64'),source=get('source'),vs_actual_source=get('relative_to_source')))
    save('crossover.csv',cross)
    deep=[]
    subset=[r for r in allfir if r['stage']=='total' and r['off'] in ('44','160') and int(r['k']) in (2566,2794,3026) and r['f']=='16' and (r['shape'],float(r['hz'])) in OLD]
    for (method,k),rows in groups(subset,['method','k']).items():
        assert len(rows)==14
        for metric in FIELDS:
            deep.append(dict(method=method,k=k,cohort=14,metric=metric,**stats(rows,metric)))
    save('deep-summary.csv',deep)
if __name__=='__main__':main()
