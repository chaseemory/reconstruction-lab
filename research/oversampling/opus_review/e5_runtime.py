"""E5. Exhaustive runtime-arithmetic check of the research kernel (verbatim copy)
against a double-double reference, plus block-size invariance and the
sum/difference prototype.

Every output sample of every signal is compared (the research sampled 196 per
signal). The reference is the causal zero-insertion convolution
y[L i + p] = sum_j h[p + L j] x[i - j] with exact products (Dekker) and
double-double accumulation, error < 1e-30 relative to sum |h x|.
"""
import json, subprocess, hashlib, math
from pathlib import Path
import numpy as np
from scipy import signal
from ddfft import two_prod, dd_add, two_sum

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
C = ROOT / 'phase1_filter_design' / 'coefficients'
BIN = '/private/tmp/claude-501/s/614633686666/scratchpad/kt/release/review-kernels'
WORK = Path('/private/tmp/claude-501/s/614633686666/scratchpad/e5')
WORK.mkdir(exist_ok=True)


def corpus(h, l, frames=8192, fs=48000):
    rng = np.random.default_rng(1206)
    t = np.arange(frames) / fs
    pink = np.cumsum(rng.standard_normal(frames))  # brown; whitened below
    w = rng.standard_normal(frames)
    W = np.fft.rfft(w); fr = np.fft.rfftfreq(frames, 1 / fs); W[1:] /= np.sqrt(fr[1:]); W[0] = 0
    pink = np.fft.irfft(W, frames); pink *= .9 / np.max(abs(pink))
    k = (len(h) - 1) // l
    c2 = h[l // 2::l][::-1]  # half phase, oldest first
    c1 = h[1::l][::-1]
    sig = {
        'white noise ±1': rng.uniform(-1, 1, frames),
        'pink noise 0.9 peak': pink,
        'multitone': sum(np.sin(2 * np.pi * f * t + p) / 5 for f, p in [(63, 0), (995, 1), (4300, 2), (12000, 3), (23800, 4)]),
        'tone 23.9 kHz 0.99': .99 * np.sin(2 * np.pi * 23900 * t),
        'log sweep 20 Hz-23.99 kHz': signal.chirp(t, 20, t[-1], 23990, method='logarithmic'),
        # adversarial: aligned with the half phase / phase 1 signs (max |y|)
        'sign-matched half phase': np.resize(np.sign(c2[::-1]) * np.where(np.sign(c2[::-1]) == 0, 0, 1), frames),
        'sign-matched phase 1': np.resize(np.sign(c1[::-1]), frames),
        # adversarial cancellation: outer taps sign-matched (large running sum),
        # central 9 taps chosen to cancel it so the phase-1 output is near zero
        'cancellation phase 1': None,
    }
    # build the cancellation vector on one window, then repeat it
    win = np.sign(c1[::-1]).astype(float)       # x[i-j] aligned with c1[j] (newest first)
    cc = c1[::-1]
    mid = len(cc) // 2
    partial = np.dot(cc, win) - np.dot(cc[mid - 4:mid + 5], win[mid - 4:mid + 5])
    central = cc[mid - 4:mid + 5]
    win[mid - 4:mid + 5] = -np.sign(central) * min(1.0, abs(partial) / np.sum(abs(central)))
    sig['cancellation phase 1'] = np.resize(win, frames)
    out = {}
    for name, s in sig.items():
        s = np.asarray(s, float)
        out[name] = np.stack([s, np.roll(s, 41)], axis=1)
    return out


def reference(h, l, x):
    """dd reference outputs for all phases, both channels. x: (frames,2)."""
    k = (len(h) - 1) // l
    total = len(x) + k
    xp = np.zeros((total + k + 1, 2)); xp[k + 1:k + 1 + len(x)] = x  # x[i-j] with zero history
    yh = np.zeros((total * l, 2)); yl = np.zeros((total * l, 2))
    for p in range(l):
        c = h[p::l]
        sh = np.zeros((total, 2)); sl = np.zeros((total, 2))
        for j, cj in enumerate(c):
            if cj == 0.0:
                continue
            seg = xp[k + 1 - j:k + 1 - j + total]
            ph, pl = two_prod(seg, np.full_like(seg, cj))
            sh, sl = dd_add(sh, sl, ph, pl)
        yh[p::l] = sh; yl[p::l] = sl
    return yh, yl


def run_kernel(coef, l, kind, x, blocks):
    inp = WORK / 'in.f64'; out = WORK / f'out-{kind}.f64'
    x.astype('<f8').tofile(inp)
    subprocess.run([BIN, 'stream', str(coef), str(l), kind, str(inp), blocks, str(out)], check=True)
    return np.fromfile(out, '<f8').reshape(-1, 2)


def errors(y, rh, rl):
    e = (y - rh) - rl
    ulp = np.spacing(np.maximum(abs(rh), 1e-300))
    return e, abs(e) / ulp


results = {}
for name, l in (('L4-N16385-B35', 4), ('L2-N8193-B35', 2)):
    coef = C / f'{name}.f64'
    h = np.fromfile(coef, '<f8')
    sigs = corpus(h, l)
    res = {}
    for sname, x in sigs.items():
        rh, rl = reference(h, l, x)
        y = run_kernel(coef, l, 's4', x, '32')
        assert y.shape == rh.shape
        e, u = errors(y, rh, rl)
        # copy phase bit-exactness
        k = (len(h) - 1) // l
        copy = y[0::l][k // 2:k // 2 + len(x)]
        row = dict(max_abs_err=float(np.max(abs(e))), rms_err=float(np.sqrt(np.mean(e * e))),
                   max_err_ulps_of_output=float(np.max(u[abs(rh) > 1e-3])) if np.any(abs(rh) > 1e-3) else None,
                   p999_err_ulps=float(np.quantile(u[abs(rh) > 1e-3], .999)) if np.any(abs(rh) > 1e-3) else None,
                   max_abs_output=float(np.max(abs(rh))),
                   copy_bit_exact=bool(np.array_equal(copy.view('u8'), x.view('u8'))),
                   samples=int(e.size))
        # ragged callback pattern must be bit-identical
        y2 = run_kernel(coef, l, 's4', x, '7,1,32,13,2,31,5')
        row['ragged_blocks_bit_identical'] = bool(np.array_equal(y.view('u8'), y2.view('u8')))
        if l == 4:
            ys = run_kernel(coef, l, 'sd4', x, '32')
            es, us = errors(ys, rh, rl)
            row['sd4_max_abs_err_vs_stored_filter'] = float(np.max(abs(es)))
            row['sd4_rms_err_vs_stored_filter'] = float(np.sqrt(np.mean(es * es)))
            row['sd4_copy_and_half_phase_identical_to_s4'] = bool(np.array_equal(ys[0::4].view('u8'), y[0::4].view('u8')) and np.array_equal(ys[2::4].view('u8'), y[2::4].view('u8')))
        res[sname] = row
        print(name, sname, {a: (round(b, 3) if isinstance(b, float) and b > 1e-3 else b) for a, b in row.items()}, flush=True)
    results[name] = res
json.dump(results, open(HERE / 'e5_runtime.json', 'w'), indent=1)
