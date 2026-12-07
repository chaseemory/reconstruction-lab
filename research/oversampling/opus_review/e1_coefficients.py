"""E1. Independent regeneration and structural checks of the stored coefficients.

Checks every *.f64 in phase1_filter_design/coefficients:
  symmetry, exact zeros on the copy phase, unit centre, the 2x-as-even-subset
  relation, exact (rational) per-phase DC sums and L1 norms.
Regenerates the primary sets with mpmath at 60 digits using an independently
written formula (Kaiser via the power series of I0) and compares bit for bit.
"""
from fractions import Fraction
from pathlib import Path
import json, sys
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / 'phase1_filter_design' / 'coefficients'
out = {}


def load(name):
    return np.fromfile(C / name, '<f8')


def i0_series(x):
    # I0(x) = sum ((x/2)^k / k!)^2 ; independent of mpmath.besseli
    t = mp.mpf(1); s = mp.mpf(1); q = (x / 2) ** 2; k = 0
    while True:
        k += 1
        t *= q / (k * k)
        s += t
        if t < s * mp.mpf(10) ** (-mp.mp.dps - 5):
            return s


def regen(n, l, beta):
    mp.mp.dps = 60
    m = (n - 1) // 2
    b = mp.mpf(beta)
    den = i0_series(b)
    h = np.empty(n)
    for j in range(m + 1):
        if j == 0:
            v = mp.mpf(1)
        elif j % l == 0:
            v = mp.mpf(0)
        else:
            x = mp.mpf(j) / l
            v = mp.sin(mp.pi * x) / (mp.pi * x) * i0_series(b * mp.sqrt(1 - (mp.mpf(j) / m) ** 2)) / den
        h[m + j] = h[m - j] = float(v)
    return h


for path in sorted(C.glob('*.f64')):
    name = path.stem
    h = load(path.name)
    parts = name.replace('strict-', '').split('-')
    l = int(parts[0][1:]); n = int(parts[1][1:])
    assert len(h) == n
    r = {}
    r['symmetric'] = bool(np.array_equal(h, h[::-1]))
    c = n // 2
    r['centre'] = float(h[c])
    if not name.startswith('strict'):
        z = h[c % l::l]
        expect = np.zeros_like(z); expect[(c - c % l) // l] = 1.0
        r['copy_phase_exact'] = bool(np.array_equal(z, expect))
        r['endpoints_are_structural_zeros'] = bool(h[0] == 0.0 and h[-1] == 0.0)
    # exact rational per-phase DC sums (each phase should sum to 1 ideally)
    fr = [Fraction(float(v)) for v in h]
    r['phase_dc_minus_1'] = [float(sum(fr[p::l]) - 1) for p in range(l)]
    r['phase_l1'] = [float(sum(abs(v) for v in fr[p::l])) for p in range(l)]
    r['total_l1_over_l'] = float(sum(abs(v) for v in fr) / l)
    out[name] = r

# 2x sets as even subsets of the 4x sets
subset = {}
for n4 in (8193, 16385, 32769):
    for b in (31, 35):
        p4 = C / f'L4-N{n4}-B{b}.f64'
        p2 = C / f'L2-N{(n4 - 1) // 2 + 1}-B{b}.f64'
        if p4.exists() and p2.exists():
            subset[f'{p2.stem} == {p4.stem}[::2]'] = bool(np.array_equal(load(p2.name), load(p4.name)[::2]))
out['subset'] = subset

# bitwise regeneration of the primary candidates
regenerated = {}
for (n, l, b) in [(16385, 4, 35), (16385, 4, 36), (8193, 4, 35), (8193, 2, 35)]:
    h = regen(n, l, b)
    s = load(f'L{l}-N{n}-B{b}.f64')
    d = np.flatnonzero(h != s)
    regenerated[f'L{l}-N{n}-B{b}'] = dict(mismatches=int(len(d)),
                                          max_ulps=int(max((abs(int(np.float64(h[i]).view(np.int64)) - int(np.float64(s[i]).view(np.int64))) for i in d), default=0)))
    # naive float64 generation, for the size of the error that high precision avoids
    m = (n - 1) // 2
    t = np.arange(n) - m
    w = np.i0(b * np.sqrt(np.maximum(0, 1 - (t / m) ** 2))) / np.i0(b)
    naive = np.sinc(t / l) * w
    naive[(t % l == 0) & (t != 0)] = 0
    naive[m] = 1.0
    regenerated[f'L{l}-N{n}-B{b}']['naive_fp64_l1_diff_over_l'] = float(np.abs(naive - s).sum() / l)
    regenerated[f'L{l}-N{n}-B{b}']['naive_fp64_max_abs_diff'] = float(np.abs(naive - s).max())
out['regenerated'] = regenerated
json.dump(out, open(Path(__file__).with_name('e1_coefficients.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
