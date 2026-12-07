"""E2. Independent passband/stopband verification of stored coefficients.

Method: double-double FFT (ddfft.py) on a grid offset by half a bin from the
research grid and twice as dense, so neither the arithmetic nor the sample
points are shared with the research's MPFR transform. Peaks are refined by
parabolic interpolation in each lobe; selected points are cross-checked by a
direct mpmath cosine sum. The 'math' response of the unrounded 80-digit filter
is obtained by adding the stored rounding tail (A_math = A_fp64 + A_tail).
Usage: e2_response.py NAME [grid_multiple]
"""
import json, sys, math
from pathlib import Path
import numpy as np
from scipy import fft
import ddfft

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / 'phase1_filter_design' / 'coefficients'
DB = 20 / math.log(10)


def peak(f, e, mask):
    idx = np.flatnonzero(mask)
    a = np.abs(e[idx])
    j = int(np.argmax(a)); k = idx[j]
    # parabolic refinement on |e| when the neighbours are inside the mask
    if 0 < j < len(idx) - 1:
        y0, y1, y2 = abs(e[k - 1]), abs(e[k]), abs(e[k + 1])
        den = y0 - 2 * y1 + y2
        d = 0.5 * (y0 - y2) / den if den != 0 else 0.0
        return float(f[k] + d * (f[1] - f[0])), float(y1 - 0.25 * (y0 - y2) * d)
    return float(f[k]), float(a[j])


def run(name, mult=128, guard_bins=11.5):
    h = np.fromfile(C / f'{name}.f64', '<f8')
    l = int(name.split('-')[0][1:]); n = len(h)
    m = 1 << int(round(math.log2(mult * (n - 1))))
    f, e, imag = ddfft.zero_phase_error(h, l, m, shift_half=True)
    res = dict(name=name, grid=m, offset='half-bin', max_imag=float(np.max(np.abs(imag))))
    g = guard_bins / (n - 1)
    ny = 0.5 / l
    pb = f <= ny - g
    sb = f >= ny + g
    pf, pv = peak(f, e, pb)
    sf, sv = peak(f, e, sb)
    res.update(pass_peak_linear=pv, pass_peak_freq=pf, pass_peak_db=DB * math.log1p(pv),
               stop_peak_linear=sv, stop_peak_freq=sf, attenuation_db=-DB * math.log(sv),
               stop_mean_square=float(np.mean(e[sb] ** 2)),
               pass_mean_square=float(np.mean(e[pb] ** 2)))
    # spot-check the dd grid against direct mpmath sums at the two peaks
    chk = []
    for fq in (pf, sf, float(f[np.flatnonzero(pb)[len(np.flatnonzero(pb)) // 3]])):
        d = float(ddfft.direct_error(h, l, fq))
        k = int(round(fq * m - 0.5))
        chk.append(dict(freq=fq, direct=d))
    res['direct_checks'] = chk
    # grid-point agreement check (exact grid frequency)
    k = int(np.flatnonzero(sb)[100])
    res['grid_vs_direct'] = dict(freq=float(f[k]), grid=float(e[k]), direct=float(ddfft.direct_error(h, l, float(f[k]))))
    tail_path = C / f'{name}.tail'
    if tail_path.exists():
        t = np.fromfile(tail_path, '<f8')
        z = np.zeros(m, dtype=complex)
        tt = np.arange(n) - n // 2
        z[tt % m] = t * np.exp(-1j * np.pi * tt / m)
        at = fft.fft(z).real[: m // 2 + 1] / l
        em = e + at
        mpf, mpv = peak(f, em, pb)
        msf, msv = peak(f, em, sb)
        res.update(math_pass_peak_linear=mpv, math_stop_peak_linear=msv,
                   math_attenuation_db=-DB * math.log(msv),
                   rounding_only_peak=float(np.max(np.abs(at[sb]))),
                   rounding_only_rms=float(np.sqrt(np.mean(at[sb] ** 2))))
    np.save(ddfft.CACHE / f'E-{name}-{m}.npy', e)
    return res


if __name__ == '__main__':
    name = sys.argv[1]
    mult = int(sys.argv[2]) if len(sys.argv) > 2 else 128
    r = run(name, mult)
    out = Path(__file__).with_name('e2_response.jsonl')
    with out.open('a') as fh:
        fh.write(json.dumps(r) + '\n')
    print(json.dumps(r, indent=1))
