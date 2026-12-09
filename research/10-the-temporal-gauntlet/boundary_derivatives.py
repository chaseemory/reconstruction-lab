"""Bound the guarded derivative RMS sensitivity to the periodic Standard extension."""
from fixtures import init_large, jobs, protected_case, standard, stimulus, transfer
from observe import fft, np, real_series, series
from banks import table


def main():
    init_large()
    rows = []
    for (shape, band), offsets in jobs().items():
        source = stimulus(shape, band)
        period = 16 * source.L
        for guard, prefix in ((3072, 'interior'), (24576, 'protected')):
            if (2 * guard) % period == 0:
                continue
            length = period + 2 * guard
            native_indices = (np.arange(length) - guard) % period
            for rate in (705600, 768000):
                original_hz = fft.rfftfreq(period, 1 / rate)
                extended_hz = fft.rfftfreq(length, 1 / rate)
                for offset in sorted(offsets):
                    if prefix == 'protected' and not protected_case(shape, band, offset):
                        continue
                    hi, lo = source.grid(period, offset)
                    error = (standard(hi[::16].copy()) - hi) - lo
                    for suffix in ('audio', 'source'):
                        view = prefix + '-' + suffix
                        spectrum = series(error) * transfer(view, original_hz, rate)
                        projected = real_series(spectrum, period)
                        extended = series(projected[native_indices])
                        for order in (1, 2):
                            true_derivative = real_series(spectrum * (2j*np.pi*original_hz)**order, period)
                            wrapped = real_series(extended * (2j*np.pi*extended_hz)**order, length)
                            difference = wrapped[guard:guard+period] - true_derivative
                            rows.append(dict(shape=shape, band=band, rate=rate, offset=offset, view=view,
                                derivative=order, rms_difference=np.sqrt(np.mean(difference**2)),
                                peak_difference=np.max(abs(difference)), true_rms=np.sqrt(np.mean(true_derivative**2))))
    table('boundary-derivatives.csv', rows)

if __name__ == '__main__':
    main()
