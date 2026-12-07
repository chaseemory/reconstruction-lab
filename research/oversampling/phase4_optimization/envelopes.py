"""Summarize native compute ceilings and independently reconstruct traced queue deadlines."""
import csv
import gzip
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PI = ROOT.parent / 'phase3_pi4_benchmarks'


def rows(name):
    with (PI / (name + '.csv')).open() as stream:
        return list(csv.DictReader(stream))


def save(name, data):
    with (ROOT / (name + '.csv')).open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)


def ceilings():
    screen, confirms = rows('limits'), rows('limits-confirm')
    result = []
    for rate, factor in sorted({(int(r['rate']), int(r['l'])) for r in screen}):
        def matches(r):
            return int(r['rate']) == rate and int(r['l']) == factor
        timing = [r for r in screen if matches(r)]
        levels = sorted({int(r['n']) for r in timing})
        def median_fraction(n, key):
            return statistics.median(float(r[key]) / float(r['budget_us'])
                                     for r in timing if int(r['n']) == n)
        thorough = [r for r in confirms if matches(r)]
        confirmed = []
        for n in sorted({int(r['n']) for r in thorough}):
            pair = [r for r in thorough if int(r['n']) == n]
            assert len(pair) == 2
            if all(float(r['p99_us']) <= .7 * float(r['budget_us'])
                   and int(r['late_at_20ms']) == 0 for r in pair):
                confirmed.append(n)
        result.append(dict(input_hz=rate, factor=factor, output_hz=rate * factor,
            max_tested_median_within_quantum=max(n for n in levels if median_fraction(n,'p50_us') <= 1),
            max_tested_static_p99_with_30pct_reserve=max(n for n in levels if median_fraction(n,'p99_us') <= .7),
            max_tested_moving_p99_with_30pct_reserve_and_no_20ms_miss=max(confirmed, default=None)))
    save('compute-ceilings', result)


def long_runs():
    result = []
    for name in ('soak', 'recovery', 'same-length', 'aggressive'):
        for trial in rows(name):
            result.append(dict(
                cohort=name, n=int(trial['n']), workers=1 if trial['split']=='single' else 2,
                blocks=int(trial['blocks']), main_cores=float(trial['main_core']),
                helper_cores=float(trial['worker_core_with_warmup']),
                aggregate_cores=round(float(trial['main_core'])+float(trial['worker_core_with_warmup']),6),
                median_us=float(trial['p50_us']), p99_us=float(trial['p99_us']),
                max_work_us=float(trial['max_us']), max_required_queue_ms=float(trial['max_required_queue_us'])/1000,
                late_4ms=int(trial['late_at_2period']), late_20ms=int(trial['late_at_20ms'])))
    save('five-minute-runs', result)


def traces():
    result = []
    for name in ('recovery', 'same-length', 'aggressive'):
        for trial in rows(name):
            mode = trial['split']
            output = int(trial['rate']) * int(trial['l'])
            block = int(trial['block']) * int(trial['l'])
            period = int(trial['period_frames'])
            active = [False, False]
            episodes, late = [0, 0], [0, 0]
            max_queue = max_dispatch = max_work = 0.
            with gzip.open(PI / f'{name}-{mode}-trace.csv.gz', 'rt') as data:
                for j, line in enumerate(data):
                    response, work = map(int, line.split(','))
                    release = ((j+1)*block + period-1) // period * period
                    queue_ms = 1000 * (release-j*block) / output + response / 1e6
                    max_work = max(max_work, work / 1e6)
                    max_queue = max(max_queue, queue_ms)
                    previous_release = (j*block + period-1) // period * period
                    if previous_release != release:
                        max_dispatch = max(max_dispatch, (response-work) / 1e6)
                    for i, reserve in enumerate((2000*period/output, 20.)):
                        missed = queue_ms > reserve
                        episodes[i] += missed and not active[i]
                        late[i] += missed
                        active[i] = missed
            assert j + 1 == int(trial['blocks'])
            assert late == [int(trial['late_at_2period']), int(trial['late_at_20ms'])]
            assert abs(max_queue*1000 - float(trial['max_required_queue_us'])) < .001
            result.append(dict(cohort=name, n=trial['n'], workers=1 if mode=='single' else 2,
                blocks=j+1, late_2period=late[0], episodes_2period=episodes[0],
                late_20ms=late[1], episodes_20ms=episodes[1], max_queue_ms=round(max_queue,6),
                max_first_block_start_after_release_ms=round(max_dispatch,6),max_work_ms=round(max_work,6)))
    save('queue-excursions', result)


if __name__ == '__main__':
    ceilings()
    long_runs()
    traces()
