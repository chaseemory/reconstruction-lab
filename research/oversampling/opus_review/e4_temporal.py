"""E4. Temporal residual checks.

Part A: bandwidth of the research's Chebyshev probe relative to the matched
        controls' pass edge, and matched equiripple/Kaiser comparisons under
        stimuli that do and do not excite the region near the pass edge.
Part B: sensitivity of the beta=35 vs beta=36 'projected pulse' residual
        energy (the basis for preferring beta=35) to the choice among equally
        valid binary64 roundings of the same mathematical filter, and the
        same metric on the unrounded (80-digit) filters.
"""
import json, math
from pathlib import Path
import numpy as np
from scipy import signal, fft, optimize
import ddfft

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / 'phase1_filter_design' / 'coefficients'
db = lambda v: 20 * math.log10(max(v, 1e-300))
out = {}


def zero_phase(h, size, l):
    """float64 zero-phase response / l on an integer grid (adequate >= -250 dB)."""
    z = np.zeros(size)
    z[:len(h)] = h / l
    return fft.rfft(np.roll(z, -(len(h) // 2))).real


def metrics(R, size, fs, m, ideal):
    t = fft.fftshift(fft.irfft(R, size))
    lag = np.abs(np.arange(size) - size // 2)
    outer = lag > m // 2
    k = np.argmax(np.where(outer, abs(t), 0))
    power = t * t
    energy = np.cumsum(np.bincount(lag, weights=power))
    return dict(outer_db=db(abs(t[k])), lag_ms=float(lag[k] * 1000 / fs),
                energy_db=db(np.linalg.norm(t) / np.linalg.norm(ideal)),
                e95_ms=float(np.searchsorted(energy, energy[-1] * .95) * 1000 / fs))


# ---------- Part B helpers ----------
def dd_error_grid(h, l, size):
    fgrid, e, _ = ddfft.zero_phase_error(h, l, size)
    return e


def projected_pulse_metrics(E, l, size):
    fs = 48000 * l
    m = round(.00027 * fs) | 1
    fg = np.arange(size // 2 + 1) / size
    Xp = np.abs(zero_phase(signal.windows.chebwin(m, 140), size, 1))
    edge = .5 / l - 11.5 / 16384
    Xp[fg > edge] = 0
    ny = size // (2 * l); Xp[ny] = 0
    ideal = fft.irfft(Xp, size); sc = np.max(abs(ideal)); Xp /= sc; ideal /= sc
    return metrics(Xp * E, size, fs, m, ideal)




def main():
    global X, f, size
    # ---------- Part A ----------
    l = 2; edge = .22; hi = .28; fs = 96000
    size = 1 << 16
    f = np.arange(size // 2 + 1) / size
    m = round(.00027 * fs) | 1
    cheb = signal.windows.chebwin(m, 140)
    X = np.abs(zero_phase(cheb, size, 1)); X /= X[0]
    above = f[20 * np.log10(np.maximum(X, 1e-300)) > -140]
    out['probe'] = dict(taps=m, fs=fs, last_freq_above_minus140dB_hz=float(above.max() * fs),
                        pass_edge_hz=edge * fs,
                        probe_level_at_pass_edge_db=float(20 * np.log10(np.max(X[(f > edge - .01) & (f <= edge)]))))


    def matched_pair(remez_n):
        eq = l * signal.remez(remez_n, [0, edge, hi, .5], [1, 0], fs=1, grid_density=64)
        def peaks(h):
            r = zero_phase(h, 65536, l); ff = np.arange(len(r)) / 65536
            return np.max(abs(r[ff <= edge] - 1)), np.max(abs(r[ff >= hi]))
        ep, es = peaks(eq)
        best = None
        for n in range(remez_n - 8, remez_n + 77, 4):
            def obj(beta):
                t = np.arange(n) - (n - 1) / 2
                h = np.sinc(t / l) * np.kaiser(n, beta)
                h[(t % l == 0) & (t != 0)] = 0
                pe, se = peaks(h)
                return max(abs(np.log(pe / ep)), abs(np.log(se / es)))
            scan = np.arange(5, 17, .25); j = np.argmin([obj(b) for b in scan])
            r = optimize.minimize_scalar(obj, bounds=(scan[j] - .25, scan[j] + .25), method='bounded')
            if best is None or r.fun < best[0]:
                best = (r.fun, n, r.x)
        _, n, beta = best
        t = np.arange(n) - (n - 1) / 2
        hk = np.sinc(t / l) * np.kaiser(n, beta); hk[(t % l == 0) & (t != 0)] = 0
        return eq, hk, n, beta


    def stimuli():
        """Spectra (zero-phase magnitude on the grid) normalised later."""
        s = {}
        s['cheb140 (research probe)'] = X.copy()
        s['flat to pass edge'] = np.ones_like(f)
        s['pink (1/f power) to pass edge'] = 1 / np.sqrt(np.maximum(f, 1 / size))
        # Gaussian tone-burst spectra centred at fractions of the pass edge
        for c in (0.5, 0.8, 0.9, 0.95, 0.98):
            fc = c * edge
            s[f'burst at {fc * fs / 1000:.2f} kHz (sigma 300 Hz)'] = np.exp(-0.5 * ((f - fc) / (300 / fs)) ** 2)
        return s


    pairs = {}
    for remez_n in (85, 141):
        eq, hk, n, beta = matched_pair(remez_n)
        Ee = zero_phase(eq, size, l); Ek = zero_phase(hk, size, l)
        Ee[f <= .25] -= 1; Ek[f <= .25] -= 1
        ripple_profile = {}
        for frac in (.25, .5, .75, .9, .97, 1.0):
            band = (f <= frac * edge) & (f >= (frac - .03) * edge)
            ripple_profile[f'{frac:.2f}'] = (float(np.max(abs(Ee[band]))), float(np.max(abs(Ek[band]))))
        rows = {}
        for name, S in stimuli().items():
            Xs = S.copy(); Xs[f > edge] = 0
            ideal = fft.irfft(Xs, size); sc = np.max(abs(ideal)); Xs /= sc; ideal /= sc
            me = metrics(Xs * Ee, size, fs, m, ideal)
            mk = metrics(Xs * Ek, size, fs, m, ideal)
            rows[name] = dict(equiripple=me, kaiser=mk,
                              kaiser_advantage_outer_db=me['outer_db'] - mk['outer_db'],
                              kaiser_advantage_energy_db=me['energy_db'] - mk['energy_db'])
        pairs[f'remez-{remez_n} vs kaiser-{n} beta {beta:.4f}'] = dict(ripple_profile_eq_vs_kaiser=ripple_profile, stimuli=rows)
    out['matched_pairs'] = pairs

    size = 131072
    rng = np.random.default_rng(20261206)
    partB = {}
    for beta in (35, 36):
        name = f'L4-N16385-B{beta}'
        h = np.fromfile(C / f'{name}.f64', '<f8')
        E = dd_error_grid(h, 4, size)
        base = projected_pulse_metrics(E, 4, size)
        # exact tail of the 80-digit filter (stored for beta 35; regenerated for 36)
        tp = C / f'{name}.tail'
        if tp.exists():
            tail = np.fromfile(tp, '<f8')
        else:
            import mpmath as mp
            mp.mp.dps = 60
            n = len(h); mid = n // 2; tail = np.zeros(n)
            b = mp.mpf(beta); den = mp.besseli(0, b)
            for j in range(1, mid + 1):
                if j % 4:
                    x = mp.mpf(j) / 4
                    v = mp.sin(mp.pi * x) / (mp.pi * x) * mp.besseli(0, b * mp.sqrt(1 - (mp.mpf(j) / mid) ** 2)) / den
                    tail[mid + j] = tail[mid - j] = float(v - mp.mpf(h[mid + j]))
        At = zero_phase(tail, size, 4)
        unrounded = projected_pulse_metrics(E + At, 4, size)
        # ensemble of other faithful roundings: move a random half of the
        # (symmetric pairs of) nonzero non-centre coefficients to the other
        # binary64 neighbour of the exact value. Every member has |error| < 1 ulp.
        n = len(h); mid = n // 2
        js = np.array([j for j in range(1, mid + 1) if h[mid + j] != 0])
        ens = []
        for trial in range(40):
            pick = js[rng.random(len(js)) < .5]
            dh = np.zeros(n)
            other = np.nextafter(h[mid + pick], np.where(tail[mid + pick] > 0, np.inf, -np.inf))
            dh[mid + pick] = other - h[mid + pick]
            dh[mid - pick] = dh[mid + pick]
            Ed = E + zero_phase(dh, size, 4)
            mm = projected_pulse_metrics(Ed, 4, size)
            # stopband peak of the perturbed set on this grid (coarse, for context)
            fg = np.arange(size // 2 + 1) / size
            stop = np.max(abs(Ed[fg >= .125 + 11.5 / 16384]))
            ens.append(dict(energy_db=mm['energy_db'], outer_db=mm['outer_db'], stop_db=-db(stop)))
        e = np.array([x['energy_db'] for x in ens]); o = np.array([x['outer_db'] for x in ens]); s = np.array([x['stop_db'] for x in ens])
        partB[name] = dict(stored=base, unrounded=unrounded,
                           faithful_rounding_ensemble=dict(n=len(ens),
                               energy_db=[float(e.min()), float(np.median(e)), float(e.max())],
                               outer_db=[float(o.min()), float(np.median(o)), float(o.max())],
                               grid_stop_db=[float(s.min()), float(np.median(s)), float(s.max())]))
    out['beta_selection_sensitivity'] = partB
    json.dump(out, open(Path(__file__).with_name('e4_temporal.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))

if __name__ == '__main__':
    main()
