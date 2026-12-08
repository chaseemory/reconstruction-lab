"""Render the published tables directly from the archived measurements."""
from shared import HERE,REQUIRED,load
from collections import defaultdict
import json
import numpy as np

def report():
    recipes={int(r['label']):r for r in load('recipes.csv')}
    numeric={int(r['label']):r for r in load('numerical.csv')}
    trials=load('trials.csv'); hw=load('streaming.csv')
    chosen={int(k):v for k,v in json.loads((HERE/'results/selection.json').read_text()).items()}
    h={(int(r['label']),int(r['block']),r['scope']):r for r in hw}
    lines=[]
    def add(*s): lines.extend(s)
    def money(r,key):return f"{float(r[key]):,.0f}"
    def pct(r,key):return 100*float(r[key])
    def edge(l):return pct(recipes[l],'edge')
    def getnum(row,key):return float(row[key])
    top=chosen[85];best=h[top['label'],top['block'],'eligible-long']
    low=chosen[50]
    add('# Higher-bandwidth stereo 16× on one Raspberry Pi 4 core','',
        f"**The widest qualified design preserved {edge(top['label']):.2f}% of input Nyquist.** It used {pct(best,'cpu_avg'):.1f}% of a single Cortex-A72 core in its long trials. At the half-core operating point, the widest qualified design preserved {edge(low['label']):.2f}%. Every profile below meets the −330 dB coefficient ceiling after direct packing at 2×, 4×, 8× and 16×. These were paced stereo 48 → 768 kHz computations on physical hardware. End-to-end DAC playback with the application and PEQ workload remains unqualified.",'',
        '## Operating points','',
        'Each percentile pools the two or more long trials for that profile and block size. CPU is process CPU time divided by audio time. Block completion starts at the scheduled release and includes late wake-ups, stereo history movement and direct FP64 interpolation. The acceptance check also examines every eligible shorter trial at the selected block size. Eligible trials comprise the initial baseline and compiler-monitored repeats. The contention section retains the results under competing load. Times below are microseconds.','',
        '| Target | Certified Nyquist | 48 kHz pass edge | 16× taps | Block (input frames) | Long-trial CPU, mean / worst run | P99 | P99.9 | Maximum | Misses / blocks |',
        '|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    for t,v in chosen.items():
        l=v['label'];b=v['block'];r=h[l,b,'eligible-long'];d=recipes[l]
        add(f"| {t}% | {edge(l):.2f}% | {float(d['pass_Hz_48000']):,.1f} Hz | {int(d['taps_16']):,} | {b} | {pct(r,'cpu_avg'):.2f}% / {pct(r,'cpu_max'):.2f}% | {money(r,'p99_us')} | {money(r,'p999_us')} | {money(r,'max_us')} | {r['misses']} / {int(r['blocks']):,} |")
    add('','A tier permits up to two percentage points above its named CPU budget. Each eligible run must finish 99.9% of its blocks within 90% of the period, with zero observed misses. At 128, 256 and 512 input frames the periods are 2,666.7, 5,333.3 and 10,666.7 µs. One CPU core serviced the benchmark at normal Linux priority. The Pi reported a performance governor, a 1.5 GHz maximum and a single hardware thread for core 2. The kernel warms up on 16 blocks before measurement. [Core topology](pi-topology.json) · [All trial timings](trials.csv) · [Raw traces and host records](results/)', '',
        '| Budget | Long seconds | Worst P99.9 headroom, eligible trials at chosen block | Slack at worst observed block, eligible trials | Widest strictly under budget, long-qualified | Widest strictly under budget, including short trials |',
        '|---:|---:|---:|---:|---:|---:|')
    for t,v in chosen.items():
        l=v['label'];b=v['block'];r=h[l,b,'eligible'];period=b*1e6/48000
        strict=[(int(a['label']),int(a['block'])) for a in hw if a['scope']=='eligible' and pct(a,'cpu_max')<=t and int(a['misses'])==0 and float(a['worst_rep_p999_us'])<=.9*int(a['block'])*1e6/48000]
        def pick(keys):
            if not keys:return '—'
            lab,blk=max(keys,key=lambda pair:(edge(pair[0]),-pair[1]))
            return f'{edge(lab):.2f}% ({blk} frames)'
        add(f"| {t}% | {float(h[l,b,'eligible-long']['seconds']):.0f} | {100*(1-float(r['worst_rep_p999_us'])/period):.1f}% | {period-float(r['max_us']):,.0f} µs | {pick([p for p in strict if (p[0],p[1],'eligible-long') in h and int(h[p[0],p[1],'eligible-long']['reps'])>=2])} | {pick(strict)} |")
    add('', 'The strict columns cover measured configurations with available evidence. A lower tier can be the highest strictly qualified point when the next higher recipe received a short screen or exceeded the strict ceiling. [Per-block-size comparisons](streaming.csv) · [Monitored selection rules](controlled.py) · [Initial trial order](qualify.py)','',
        '## Requested bandwidths','',
        'The two short 128-frame runs per row screened the seven requested bands under identical conditions. The two dB columns bound absolute passband error relative to unity and stopband leakage across all frequencies in the specified bands and all four factors. At −330 dB the linear amplitude ceiling is 3.1623 × 10⁻¹⁷. The wider edge column was independently certified for the same coefficient bytes. Each stop edge is the reflection of the pass edge around input Nyquist.','',
        '| Requested | Certified wider edge | K | Kaiser β | 16× taps | Pass / stop bound at requested edge (dB) | Worst CPU | Worst P99.9 finish (µs) | Misses / 7,500 |',
        '|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    for l in REQUIRED:
        d=recipes[l];rr=[r for r in trials if r['cohort']=='screen' and int(r['label'])==l]
        add(f"| {l/100:g}% | {edge(l):.2f}% | {d['k']} | {d['beta']} | {int(d['taps_16']):,} | {float(d['nominal_pass_db']):.2f} / {float(d['nominal_stop_db']):.2f} | {max(pct(r,'cpu') for r in rr):.2f}% | {max(float(r['finish_99.9']) for r in rr):,.0f} | {sum(int(r['misses']) for r in rr)} |")
    add('','The 95%, 97%, 98% and 99% recipes regenerated the earlier raw and packed hashes. Further Kaiser searches placed intermediate recipes around the measured CPU budgets. We extended each successful closed interval in 0.01-percentage-point steps near its measured edge. The highest bandwidth here refers to the designs and block sizes tested. Other β values or supports may improve the frontier.','',
        'With K input-frame intervals and interpolation factor L, each prototype has LK+1 coefficients, K/2 frames of group delay, and K(L−1) folded stereo products per input frame. The identical input-time support applies to both sample-rate families. We generated one 224-bit master per recipe, rounded packed sums and differences directly, and selected exact lower-factor subsets. The direct outside-in NEON kernel copies original sample positions. A double-double grid, inter-bin enclosure and independent MPFR edge and extremum checks certify the effective packed FIR. Independent 80-decimal coefficient regeneration, packed-word checks and native impulses cover the shortlisted families. [All recipes, edges, delay and storage](recipes.csv) · [Certificates and hashes](designs/) · [Finalist banks](banks/)','',
        '![Measured CPU cost and release-to-finish latency](pi-streaming.png)','',
        '## Reconstruction at the edge','',
        'The seven-tone analytical burst puts its highest occupied line exactly at each finalist’s certified edge. The first three error columns below are RMS amplitudes in units of 10⁻¹⁸ full scale at a fixed fractional shift (44/256 input samples). The signed MPFR stage contributions include correlations. The effective coefficient term includes the effects of rounding and direct packing. The last two columns report median full-period waveform RMS across eight shifts in the same units.','',
        '| Bandwidth | Finite FIR | Effective coefficients | FP64 arithmetic | Candidate waveform | 65,537-tap reference waveform |',
        '|---:|---:|---:|---:|---:|---:|')
    for v in chosen.values():
        l=v['label'];r=numeric[l]
        add('| '+f'{edge(l):.2f}% | '+' | '.join(f'{1e18*float(r[key]):.2f}' for key in ('finite_edge_rms16','effective_edge_rms16','arithmetic_edge_rms16','exact_rms_median16','canonical_exact_rms_median16'))+' |')
    ids={v['label'] for v in chosen.values()}
    stages=[r for r in load('stage-comparison.csv') if int(r['label']) in ids]
    success=lambda r:float(r['finite'])<min(float(r['effective_coefficient']),float(r['arithmetic']))
    s16=[r for r in stages if r['factor']=='16']
    worst=max(s16,key=lambda r:float(r['finite_to_arithmetic']))
    all_exc=[r for r in stages if not success(r)]
    wa=max(stages,key=lambda r:float(r['finite_to_arithmetic']))
    add('',f"At 16×, finite approximation was smaller than both effective coefficient rounding and runtime arithmetic in **{sum(map(success,s16))} of {len(s16)}** in-band stimulus/profile comparisons. Its largest ratio to runtime arithmetic was {float(worst['finite_to_arithmetic']):.2f}. Across all factors, {sum(map(success,stages))} of {len(stages)} comparisons passed that stronger two-part test. The largest finite/arithmetic ratio was {float(wa['finite_to_arithmetic']):.2f} at {wa['factor']}× on the {wa['stimulus']} stimulus at {edge(int(wa['label'])):.2f}% bandwidth. The −330 dB certificate bounds the combined frequency response. Individual components can cancel, and the ordering of their contributions depends on the spectrum and interpolation phase. [Signed-stage RMS comparisons](stage-comparison.csv) · [Full numerical summary](numerical.csv)",'',
        '![Measured exact-edge error components](exact-edge-stages.png)','',
        '| Bandwidth | Worst projected pre/post echo (dB) | Integrated projected energy, 16× (FS²·s) | Worst 16× crest displacement (as) | Worst 16× zero displacement (as) |',
        '|---:|---:|---:|---:|---:|')
    for v in chosen.values():
        l=v['label'];r=numeric[l]
        add(f"| {edge(l):.2f}% | {max(float(r['pre_all_factors_worst_db']),float(r['post_all_factors_worst_db'])):.2f} | {float(r['projected_energy16']):.2e} | {float(r['worst_peak_s'])*1e18:.3g} | {float(r['worst_zero_s'])*1e18:.3g} |")
    shifted=[r for l in ids for r in load(HERE/'validation'/str(l)/'edge-shift-stages.csv')]
    n_both=sum(success(r) for r in shifted)
    n_arith=sum(float(r['finite'])<float(r['arithmetic']) for r in shifted)
    margin=load('margin-control.csv');n_kept=sum(int(r['certified']) for r in margin)
    where=lines.index('![Measured exact-edge error components](exact-edge-stages.png)')
    lines[where:where]=[f"The exact-edge 16× stage test also varied the burst across eight fractional shifts. Finite error remained below runtime arithmetic in {n_arith}/{len(shifted)} comparisons and below both arithmetic and effective coefficient error in {n_both}/{len(shifted)}. Every shift used the same sample-index selection rule.",'',f"At K=1,614 the 98.56% candidate came closest to a crossover on the exact-edge burst. A fixed-support control screened {len(margin)} β values from 36 to 37.5 at this same bandwidth. The selected β=36.375 was the sole four-factor certificate in that search. [Matched-support window control](margin-control.csv)",'']
    controls=[r for l in ids for r in load(HERE/'validation'/str(l)/'timing-origin.csv')]
    delta=max(abs(float(r['difference_s'])) for r in controls);oracle=max(abs(float(r['difference_s'])) for r in load('validation/9855/timing-oracle.csv'))
    stim=load(HERE/'validation'/str(top['label'])/'transition-transients.csv')
    stress=lambda name:np.median([float(r['rms']) for r in stim if r['hz']=='23800' and r['recipe']==name])
    nd=sum(int(numeric[l]['paired_24_codes']) for l in ids);nc=sum(int(numeric[l]['different_24_vs_canonical']) for l in ids)
    add('',f"The timing maxima cover seven independently synthesized in-band signals at 19 fractional offsets and the exact-edge burst at eight. A periodic trigonometric interpolant of the actual FP64 output locates crests and crossings between output samples. Independent 80-decimal DFT roots on ordinary probes differed by at most {oracle:.2e} s. Moving the exact-edge time origin by half a period changed the checked timings by at most {delta:.2e} s. These are numerical feature displacements. The [per-profile records](validation/) also cover rise, decay, half-height width, closely spaced peak separation, derivative error and maximum-slope timing.",'',
        f"Bandwidth remains consequential. On a burst reaching 23,800 Hz, the widest finalist produced {stress('candidate'):.2e} FS median RMS against the analytical reference, versus {stress('canonical'):.2e} for the canonical filter at that identical frequency. The passband-projected pulse includes every output image. The stored full-band pulse, trumpet, flat-spectrum and transition measurements show what happens when the input occupies the guard band. In the in-band shared-TPDF experiment {nc:,} of {nd:,} paired 24-bit codes differed from the long canonical render. These code counts describe the tested samples and dither seeds.",'',
        'The numerical suite ran the native FP64 kernel on M1. A separate Pi replay hashed interleaved stereo output including an edge-rich signal, signed zeros and tiny inputs. The Pi and M1 produced identical output bytes for every replayed fixture. [Cross-host hashes](results/fingerprints.json) · [Trial design and observations](NOTES.md) · [Reproduction instructions](REPRODUCE.md)')
    meta=[json.loads(p.read_text()) for p in (HERE/'results').glob('*/*.json')]
    environments=[m[w] for m in meta for w in ('start','end')]
    temperatures=[int(z['temperature_mC'])/1000 for z in environments]
    clocks=sorted({int(z['clock_kHz'])/1000 for z in environments})
    where=lines.index('## Requested bandwidths')
    lines[where:where]=[f"The {len(meta)} hardware trials contained {sum(m['blocks'] for m in meta):,} timed stereo blocks. Boundary temperature readings ranged from {min(temperatures):.1f} to {max(temperatures):.1f} °C. Observed boundary CPU frequencies in MHz were {', '.join(f'{v:g}' for v in clocks)}. These snapshots do not resolve within-block clock changes.",'']
    pos=lines.index('![Measured CPU cost and release-to-finish latency](pi-streaming.png)')
    table=['### Reproducing the four finalists','',
           '| Certified Nyquist | K | Exact Kaiser β | Pass / stop bound (dB) | Pass → stop, 48 kHz (Hz) | Group delay at 48 kHz (ms) |',
           '|---:|---:|---:|---:|---:|---:|']
    for v in chosen.values():
        l=v['label'];d=recipes[l]
        table.append(f"| {edge(l):.2f}% | {d['k']} | {d['beta']} | {float(d['pass_db']):.2f} / {float(d['stop_db']):.2f} | {float(d['pass_Hz_48000']):,.1f} → {float(d['stop_Hz_48000']):,.1f} | {float(d['delay_ms_48000']):.3f} |")
    lines[pos:pos]=table+['']
    cutoff_gain=float(recipes[top['label']]['pass_Hz_48000'])-float(recipes[low['label']]['pass_Hz_48000'])
    bottom=h[low['label'],low['block'],'eligible-long']
    delta_cpu=pct(best,'cpu_avg')-pct(bottom,'cpu_avg')
    upper75=chosen[75]
    last_gain=float(recipes[top['label']]['pass_Hz_48000'])-float(recipes[upper75['label']]['pass_Hz_48000'])
    lines[lines.index('## Operating points'):lines.index('## Operating points')]=[f"Moving from the half-core to the 85% class adds {cutoff_gain:.1f} Hz of certified passband at 48 kHz input and costs {delta_cpu:.1f} percentage points of CPU. The step from the 75% to the 85% class buys {last_gain:.1f} Hz.",'']
    failures=[r for r in hw if r['scope']=='eligible-long' and (int(r['misses']) or float(r['worst_rep_p999_us'])>.9*int(r['block'])*1e6/48000)]
    short99=h[9900,128,'all']
    short9825=h[9825,128,'all']
    start=lines.index('## Requested bandwidths')
    tail=['## Where scheduling margin ran out','',
        f"The 99% design missed {short99['misses']} releases in 20 seconds and averaged {pct(short99,'cpu_avg'):.1f}% CPU. At the opposite extreme, the 98.25% recipe averaged {pct(short9825,'cpu_avg'):.1f}% and still missed {short9825['misses']} deadline in screening. Its slowest block began {float(short9825['worst_wake_us']):,.0f} µs after release and took {float(short9825['worst_work_us']):,.0f} µs from wake to finish. Mean CPU alone cannot qualify a block size.",'']
    load_step=next(r for r in trials if r['condition']=='build-load-step')
    repeated=[r for r in trials if r['label']=='9808' and r['block']=='256' and r['condition']=='monitored-clear' and int(r['blocks'])*256>=90*48000]
    tail.extend(['During the second 98.09% / 256-frame confirmation, a separate Contour Rust build started. A host snapshot found rustc at 264% CPU, 84.7 °C and load average 5.84. The user independently confirmed the build. All records from the start of that trial through the unmonitored interval remain archived as contention or uncertain environmental observations. Earlier baseline misses still count against their configurations. We then repeated the decision with a monitor on core 0 sampling compiler presence once per second, while the FIR remained on core 2. A new trial waited for compiler clearance and two below-78 °C boundary readings. [Classification rule](conditions.py) · [Build observations](build-event.md) · [Per-trial monitor logs](results/controls/)','',
        f"For the 98.09% / 256-frame trial that straddled the build onset, {int(load_step['misses']):,} of {int(load_step['blocks']):,} blocks missed their deadlines. P99.9 release-to-finish was {float(load_step['finish_99.9']):,.0f} µs against a 5,333 µs period. Missed releases accumulated while the worker fell behind. The slowest individual wake-to-finish work interval was {float(load_step['work_100']):,.0f} µs. In {len(repeated)} subsequent monitored long trials of that configuration, {sum(int(r['misses']) for r in repeated)} of {sum(int(r['blocks']) for r in repeated):,} blocks missed. Thread affinity gives the FIR a fixed physical core. Linux can still schedule other work there. The build overlapped only part of the experiment, so these observations cannot rank other profiles under equivalent compiler load.",''])
    if failures:
        tail.extend(['The following long-trial combinations crossed the scheduling gate. Wake and work refer to the same slowest block. Work is elapsed time during the kernel and can include preemption. The trace cannot distinguish each source of delay.','',
            '| Bandwidth | Frames | Worst individual P99.9 (µs) | Slowest wake + work (µs) | Misses / blocks |','|---:|---:|---:|---:|---:|'])
        for r in failures:
            tail.append(f"| {edge(int(r['label'])):.2f}% | {r['block']} | {float(r['worst_rep_p999_us']):,.0f} | {float(r['worst_wake_us']):,.0f} + {float(r['worst_work_us']):,.0f} | {r['misses']} / {int(r['blocks']):,} |")
        tail.append('')
    neighboring=h.get((9870,128,'eligible-long'));next_profile=h.get((9873,128,'eligible-long'))
    if neighboring and next_profile:
        tail.extend([f"Block size does not increase monotonically down the recommendation table. At 128 frames, the 98.71% and 98.73% designs recorded {neighboring['misses']} / {int(neighboring['blocks']):,} and {next_profile['misses']} / {int(next_profile['blocks']):,} long-trial misses, respectively. These are separate finite observations of Linux scheduling. They establish the measured margins for each configuration, with no evidence that adding taps improves scheduling reliability.",''])
    lines[start:start]=tail
    (HERE/'README.md').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':report()
