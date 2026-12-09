"""Rank defined measurements separately and retain sample counts for correspondence."""
from collections import defaultdict
from pathlib import Path
import csv
import math
from paths import D
from banks import table


def main():
    groups = defaultdict(list)
    for name in ('waveform', 'timing'):
        with (D / (name + '-summary.csv')).open() as source:
            for r in csv.DictReader(source):
                if r['design'] == 'standard':
                    continue
                common = tuple(r[k] for k in ('rate', 'bits', 'view', 'cohort', 'stage'))
                if name == 'waveform':
                    for metric, units in (('equal_case_rms_dbfs', 'dBFS'), ('pre_peak', 'FS'), ('post_peak', 'FS'),
                                          ('pre_energy', 'FS^2 s'), ('post_energy', 'FS^2 s')):
                        groups[common + (metric, units)].append((float(r[metric]), r['design'], r['records']))
                elif r['matched'] != '0':
                    groups[common + (r['feature'] + '_rms', 's')].append((float(r['rms_s']), r['design'], r['matched']))
    rows = []
    for coords, values in sorted(groups.items()):
        for i, (value, design, count) in enumerate(sorted(values), 1):
            if math.isfinite(value):
                row = dict(zip(('rate', 'bits', 'view', 'cohort', 'stage', 'metric', 'units'), coords))
                rows.append(dict(**row, measured_rank=i, design=design, value=value, observations=count))
    table('rankings.csv', rows)

if __name__ == '__main__':
    main()
