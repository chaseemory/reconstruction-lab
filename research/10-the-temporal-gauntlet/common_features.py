"""Compare all historical candidates on exactly the same valid features, offsets and draws."""
from collections import defaultdict
import numpy as np
from banks import table
from fixtures import D, is_history
from observe import LABELS


def main():
    groups = defaultdict(list)
    for folder in ('cases', 'protected'):
        for path in sorted((D/folder).glob('*.npz')):
            shape, band, rate = path.stem.rsplit('-', 2)
            with np.load(path) as archive:
                k = archive['keys']
                mask = np.array([is_history(shape, int(band), int(o)) for o in k[:, 0]])
                if not np.any(mask):
                    continue
                k = k[mask]
                t = archive['timing'][mask, :, 0]
                names, views = archive['names'], archive['views']
            for bits in (24, 32):
                for j, view in enumerate(views):
                    m = (k[:,1] == bits) & (k[:,4] == j)
                    ix = {(o, design, seed): row for row, (o, _, design, seed, _) in zip(t[m], k[m])}
                    for o in np.unique(k[m, 0]):
                        for seed in (11, 97, 541):
                            groups[(rate, bits, view)].append(np.stack([
                                ix[o, idx, 0 if name in ('standard','nearest') else seed]
                                for idx, name in enumerate(names)]))
    rows = []
    for (rate, bits, view), values in groups.items():
        t = np.array(values)
        for j, feature in enumerate(LABELS):
            valid = np.isfinite(t[:, :, j]).all(axis=1)
            if not valid.any():
                continue
            z = t[valid, :, j]
            for design, total in zip(names, z.T):
                rows.append(dict(rate=rate, bits=bits, view=view, feature=feature, design=design,
                    requested=len(valid), shared_valid=int(valid.sum()), total_rms_s=np.sqrt(np.mean(total**2)),
                    incremental_rms_s=np.sqrt(np.mean((total-z[:,0])**2)), worst_s=np.max(np.abs(total))))
    table('common-features.csv',rows)

if __name__=='__main__':
    main()
