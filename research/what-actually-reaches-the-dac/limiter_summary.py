"""Aggregate equal-time energy across excerpts after matching each track's RMS."""
import csv
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def summarize(rows):
    def col(key):
        return np.array([float(row[key]) for row in rows])

    duration = col('frames') / col('rate')
    clean_loud_time = sum(col('clean_loud_frames') / col('rate'))
    ref_energy = duration * col('ref_rms') ** 2
    residual = np.average(10 ** (col('matched_error_dbr') / 10), weights=ref_energy)
    return dict(excerpts=len(rows), tracks_clipped=int(sum(col('clipped_frames') > 0)),
                worst_peak_out=float(max(col('peak_out'))),
                clipped_seconds=sum(col('clipped_frames') / col('rate')),
                affected_time_pct=100 * sum(col('frames_gr_gt_0p1') / col('rate')) / sum(duration),
                clean_loud_reduced_pct=(100 * sum(col('clean_loud_reduced') / col('rate'))
                                        / clean_loud_time if clean_loud_time else ''),
                tracks_gr_gt_0p1=int(sum(col('frames_gr_gt_0p1') > 0)),
                max_gr_db=max(col('max_gr_db')),
                mean_gr_db=np.average(col('mean_gr_db'), weights=duration),
                median_rms_change_db=np.median(col('rms_change_db')),
                pooled_matched_error_dbr=10 * math.log10(residual) if residual else -math.inf,
                worst_excerpt_matched_error_dbr=max(col('matched_error_dbr')),
                worst_matched_error_peak_fs=max(col('matched_error_peak_fs')))


def main():
    groups = defaultdict(list)
    with (HERE / 'limiter-tracks.csv').open() as f:
        for row in csv.DictReader(f):
            groups[row['profile'], row['policy']].append(row)
    rows = [dict(profile=p, policy=s, **summarize(rows)) for (p, s), rows in groups.items()]
    with (HERE / 'limiter-summary.csv').open('w') as f:
        writer = csv.DictWriter(f, rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    main()
