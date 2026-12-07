"""Keep every single-sided residual bin and plot maxima in adjacent 1 kHz bands."""
from figures import C, plt, save
from lab import D, SR, Signal, np, render


def run():
    fig, axes = plt.subplots(2, 1, figsize=(8.8, 6.1), sharex=True, layout='constrained')
    spectra = {}
    edges = np.arange(385) * 1000
    for ax, (shape, band) in zip(axes, [('asymmetric', 23500), ('edge-burst', 23990)]):
        signal = Signal(shape, band)
        high, low = signal.grid(16 * signal.L, 44)
        frequency = np.fft.rfftfreq(len(high), 1 / (16 * SR))
        spectra[shape + '_hz'] = frequency
        groups = np.minimum(np.searchsorted(edges, frequency, side='right') - 1, len(edges) - 2)
        for k, color in zip((4096, 65536), C):
            y = render(k, high[::16], 'wings')
            error = (y - high) - low
            amplitude = abs(np.fft.rfft(error)) / len(error)
            amplitude[1:-1] *= 2
            spectra[f'{shape}_{k}_peak_fs'] = amplitude
            power = amplitude ** 2
            power[1:-1] /= 2
            assert np.isclose(np.sum(power), np.mean(error ** 2), rtol=1e-13, atol=0)
            maxima = np.zeros(len(edges) - 1)
            np.maximum.at(maxima, groups, amplitude)
            ax.semilogy((edges[1:] + edges[:-1]) / 2000, maxima, color=color,
                        label=f'{16*k+1:,} taps', linewidth=1)
        ax.axvline(24, color='0.4', linestyle=':', linewidth=1)
        ax.set_title(f'{band:,} Hz {shape} packet')
        ax.set_ylabel('Largest line (FS peak)')
    axes[0].legend()
    axes[-1].set_xlabel('Output frequency (kHz), grouped in 1 kHz bands')
    fig.suptitle('Spectrum of the measured signed error · dotted line at input Nyquist')
    save(fig, 'spectrum')
    np.savez_compressed(D / 'spectrum-data.npz', **spectra)


if __name__ == '__main__':
    run()
