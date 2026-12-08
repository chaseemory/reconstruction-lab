"""Clean and over-ceiling bursts followed by a clean transient at several gaps."""
import csv
from pathlib import Path

import numpy as np

from limiter import limiter_reduction

RATE = 192000
rows = []
for drive_db in (-1, 1, 3, 6):
    for gap_ms in (5, 25, 100, 300, 400):
        stereo = np.zeros((RATE // 2, 2))
        length = round(.004 * RATE)
        # Windowed 1 kHz bursts, normalized to the specified peak.
        t = np.arange(length) / RATE
        burst = np.sin(2 * np.pi * 1000 * t) * np.hanning(length)
        burst /= abs(burst).max()
        first = round(.040 * RATE)
        second = first + length + round(gap_ms * RATE / 1000)
        stereo[first:first + length, 0] = burst * 10 ** (drive_db / 20)
        stereo[second:second + length, 1] = burst * 10 ** (-6 / 20)
        peak = abs(stereo).max(axis=1)
        reduction = limiter_reduction(peak, RATE)
        out = stereo * (10 ** (-reduction / 20))[:, None]
        assert abs(out).max() <= 1 + 1e-12
        if drive_db < 0:
            assert np.array_equal(out, stereo)
        clean_slice = out[second:second + length, 1]
        rows.append(dict(first_peak_dbfs=drive_db, silent_gap_ms=gap_ms,
                         second_peak_change_db=20 * np.log10(abs(clean_slice).max() / abs(stereo[:, 1]).max()),
                         second_peak_change_fixed_clean_pad_db=-max(0, drive_db)))
with (Path(__file__).resolve().parent / 'limiter-transients.csv').open('w') as f:
    writer = csv.DictWriter(f, rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
