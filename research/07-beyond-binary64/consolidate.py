from tables import *
from experiments import CONFIG
from hardware7 import spec
def main():
    comp=read(D/'comparison.csv');arch=[]
    with (R/'06-why-accurate-samples-can-shift-a-transient/comparison.csv').open() as io:old=list(csv.DictReader(io))
    oldsum=read(R/'06-why-accurate-samples-can-shift-a-transient/summary.csv')
    last=read(D/'final-cost.csv');cost=read(D/'qualified-cost.csv')
    counts=read(D/'dither-summary.csv');buff=read(D/'buffered-stream.csv') if (D/'buffered-stream.csv').exists() else []
    def times(r):
        for m in ['peak','zero','slope']:
            z=float(r[m+'_s'])
            r[m+'_as']=z*1e18;r[m+'_zs']=z*1e21;r[m+'_ys']=z*1e24;r[m+'_rs']=z*1e27
    for r in old:
        name=r['method'];code={'rounded-dot':'rn-f64-dot','ideal-output':'rn-f64-signal'}.get(name,name)
        a=dict(method=name,cohort=141,k=1236,beta=36.90625,taps=19777,pass_fraction=.9809,input_format='binary64',coefficient_format='binary64 packed',output_format='binary64',product='FP64 FMA' if name in ('outside','tail4','full') else 'offline',accumulator=name,
               pass_bound_db=r['pass_db'],stop_bound_db=r['stop_db'],echo_db=r['echo_db'],finite_exact_edge=r['finite_exact_edge_rms'],coeff_exact_edge=r['effective_coefficient_exact_edge_rms'],total_runtime_including_output_rms=r['rt_wave_rms'])
        if name=='ideal-output':a.update(input_format='analytical',coefficient_format='',k='',taps='',pass_fraction='',beta='',pass_bound_db='',stop_bound_db='',echo_db='',finite_exact_edge='',coeff_exact_edge='',accumulator='direct rounding of analytical waveform',product='')
        for m in FIELDS:
            if m=='d3_relative':a[m]=next(z['worst'] for z in oldsum if z['profile']=='Standard' and z['cohort']=='historical' and z['inband']=='1' and z['f']=='16' and z['method']==name and z['metric']==m)
            else:a[m]=r[m]
            if m.endswith('_s'):
                for unit in ('db','bits'):a[m+'_'+unit]=r[m+'_'+unit]
        for bit in (24,32):
            a['differing_'+str(bit)]=next((c['different'] for c in counts if c['cohort']=='0' and c['bits']==str(bit) and c['method']==code),0)
        hr=[v for v in last if v['method']==name] or [v for v in cost if v['method']==name]
        if hr:
            base=last if hr[0] in last else cost
            cpu=np.median([float(v['occupancy']) for v in hr]);a.update(warm_occupancy=cpu,relative_cost=cpu/np.median([float(v['occupancy']) for v in base if v['method']=='outside']),coefficient_bytes=hr[0]['coef_bytes'],history_bytes=hr[0]['history_bytes'])
        times(a);arch.append(a)
    for r in comp:
        name=r['method'];xf,cf,of,m=CONFIG[name]
        r.update(cohort=141,product='exact digit products' if m not in ('dd','ddv') else 'two FP64 limbs with FMA',accumulator='320-bit integer final reduction' if m not in ('dd','ddv') else 'two binary64 limbs')
        if m not in ('dd','ddv'):r.update(intermediate_arithmetic_rms=0,total_runtime_including_output_rms=r['round_exact_dot_rms'])
        if m in ('dd','ddv'):
            rr=[v for v in read(D/'floating-runtime.csv') if v['method']==name]
            assert len(rr)==141
            r.update(total_runtime_including_output_rms=max(float(v['rms']) for v in rr),total_runtime_including_output_peak=max(float(v['peak']) for v in rr))
        times(r);arch.append(r)
    reservoir=read(D/'reservoir.csv')
    for a in arch:
        mode={'outside':'outside','q66x76':'mix66x76','q64x88':'mix64x88','q66x88':'mix66x88','q80':'fastB80','q96':'fastB96','q64':'fastB64'}.get(a['method'])
        h=[r for r in buff if r['method']==mode and str(r['k'])==str(a['k'])]
        buffered=[r for r in reservoir if r['method']==mode and str(r['k'])==str(a['k'])]
        if buffered:
            a.update(reservoir_blocks=buffered[0]['blocks'],reservoir_late_blocks=buffered[0]['late_blocks'],minimum_reserve_ms=buffered[0]['minimum_reserve_ms'],reservoir_cpu_per_audio=buffered[0]['cpu_per_audio'])
        if h:
            a.update(model_buffer_frames=2048,stream_blocks=h[0]['blocks'],misses_one_block=h[0]['misses_depth1'],misses_four_blocks=h[0]['misses_depth4'],stream_p999_us=h[0]['p999_us'])
    save('architecture-comparison.csv',arch)
    fr=[];budget=[]
    for metric in FIELDS:
        for a in arch:
            if not a.get('relative_cost'):continue
            z=float(a[metric]);c=float(a['relative_cost']);dom=any(float(b['relative_cost'])<=c and float(b[metric])<=z and (float(b['relative_cost'])<c or float(b[metric])<z) for b in arch if b.get('relative_cost'))
            fr.append(dict(metric=metric,method=a['method'],k=a['k'],relative_cost=c,value=z,db=db(z*(48000 if metric.endswith('_s') else 1)),pareto=int(not dom)))
        for cap in [1,1.1,1.25,1.5,2,5,10,1e6]:
            good=[r for r in fr if r['metric']==metric and r['relative_cost']<=cap+1e-12]
            if good:budget.append(dict(budget=cap if cap<1e6 else 'unrestricted',**min(good,key=lambda r:r['value'])))
    save('pareto.csv',fr);save('cost-classes.csv',budget)
if __name__=='__main__':main()
