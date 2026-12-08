"""Consolidate measured, bounded and analytic quantities without pooling unlike units."""
from common import *
import math
from statistics import median
def matching(rows,**filters):
    return [r for r in rows if all(r[k]==str(v) for k,v in filters.items())]
def vals(rows,key):return [float(r[key]) for r in rows if np.isfinite(float(r[key]))]
def main():
    out=[];summ=[];paired=[]
    structure=read('structure');freq=read('profile-bounds');trans=read('transients')
    edges=read('edge-transients');attr=read('attribution');echo=read('echo')
    dith=read('dither');hardware={h:read(h)+read(h+'-guarded') for h in ('pi4','m1')}
    for s in structure:
        label=s['profile'];f=int(s['factor']);k=int(s['k']);band=float(s['band'])
        bounds=matching(freq,profile=label,factor=f)[0];pb=float(bounds['pass_bound']);sb=float(bounds['stop_bound'])
        assert max(pb,sb)<=1e-16
        t=[r for r in matching(trans,profile=label,factor=f) if int(r['band_hz'])<=21500]
        ae=[r for r in matching(attr,profile=label,factor=f,stage='arithmetic') if int(r['band_hz'])<=21500]
        e=matching(echo,profile=label,factor=f,stimulus='cheb140',region='all',projection='own')[0]
        eu=matching(echo,profile=label,factor=f,stimulus='cheb140',region='all',projection='full')[0]
        q=matching(dith,profile=label,factor=f,within_own=1)
        row=dict(s,pass_44100=22050*band,stop_44100=44100-22050*band,pass_48000=24000*band,stop_48000=48000-24000*band,
                 pass_bound=pb,conventional_gain_deviation_db=-20/math.log(10)*math.log1p(-pb),pass_db=db(pb),stop_db=db(sb),echo_pre_db=e['pre_db'],echo_post_db=e['post_db'],echo_energy=e['energy'],full_echo_pre_db=eu['pre_db'],full_echo_energy=eu['energy'],
                 transient_rms_median=median(vals(t,'rms')),transient_peak_worst=max(vals(t,'peak')),
                 crest_abs_s_median=median(map(abs,vals(t,'peak_s'))),crest_abs_s_max=max(map(abs,vals(t,'peak_s'))),
                 arithmetic_rms_median=median(vals(ae,'rms')),paired_codes=sum(int(r['samples']) for r in q),different_codes=sum(int(r['different_vs_base']) for r in q),
                 delay_ms_44100=500*k/44100,delay_ms_48000=500*k/48000,cost_fraction=k/4096)
        block=32 if f<=4 else 128
        row['stream_working_bytes']=int(s['lane_bytes'])+16*(k+block)+16*block*f
        for host,hh in hardware.items():
            for workers in [1,2]:
                for rate in [44100,48000]:
                    z=matching(hh,profile=label,factor=f,rate=rate,workers=workers,paced=0,blocks=96,block=block)
                    assert len(z)==3
                    row[f'{host}_{rate}_{workers}w_wall']=median(vals(z,'wall_per_audio'))
                    row[f'{host}_{rate}_{workers}w_cpu']=median(vals(z,'cpu_per_audio'))
        out.append(row)
        for region,group in [('common',t),('own',[r for r in matching(trans,profile=label,factor=f) if r['within_own']=='1']),('stress',[r for r in matching(trans,profile=label,factor=f) if r['within_own']=='0']),('exact_edge',matching(edges,profile=label,factor=f))]:
            if not group:continue
            for metric in ['rms','peak','peak_amplitude_error','peak_s','rise0_s','fall0_s','rise_time_s','decay_time_s','fwhm_s','pair_separation_s','derivative','max_rising_slope_error_per_s','slope_s']:
                if metric not in group[0]:continue
                v=np.abs(vals(group,metric))
                if len(v):summ.append(dict(profile=label,factor=f,region=region,metric=metric,valid=len(v),total=len(group),median=np.median(v),p95=np.quantile(v,.95),maximum=max(v)))
        if label!='reference':
            base={(r['shape'],r['band_hz'],r['shift256']):r for r in matching(trans,profile='reference',factor=f)}
            ratio=[float(r['rms'])/float(base[(r['shape'],r['band_hz'],r['shift256'])]['rms']) for r in t]
            paired.append(dict(profile=label,factor=f,common_trials=len(t),lower_rms=sum(v<1 for v in ratio),equal=sum(v==1 for v in ratio),median_ratio=median(ratio),max_ratio=max(ratio)))
    table('comparison',out);table('feature-summary',summ);table('paired',paired)
if __name__=='__main__':main()
