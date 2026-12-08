"""Run both ARM64 scheduling builds on the M1 and check the archived Pi baseline digest."""
from common_vi import *
import hashlib
import subprocess


def sha(array):
    return hashlib.sha256(array.tobytes()).hexdigest()


def main():
    library = TMP / 'a72-schedule.so'
    subprocess.run(['clang++', '-O3', '-ffp-contract=off', '-std=c++17', '-mcpu=cortex-a72',
                    '-dynamiclib', TMP/'variants.cpp', '-o', library], check=True)
    scheduled = ct.CDLL(str(library)).variant
    scheduled.argtypes = native().argtypes
    scheduled.restype = None
    archived = json.loads((R/'05-bandwidth-on-one-pi4-core/results/fingerprints.json').read_text())['9808']
    rows = []
    for profile, (k, _, _) in PROFILES.items():
        sig = lab.Signal('edge-rich', 23500)
        x = sig.grid(16*sig.L, 44)[0][::16]
        hist = x[(np.arange(k+len(x))-k//2) % len(x)]
        st = np.stack([hist, -hist], axis=1)
        st[k//2:k//2+4] = [(0.,-0.),(-0.,0.),(2.**-1022,-2.**-1022),(-1.,1.)]
        for factor in (2,4,8,16):
            c = bank(profile, factor)[4]
            for idx, method in enumerate(METHODS):
                a = np.empty((len(x)*factor, 2))
                b = np.empty_like(a)
                for kernel, out in [(native(), a), (scheduled, b)]:
                    kernel(idx, factor, k, st, c, out, len(x))
                    assert np.array_equal(out[::factor].view('u8'), st[k//2:k//2+len(x)].view('u8'))
                pi_digest = ''
                if (profile, factor, method) == ('Standard', 16, 'outside'):
                    assert sha(st) == archived['history_sha256'] and sha(c) == archived['lanes_sha256']
                    pi_digest = archived['pi4_sha256']
                    assert sha(a) == pi_digest
                rows.append(dict(profile=profile, f=factor, method=method, words=a.size, m1=sha(a),
                                 a72_schedule_on_m1=sha(b), differing=int(np.sum(a.view('u8')!=b.view('u8'))),
                                 archived_physical_pi4=pi_digest))
    save('crossbuild.csv', rows)


if __name__ == '__main__':
    main()
