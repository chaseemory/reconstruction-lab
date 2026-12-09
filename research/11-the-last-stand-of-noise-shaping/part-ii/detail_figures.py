"""Near-edge stream differences and isolated-pulse residuals from the archived measurements."""
from itertools import combinations
from figures import ALL, COL, PROFILES, HERE, db, fig, finish, line, np, weight_for


def pairwise():
    fs = 768000
    with np.load(HERE / 'stream-results/768000-32/density.npz') as data:
        f = data['frequency']
        plot, axes = fig(2, 3, 'Near the source edge · differences between delivered streams · 768 kHz, 32 bits')
        for ax, (first, second) in zip(axes.flat, combinations(PROFILES, 2)):
            power = data[f'multitone_pair_{first}_{second}_shared']
            for view, style in [('full', '-'), ('protected-audio', '--'), ('protected-source', ':')]:
                weight = weight_for(view, f, fs)
                visible = (f < 35000) & (weight > 0)
                ax.plot(f[visible] / 1000, db(power[visible] * weight[visible]),
                        style, label=view, linewidth=1.3)
            ax.set(xlabel='Frequency (kHz)', ylabel='Difference PSD (dBFS/Hz)',
                   title=f'{first} / {second}', ylim=(-360, -220), xlim=(0, 35))
        finish(plot, 'pairwise-source-detail')


def isolated():
    plot, axes = fig(2, 3, 'Isolated 20 kHz pulse · 768 kHz, 32 bits · RMS across local frames and seeds')
    with np.load(HERE / 'isolated-views.npz') as data:
        for ax, view in zip(axes.flat, ('full','protected-source','protected-audio','lp40','lp55','lp120')):
            for name in ALL:
                values = data[f'{name}_{view}']
                position_ms = ((np.arange(len(values)) + .5) * 32 - 8192 - 44 / 16) / 768
                line(ax, position_ms, db(values ** 2), name, lw=.9)
            ax.set(xlabel='Time relative to pulse center (ms)', ylabel='Local RMS (dBFS)', title=view)
        finish(plot, 'isolated-pulse')


if __name__ == '__main__':
    pairwise()
    isolated()
