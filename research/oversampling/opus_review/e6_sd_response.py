"""E6. Response of the effective prototype implied by the sum/difference
kernel's rounded p=c1+c3 and q=c1-c3 (sd.rs), compared with the stored set."""
import json, math, sys
from pathlib import Path
import numpy as np
from scipy import fft
import ddfft
C = Path(__file__).resolve().parents[1] / 'phase1_filter_design' / 'coefficients'
h = np.fromfile(C / 'L4-N16385-B35.f64', '<f8')
eff = np.fromfile(sys.argv[1], '<f8').reshape(-1, 2)
d = (eff[:, 0] - h) + eff[:, 1]          # exact enough: |d| ~ 1e-17
n = len(h); m = 1 << 21
f, e, _ = ddfft.zero_phase_error(h, 4, m, shift_half=True)
z = np.zeros(m, dtype=complex); t = np.arange(n) - n // 2
z[t % m] = d * np.exp(-1j * np.pi * t / m)
de = fft.fft(z).real[: m // 2 + 1] / 4
g = 11.5 / (n - 1)
pb = f <= .125 - g; sb = f >= .125 + g
r = dict(changed_taps=int(np.count_nonzero(d)), max_coeff_change=float(abs(d).max()),
         stored_stop_db=-20 * math.log10(abs(e[sb]).max()), sd_stop_db=-20 * math.log10(abs(e[sb] + de[sb]).max()),
         stored_pass_linear=float(abs(e[pb]).max()), sd_pass_linear=float(abs(e[pb] + de[pb]).max()))
print(r); json.dump(r, open(Path(__file__).with_name('e6_sd_response.json'), 'w'), indent=1)
