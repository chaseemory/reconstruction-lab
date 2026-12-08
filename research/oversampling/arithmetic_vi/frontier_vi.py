"""M1 cost classes, accuracy frontiers, consolidated metrics and integer-code controls."""
from common_vi import *
import shutil,gzip
def read(n):return list(csv.DictReader((D/(n+'.csv')).open()))
def get(r,**params):return [v for v in r if all(str(v[k])==str(u) for k,u in params.items())]
def hardware():
    root=D/'hardware';root.mkdir(exist_ok=True)
    rows=[]
    for group,source in [('main',TMP/'hardware/m1'),('orders',TMP/'orders/hardware/m1')]:
        for p in source.glob('*.json'):
            r=json.loads(p.read_text());r['group']=group;shutil.copy2(p,root/(group+'-'+p.name))
            q=p.with_suffix('.bin.gz')
            if q.exists():shutil.copy2(q,root/(group+'-'+q.name))
            rows.append(r)
    if not rows:
        for p in sorted(root.glob('*.json')):
            r=json.loads(p.read_text());r['group']=p.name.split('-',1)[0];rows.append(r)
    cost={};hw=[]
    for gr in ('main','orders'):
        group=get(rows,group=gr,mode='screen')
        if not group:continue
        base=get(group,method='outside')
        for m in sorted({v['method'] for v in group}):
            v=get(group,method=m);median=lambda key:np.median([r[key] for r in v])
            ratio=median('cpu')/np.median([r['cpu'] for r in base])
            hw.append(dict(group=gr,method=m,relative_cpu=ratio,unpaced_cpu=median('cpu'),kernel_median_us=median('work_p50_us'),instructions_frame=median('instructions_per_frame'),cycles_frame=median('cycles_per_frame'),cpu_min=min(r['cpu'] for r in v),cpu_max=max(r['cpu'] for r in v)))
            if gr=='main' or m!='outside':cost[m]=ratio
    save('cost.csv',hw)
    timed=[]
    for m in sorted({r['method'] for r in get(rows,mode='paced')}):
        rr=get(rows,method=m,mode='paced')
        traces=np.concatenate([np.frombuffer(gzip.decompress((root/f"main-paced-{m}-{r['rep']}.bin.gz").read_bytes()),'<f8') for r in rr])
        timed.append(dict(method=m,seconds=sum(r['blocks']*r['block']/48000 for r in rr),mean_cpu=np.mean([r['cpu'] for r in rr]),min_cpu=min(r['cpu'] for r in rr),max_cpu=max(r['cpu'] for r in rr),p99_us=np.quantile(traces,.99,method='inverted_cdf'),p999_us=np.quantile(traces,.999,method='inverted_cdf'),max_us=max(traces),misses=sum(r['misses'] for r in rr),blocks=len(traces)))
    if timed:save('paced.csv',timed)
    return cost,hw,timed
def main():
    cost,hw,timed=hardware()
    s=read('summary');training=get(s,profile='Standard',cohort='screen',f=16,inband=1)
    fields=['wave_rms','wave_peak','rt_wave_rms','d1_relative','d2_relative','peak_s','zero_s','slope_s']
    extra=read('chronological')
    for m in ('chronological','antichronological','blocktree'):
        v=get(extra,method=m)
        for k in fields:
            if k=='zero_s':values=[max(abs(float(a['fall0_s'])),abs(float(a['rise0_s']))) for a in v]
            else:values=[abs(float(a[{'wave_rms':'wave_rms','rt_wave_rms':'runtime_rms'}.get(k,k)])) for a in v]
            training.append(dict(method=m,metric=k,worst=max(values),median=np.median(values)))
    allrows=[];caps=[]
    ref=next(r for r in hw if r['method']=='outside' and r['group']=='main')
    floor={r['method'] for r in hw if r['cpu_min']<=ref['cpu_max'] and r['cpu_max']>=ref['cpu_min']}
    for k in fields:
        for stat in ('worst','median'):
            v=[r for r in training if r['metric']==k and r['method'] in cost]
            for r in v:
                c=cost[r['method']];z=float(r[stat])
                dominated=any(cost[a['method']]<=c and float(a[stat])<=z and (cost[a['method']]<c or float(a[stat])<z) for a in v)
                allrows.append(dict(metric=k,stat=stat,method=r['method'],relative_cost=c,value=z,normalized_db=db(z*(48000 if k.endswith('_s') else 1)),bits=-math.log2(z*48000) if k.endswith('_s') and z>0 else '',pareto=int(not dominated)))
            for label,limit in [('overlap',None),('10%',1.1),('25%',1.25),('50%',1.5),('unrestricted',np.inf)]:
                feasible=[r for r in v if (r['method'] in floor if limit is None else cost[r['method']]<=limit)]
                best=min(feasible,key=lambda a:float(a[stat]))
                caps.append(dict(metric=k,stat=stat,budget=label,method=best['method'],value=best[stat],cost=cost[best['method']]))
    save('pareto.csv',allrows);save('cost-classes.csv',caps)
    dith=read('dither');codes=[]
    for bits in (24,32):
        for m in ('wing1','tail1','tail4','tail12','full','rounded-dot','ideal-output'):
            rr=get(dith,method=m,bits=bits);n=sum(int(v['samples']) for v in rr);neg=sum(int(v['negative']) for v in rr);pos=sum(int(v['positive']) for v in rr)
            codes.append(dict(bits=bits,method=m,paired=n,negative=neg,positive=pos,zero=n-neg-pos,different=neg+pos,fraction=(neg+pos)/n,max_code=int(bool(neg+pos)),rms_FS=np.sqrt((neg+pos)/n)*2**(1-bits),peak_FS=int(bool(neg+pos))*2**(1-bits)))
    save('codes-summary.csv',codes)
    baseline=read('baseline-exact');bounds=read('baseline-bounds');echo=get(read('baseline-echo'),projection='own',stimulus='cheb140',region='all')
    consolidated=[]
    for m in ('outside','tail4','full','rounded-dot','ideal-output'):
        hist=get(s,cohort='historical',profile='Standard',inband=1,f=16,method=m);v={r['metric']:r for r in hist}
        row=dict(method=m,cases=v['wave_rms']['count'],pass_db=max(float(r['pass_db']) for r in bounds),stop_db=max(float(r['stop_db']) for r in bounds),echo_db=max(max(float(r['pre_db']),float(r['post_db'])) for r in echo))
        for stage in ('finite','effective_coefficient'):row[stage+'_exact_edge_rms']=float(get(baseline,stage=stage)[0]['replay_rms'])
        for k in ('wave_rms','wave_peak','relative_rms','rt_wave_rms','rt_wave_peak','d1_relative','d2_relative','peak_s','zero_s','slope_s','rise_time_s','decay_time_s','fwhm_s','pair_separation_s'):
            row[k]=float(v[k]['worst'])
            if k.endswith('_s'):row[k+'_db']=v[k]['worst_db'];row[k+'_bits']=v[k]['bits']
        row.update(mac_relative_cost=cost.get(m,''),mac_paced_cpu=next((r['mean_cpu'] for r in timed if r['method']==m),''),pi4_cpu_prior=.5175198223333333 if m=='outside' else '',pi4_cpu_new='')
        for b in (24,32):row[f'differing_{b}']=next((v['different'] for v in codes if v['method']==m and v['bits']==b),0)
        if m=='ideal-output':
            for k in ('pass_db','stop_db','echo_db','finite_exact_edge_rms','effective_coefficient_exact_edge_rms','rt_wave_rms','rt_wave_peak'):row[k]=''
        consolidated.append(row)
    save('comparison.csv',consolidated)
if __name__=='__main__':main()
