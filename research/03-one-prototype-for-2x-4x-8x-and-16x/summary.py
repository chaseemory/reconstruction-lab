"""Consolidate all fixed-support finalists on comparable stimulus subsets."""
from finalists import *
import gzip
def read(name):
    path=D/(name+'.csv')
    stream=path.open() if path.exists() else gzip.open(str(path)+'.gz','rt')
    with stream:return list(csv.DictReader(stream))
def subset(rows,**fields):return [r for r in rows if all(r[k]==str(v) for k,v in fields.items())]
def peak(rows,k):return max(abs(float(r[k])) for r in rows if r[k] and math.isfinite(float(r[k])))
def main():
    responses=read('response');temporal=read('temporal');timing=read('transients');attr=read('attribution');dither=read('dither');music=read('program-runtime');out=[]
    for f,choices in candidates().items():
      ref=taps(choices['deploy'],f)
      for b in sorted(set(choices.values())):
       for mode in ['direct','rounded']:
        runtime_mode='direct' if f==2 else mode
        key=name(f,b);r=subset(responses,key=key,mode=mode,guard=11.5)[0]
        def match(data):return [z for z in data if float(z['beta'])==b and int(z['factor'])==f and z['mode']==runtime_mode]
        t=match(timing);common=[z for z in t if int(z['bw'])<=23500]
        a=[z for z in match(attr) if int(z['bw'])<=23500]
        d=[z for z in match(dither) if int(z['bw'])<=23500]
        q=subset(temporal,key=key,mode=mode,stimulus='cheb140',projection='pass',region='all')[0]
        full=subset(temporal,key=key,mode=mode,stimulus='cheb140',projection='full',region='all')[0]
        near=subset(t,shape='edge-burst',bw=23990,shift=44)[0]
        tr=subset(temporal,key=key,mode=mode,stimulus='trumpet',projection='full',region='all')[0]
        out.append(dict(factor=f,beta=b,window='Kaiser',packing=mode,roles=' '.join(k for k,v in choices.items() if v==b),
          derived_taps=K*f+1,bespoke_taps=K*f+1,max_delta_vs_equivalent_bespoke=0,max_delta_vs_proposal=max(abs(taps(b,f)-ref)),
          pass_bound=r['pass_bound'],ripple_pp_grid=r['ripple_pp_grid'],stop_db=r['stop_db'],pass_fraction=r['pass_fraction'],pass_hz_48k=23865.234375,
          echo_pre_db=q['pre_db'],echo_post_db=q['post_db'],projected_energy_fs2_s=q['energy_fs2_s'],full_energy_fs2_s=full['energy_fs2_s'],
          full_trumpet_relative_db=tr['rms_relative_db'],common_trials=len(common),common_peak=peak(common,'peak'),common_worst_rms=peak(common,'rms'),common_worst_crest_as=1e18*peak(common,'peak_s'),
          common_worst_cross_as=1e18*peak(common,'rise0_s'),common_worst_slope_time_fs=1e15*peak(common,'slope_s'),stress_peak=near['peak'],stress_crest_ns=1e9*float(near['peak_s']),
          math_common_peak=peak(subset(a,stage='finite'),'peak'),coefficient_common_peak=peak(subset(a,stage='coefficient'),'peak'),input_common_peak=peak(subset(a,stage='input'),'peak'),packing_common_peak=peak(subset(a,stage='packing'),'peak'),arithmetic_common_peak=peak(subset(a,stage='arithmetic'),'peak'),
          trumpet_runtime_arithmetic=peak(subset(match(music),signal='recorded-trumpet'),'peak_arithmetic'),
          products_per_channel_input=2048*(f-1),compact_bytes=16384*(f-1),delay_source=2048,delay_ms_48k=2048/48,
          shared_codes_changed=sum(int(z['different_codes_vs_proposal']) for z in d),paired_codes=sum(int(z['samples']) for z in d)))
    table('comparison',out)
if __name__=='__main__':main()
