"""E4b. Round-to-nearest ensemble for beta 35 vs 36 at N=16385, L=4.

Each draw regenerates the 80-digit-equivalent filter at beta + delta with
|delta| <= 1e-4. The mathematical response changes by ~1e-21 (negligible),
but the binary64 round-to-nearest pattern is reshuffled. We report, for every
draw, the research's projected-Chebyshev-pulse residual energy/peak and the
stopband peak with the 11.5-bin guard, so the selection criteria can be
compared with their rounding-induced spread.
"""
import json, math
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy import fft, signal
import ddfft
from e4_temporal import projected_pulse_metrics, zero_phase

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / 'phase1_filter_design' / 'coefficients'
N, L = 16385, 4
MID = N // 2


def math_filter(beta):
    """Return (rtn binary64 h, residual h_math - h) at 40 digits."""
    mp.mp.dps = 40
    b = mp.mpf(beta)
    den = mp.besseli(0, b)
    h = np.zeros(N); tail = np.zeros(N)
    h[MID] = 1.0
    for j in range(1, MID + 1):
        if j % L == 0:
            continue
        x = mp.mpf(j) / L
        v = mp.sin(mp.pi * x) / (mp.pi * x) * mp.besseli(0, b * mp.sqrt(1 - (mp.mpf(j) / MID) ** 2)) / den
        d = float(v)
        h[MID + j] = h[MID - j] = d
        tail[MID + j] = tail[MID - j] = float(v - mp.mpf(d))
    return h, tail


SMALL = 131072  # research temporal grid
BIG = 1 << 20   # stopband screen grid (64 per prototype bin)
rng = np.random.default_rng(7)
res = {}
for beta in (35, 36):
    stored = np.fromfile(C / f'L4-N16385-B{beta}.f64', '<f8')
    hs, ts = math_filter(beta)
    assert np.array_equal(hs, stored)
    # unrounded-filter error on both grids (dd for the stored part)
    _, Es, _ = ddfft.zero_phase_error(stored, L, SMALL)
    Em_small = Es + zero_phase(ts, SMALL, L)
    fB, Eb, _ = ddfft.zero_phase_error(stored, L, BIG)
    Em_big = Eb + zero_phase(ts, BIG, L)
    stop_mask = fB >= .125 + 11.5 / 16384
    draws = []
    for i in range(40):
        delta = float(rng.uniform(-1e-4, 1e-4))
        h, t = math_filter(beta + delta)
        e_small = Em_small - zero_phase(t, SMALL, L)
        e_big = Em_big - zero_phase(t, BIG, L)
        pm = projected_pulse_metrics(e_small, L, SMALL)
        draws.append(dict(delta=delta, energy_db=pm['energy_db'], outer_db=pm['outer_db'],
                          stop_db=-20 * math.log10(np.max(np.abs(e_big[stop_mask])))))
    pm0 = projected_pulse_metrics(Es, L, SMALL)
    res[f'B{beta}'] = dict(stored=dict(energy_db=pm0['energy_db'], outer_db=pm0['outer_db'],
                                       stop_db=-20 * math.log10(np.max(np.abs(Eb[stop_mask])))),
                           unrounded=dict(stop_db=-20 * math.log10(np.max(np.abs(Em_big[stop_mask])))),
                           draws=draws)
    for key in ('energy_db', 'outer_db', 'stop_db'):
        v = np.array([d[key] for d in draws])
        res[f'B{beta}'][key + '_summary'] = dict(min=float(v.min()), median=float(np.median(v)), max=float(v.max()), sd=float(v.std()))
    print(beta, {k: v for k, v in res[f'B{beta}'].items() if k != 'draws'}, flush=True)
json.dump(res, open(Path(__file__).with_name('e4b_rtn_ensemble.json'), 'w'), indent=1)
