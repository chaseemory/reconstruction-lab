"""Compare post-reconstruction stereo gain policies on aligned N×2 excerpts."""
import argparse
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROFILES = ('flat', 'tonal', 'corrective', 'corrective_eq', 'mild_cut')
PADS = (0, 1, 2, 3, 6)
TOL = 1e-12


def db(amplitude):
    return 20 * math.log10(amplitude) if amplitude > 0 else -math.inf


def limiter_reduction(peak, rate):
    """dB of reduction. Each interpolated endpoint protects both adjacent blocks."""
    block = round(rate * .001)
    starts = np.arange(0, len(peak), block)
    caps = 20 * np.log10(np.maximum(1, np.maximum.reduceat(peak, starts)))
    ends = np.minimum(starts + block, len(peak))
    edges = np.maximum(np.r_[caps[0], caps], np.r_[caps, caps[-1]])
    for i, size in enumerate(ends - starts):
        edges[i + 1] = max(edges[i + 1], edges[i] - 20 * size / rate)
    return np.interp(np.arange(len(peak)), np.r_[starts, len(peak)], edges)


def metrics(x, peak, gain, ref_power):
    # A fixed scalar cancels in RMS matching. Work in input units for a fixed
    # pad, so a clean pad gives an exactly zero waveform residual.
    if np.isscalar(gain):
        clipped = peak > (1 + TOL) / gain
        y = np.clip(x, -1 / gain, 1 / gain)
        output_gain = gain
    else:
        clipped = peak * gain > 1 + TOL
        y = np.clip(x * gain[:, None], -1, 1)
        output_gain = 1.
    power = np.mean(y * y)
    match = math.sqrt(ref_power / power) if power else 1.
    error = y * match - x
    return dict(ref_rms=float(math.sqrt(ref_power)), clipped_frames=int(clipped.sum()), peak_out=float(abs(y).max() * output_gain),
                rms_change_db=db(output_gain / match),
                matched_error_dbr=db(math.sqrt(np.mean(error * error) / ref_power)) if ref_power else -math.inf,
                matched_error_peak_fs=float(abs(error).max()))


def analyze(x, rate):
    peak = np.max(abs(x), axis=1)
    top = float(peak.max())
    ref_power = np.mean(x * x)
    clean_loud = (peak >= 0.5) & (peak <= 1)
    clean_loud_count = int(clean_loud.sum())
    for name, pad in [(f'pad{n}', n) for n in PADS] + [('clip_specific_pad', max(0., db(top)))]:
        gain = 10 ** (-pad / 20)
        yield dict(policy=name, max_gr_db=pad, mean_gr_db=pad, clean_loud_frames=clean_loud_count,
                   clean_loud_reduced=clean_loud_count if pad > .1 else 0, frames_gr_gt_0p1=len(x) if pad > .1 else 0,
                   **metrics(x, peak, gain, ref_power))
    gr = limiter_reduction(peak, rate)
    gain = 10 ** (-gr / 20)
    stats = metrics(x, peak, gain, ref_power)
    assert stats['clipped_frames'] == 0
    yield dict(policy='limiter', max_gr_db=float(gr.max()), mean_gr_db=float(gr.mean()),
               clean_loud_frames=clean_loud_count, clean_loud_reduced=int((clean_loud & (gr > .1)).sum()),
               frames_gr_gt_0p1=int((gr > .1).sum()), **stats)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--output', type=Path, default=HERE / 'limiter-tracks.csv')
    args = parser.parse_args()
    with (HERE.parent / '01-from-pre-echo-to-a-pi-filter/review-follow-up/program-peaks.csv').open() as f:
        rates = {int(row['id']): 4 * int(row['rate']) for row in csv.DictReader(f)}
    rows = []
    for profile in PROFILES:
        for idx in sorted(rates):
            path = args.root / profile / f'{idx:03d}.npy'
            rate = rates[idx]
            x = np.load(path, mmap_mode='r')
            assert x.ndim == 2 and x.shape[1] == 2 and x.dtype == np.float64
            for row in analyze(x, rate):
                rows.append(dict(profile=profile, id=idx, rate=rate, frames=len(x), **row))
    clip_specific = [row for row in rows if row['policy'] == 'clip_specific_pad']
    if rows:
        corpus_pad = max(row['max_gr_db'] for row in clip_specific)
        for profile in PROFILES:
            group = [row for row in clip_specific if row['profile'] == profile]
            if not group:
                continue
            profile_pad = max(row['max_gr_db'] for row in group)
            for base in group:
                for name, pad in [('profile_clean_pad', profile_pad), ('corpus_clean_pad', corpus_pad)]:
                    rows.append(dict(base, policy=name, max_gr_db=pad, mean_gr_db=pad,
                                     frames_gr_gt_0p1=base['frames'] if pad > .1 else 0,
                                     clean_loud_reduced=base['clean_loud_frames'] if pad > .1 else 0,
                                     peak_out=base['peak_out'] * 10 ** ((base['max_gr_db'] - pad) / 20),
                                     rms_change_db=-pad, clipped_frames=0, matched_error_dbr=-math.inf,
                                     matched_error_peak_fs=0.))
        with args.output.open('w') as f:
            writer = csv.DictWriter(f, rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)


if __name__ == '__main__':
    main()
