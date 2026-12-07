"""Rebuild the per-conversion specifications from verified files and native runs."""
import csv,json,math
from pathlib import Path
R=Path(__file__).resolve().parent
D=R.parent/'phase1_filter_design';K=R.parent/'phase2_convolution';P=R.parent/'phase3_pi4_benchmarks'
def csvrows(f):return list(csv.DictReader(f.open()))
def main():
    models=json.loads((D/'verified.json').read_text())
    bounds=csvrows(D/'continuous_bounds.csv')
    timing=csvrows(P/'final.csv')[:6]
    single=csvrows(P/'single-core.csv')
    probes=json.loads((D/'temporal.json').read_text())
    cases=[]
    for trial in timing:
        n,l,rate=map(int,(trial['n'],trial['l'],trial['rate']))
        z=next(z for z in models if z['n']==n and z['l']==l and z['beta']==35)
        name=z['name'];out=rate*l;b=128//l;k=(n-1)//l
        solo=next(r for r in single if int(r['rate'])==rate and int(r['l'])==l)
        bound=next(x for x in bounds if x['name']==name)
        probe=next(x for x in probes if x['name']==name and x['stimulus']=='cheb140-pass')
        acc=csvrows(K/f'accuracy-beta35-L{l}-N{n}.csv')
        mag=lambda s:max(float(v['peak_abs'])for v in acc if v['signal']==s)
        cases.append(dict(input_hz=rate,output_hz=out,l=l,n=n,name=name,window='Kaiser',beta=35,
            recommended_workers=1,pi_timing_columns='pi_* timing fields use the two-worker trial; single_* fields use one worker',
            copy_phase=0,nonzero_per_phase=[1]+[k]*(l-1),active_branches=l-1,pure_delay=True,
            cutoff_hz=rate/2,pass_hz=z['pass_edge']*out,nyquist_pct=200*l*z['pass_edge'],
            stop_hz=z['stop_edge']*out,transition_below_hz=(.5/l-z['pass_edge'])*out,
            transition_above_hz=(z['stop_edge']-.5/l)*out,transition_total_hz=(z['stop_edge']-z['pass_edge'])*out,
            pass_peak_db=z['ripple_db'],pass_bound_db=float(bound['pb_upper_db']),peak_to_peak_db=z['pp_db'],
            stop_db=z['attenuation_db'],stop_lower_bound_db=float(bound['attenuation_lower_db']),
            image_pass_limited_db=z['pb_image_db'],image_full_band_limit_db=-6.020599913279624,
            nyquist_desired_gain=z['transition'][-1]['desired_gain'],nyquist_combined_residual=z['transition'][-1]['residual'],
            gain_halfway=z['transition'][3]['desired_gain'],combined_halfway=z['transition'][3]['residual'],
            broadband_pre_post_db=probe['baseband']['outer_db'],broadband_residual_energy_db=probe['baseband']['relative_energy_db'],
            broadband_peak_lag_ms=probe['baseband']['lag_ms']*48000/rate,
            broadband_energy95_ms=probe['baseband']['energy95_ms']*48000/rate,
            projected_probe_all_images_peak_db=probe['all_images']['outer_db'],
            music_numeric_peak=mag('music'),noise_numeric_peak=mag('noise'),sign_numeric_peak=mag('matched-sign'),
            phase_l1=z['phase_l1'],delay_ms=500*(n-1)/out,
            dense_bytes=8*n,active_packed_bytes=8*(l-1)*k//2,history_bytes=(k+b)*16,
            actual_harness_bank_bytes=8*(n+(l-1)*k),output_scratch_per_worker_bytes=128*16,
            deadline_us=float(trial['budget_us']),pi_median_us=float(trial['p50_us']),pi_p99_us=float(trial['p99_us']),
            pi_max_processing_us=float(trial['max_us']),pi_cores=float(trial['main_core'])+float(trial['worker_core_with_warmup']),
            p99_compute_headroom_pct=100*(1-float(trial['p99_us'])/float(trial['budget_us'])),
            pi_min_startup_slack_us=float(trial['min_2period_slack_us']),pi_min_20ms_slack_us=20000-float(trial['max_required_queue_us']),
            late_two_period=int(trial['late_at_2period']),late_20ms=int(trial['late_at_20ms']),blocks=int(trial['blocks']),
            single_main_core=float(solo['main_core']),two_main_core=float(trial['main_core']),
            two_helper_core=float(trial['worker_core_with_warmup']),
            single_p50_us=float(solo['p50_us']),single_p99_us=float(solo['p99_us']),single_max_us=float(solo['max_us']),
            single_p99_headroom_pct=100*(1-float(solo['p99_us'])/float(solo['budget_us'])),
            single_late_2period=int(solo['late_at_2period']),single_late_20ms=int(solo['late_at_20ms']),
            single_max_queue_ms=float(solo['max_required_queue_us'])/1000,
            output_format='PI2AES S24_LE, final TPDF at significant width',
            sharing={ (2,8193):'Same across high-input families, every other coefficient of selected L4 N16385.',
                     (4,16385):'Same across base families, even subset gives high-input 2x.',
                     (2,16385):'Same across base families, even subset of optional L4 N32769.'}[l,n]))
    (R/'specifications.json').write_text(json.dumps(cases,indent=2)+'\n')
    md=['# Specifications by conversion','',
        'Each column is a proposed conversion using one worker as the starting point. Time and error figures use one common delay-aligned reference. Pulse duration scales with input rate. Absolute runtime errors use digital peak one. Native timing covers 18,000 period-paced blocks per conversion with 128 PEQ bands, one 120 Hz edit stream and 24-bit quantization. The longer primary trials are reported separately.','']
    def table(title,rows):
        md.extend([f'## {title}','','| Quantity | '+' | '.join(f"{v['input_hz']/1000:g} → {v['output_hz']/1000:g} kHz" for v in cases)+' |',
                   '|---|'+'---:|'*len(cases)])
        for label,fmt in rows:md.append('| '+label+' | '+' | '.join(fmt(v)for v in cases)+' |')
        md.append('')
    table('Filter and transition',[
        ('Factor',lambda z:f"{z['l']}×"),('Prototype taps',lambda z:f"{z['n']:,}"),
        ('Nonzero products before folding, by phase',lambda z:' / '.join(str(n) for n in z['nonzero_per_phase'])),
        ('Active / copied phases',lambda z:f"{z['active_branches']} / 1"),
        ('Cutoff at input Nyquist, Hz',lambda z:f"{z['cutoff_hz']:,.0f}"),
        ('Passband edge, Hz',lambda z:f"{z['pass_hz']:,.2f}"),('Nyquist preserved',lambda z:f"{z['nyquist_pct']:.3f}%"),
        ('Stopband edge, Hz',lambda z:f"{z['stop_hz']:,.2f}"),('Transition below / above Nyquist, Hz',lambda z:f"{z['transition_below_hz']:.2f} / {z['transition_above_hz']:.2f}"),
        ('Total transition, Hz',lambda z:f"{z['transition_total_hz']:.2f}"),('Group delay, ms',lambda z:f"{z['delay_ms']:.2f}")])
    table('Response and error',[
        ('Absolute ripple upper bound, dB',lambda z:f"{z['pass_bound_db']:.3e}"),
        ('Minimum stop attenuation, dB',lambda z:f"{math.floor(100*z['stop_lower_bound_db'])/100:.2f}"),
        ('Passband-input worst image, refined dB',lambda z:f"{z['image_pass_limited_db']:.2f}"),
        ('Full-input worst image limit, dB',lambda z:'−6.02'),
        ('Desired gain halfway from pass edge to Nyquist',lambda z:f"{z['gain_halfway']:.6f}"),
        ('Desired attenuation halfway / at Nyquist limit, dB',lambda z:f"{-20*math.log10(z['gain_halfway']):.5f} / 6.02060"),
        ('Combined RMS error at that point',lambda z:f"{z['combined_halfway']:.3e}"),
        ('Desired gain / combined RMS error at Nyquist limit',lambda z:'0.500 / 0.707'),
        ('Peak broadband pre/post echo, dB re probe',lambda z:f"{z['broadband_pre_post_db']:.1f}"),
        ('Peak lag / 95% energy radius, ms',lambda z:f"{z['broadband_peak_lag_ms']:.3f} / {z['broadband_energy95_ms']:.3f}"),
        ('Baseband residual energy ratio, dB',lambda z:f"{z['broadband_residual_energy_db']:.1f}"),
        ('Pi peak arithmetic error, music / noise',lambda z:f"{z['music_numeric_peak']:.2e} / {z['noise_numeric_peak']:.2e}")])
    table('Storage and physical Pi cost',[
        ('Dense file / packed half, KiB',lambda z:f"{z['dense_bytes']/1024:.1f} / {z['active_packed_bytes']/1024:.1f}"),
        ('Shared history including input block, KiB',lambda z:f"{z['history_bytes']/1024:.1f}"),
        ('Two-thread CPU, main / helper core fractions',lambda z:f"{z['two_main_core']:.3f} / {z['two_helper_core']:.3f}"),
        ('Two-thread CPU, one-core equivalents',lambda z:f"{z['pi_cores']:.3f}"),
        ('Median / P99 work, µs',lambda z:f"{z['pi_median_us']:.1f} / {z['pi_p99_us']:.1f}"),
        ('P99 compute headroom per output block',lambda z:f"{z['p99_compute_headroom_pct']:.1f}%"),
        ('Maximum observed work, µs',lambda z:f"{z['pi_max_processing_us']:.1f}"),
        ('Two-period late blocks / 20 ms late blocks',lambda z:f"{z['late_two_period']} / {z['late_20ms']}"),
        ('Minimum modeled 20 ms reserve remaining, ms',lambda z:f"{z['pi_min_20ms_slack_us']/1000:.2f}")])
    table('Same coefficients on a single Pi worker',[
        ('Single-thread CPU, one-core equivalents',lambda z:f"{z['single_main_core']:.3f}"),
        ('Median / P99 work, µs',lambda z:f"{z['single_p50_us']:.1f} / {z['single_p99_us']:.1f}"),
        ('P99 compute headroom per output block',lambda z:f"{z['single_p99_headroom_pct']:.1f}%"),
        ('Maximum observed work, µs',lambda z:f"{z['single_max_us']:.1f}"),
        ('Two-period late blocks / 20 ms late blocks',lambda z:f"{z['single_late_2period']} / {z['single_late_20ms']}"),
        ('Maximum modeled queue requirement, ms',lambda z:f"{z['single_max_queue_ms']:.2f}")])
    md+=['All six use centered Kaiser β=35, exact phase-zero copy and the four-instant rotating-register stereo kernel. Packed half is the coefficient working set the selected kernel reads. The comparison harness also retains its full reference and dispatch tables. Each worker has 2 KiB of output scratch. All use S24_LE on this HAT. Recommendations for the two base-rate 2× modes share one array, both 4× modes share one array, and both high-input 2× modes use the even subset of the 4× array.','',
         '[Machine-readable specifications](specifications.json) · [Two-worker trials](../phase3_pi4_benchmarks/final.csv) · [One-worker trials](../phase3_pi4_benchmarks/single-core.csv) · [Choice of workers and conservative fallback](FINDINGS.md)']
    md+=['','## Primary conservative and aggressive alternatives','',
        'Both use 48 → 192 kHz, β=35, a 24 kHz cutoff, 32 input frames per call, three active branches and one exact delayed copy. The proposed 16,385-tap intermediate point appears above. The 8,193-tap arithmetic figures use the M1 192-bit comparison. Its full output and digest matched the variable-block Pi render. The 32,769-tap figures use the Pi comparison. Long-run times include 128 input-rate PEQ bands, intermittent diagonal edits and 24-bit conversion.','',
        '| Quantity | 8,193 taps, one worker | 32,769 taps, two workers |','|---|---:|---:|']
    extras=[]
    for n,source,clock,mode in [(8193,'mac35','recovery','single'),(32769,'beta35','aggressive','time')]:
        name=f'L4-N{n}-B35'
        filt=next(v for v in models if v['name']==name)
        bd=next(v for v in bounds if v['name']==name)
        prob=next(v for v in probes if v['name']==name and v['stimulus']=='cheb140-pass')['baseband']
        native=next(v for v in csvrows(P/(clock+'.csv')) if v['split']==mode)
        errors={v['signal']:float(v['peak_abs']) for v in csvrows(K/f'accuracy-{source}-L4-N{n}.csv')}
        k=(n-1)//4;half=(.125-filt['pass_edge'])*192000
        extras.append([
            ('Nonzero coefficients per phase',f'1 / {k} / {k} / {k}'),
            ('Pass / stop edge, Hz',f"{24000-half:,.2f} / {24000+half:,.2f}"),
            ('Preserved input Nyquist',f"{(1-half/24000)*100:.3f}%"),
            ('Guard each side / full transition, Hz',f'{half:.2f} / {2*half:.2f}'),
            ('Peak absolute passband bound, dB',f"{float(bd['pb_upper_db']):.4e}"),
            ('Stopband attenuation lower bound, dB',f"{math.floor(float(bd['attenuation_lower_db'])*100)/100:.2f}"),
            ('Worst passband-limited / full-band image, dB',f"{filt['pb_image_db']:.2f} / −6.02"),
            ('Desired gain / combined residual, Nyquist limit','0.500 / 0.707'),
            ('Desired gain / combined residual halfway to Nyquist',f"{filt['transition'][3]['desired_gain']:.6f} / {filt['transition'][3]['residual']:.3e}"),
            ('Projected broadband pre/post peak, dB',f"{prob['outer_db']:.1f}"),
            ('Peak lag / 95% energy radius, ms',f"{prob['lag_ms']:.3f} / {prob['energy95_ms']:.3f}"),
            ('Peak arithmetic error on music / noise',f"{errors['music']:.2e} / {errors['noise']:.2e}"),
            ('Intrinsic group delay, ms',f"{500*(n-1)/192000:.2f}"),
            ('Active coefficients / history including block, KiB',f"{3*k/256:g} / {(k+32)/64:g}"),
            ('Median / P99 / maximum work, µs',f"{float(native['p50_us']):.1f} / {float(native['p99_us']):.1f} / {float(native['max_us']):.1f}"),
            ('Average CPU, one-core equivalents',f"{float(native['main_core'])+float(native['worker_core_with_warmup']):.3f}"),
            ('Two-period late blocks / 20 ms late blocks',f"{native['late_at_2period']} / {native['late_at_20ms']}"),
            ('Maximum modeled queue required, ms',f"{float(native['max_required_queue_us'])/1000:.2f}")])
    for (label,a),(same,b) in zip(*extras):
        assert label==same
        md.append(f'| {label} | {a} | {b} |')
    (R/'SPECIFICATIONS.md').write_text('\n'.join(md)+'\n')
if __name__=='__main__':main()
