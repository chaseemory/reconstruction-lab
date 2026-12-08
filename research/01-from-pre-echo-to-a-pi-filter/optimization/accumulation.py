"""Compare measured Mac kernel cost and measured error at equal length and beta."""
import csv
import random
import statistics
import subprocess

from summarize import D, K, R, csvrows


def main():
    length = 16385
    kernels = ['scalar', 'fma', 'wide', 'tap', 't8', 'w4', 'w8', 'kahan']
    corpus = csvrows(K / f'accuracy-mac-L4-N{length}.csv')
    cases = kernels * 3
    random.Random(464).shuffle(cases)
    timings = {kind: [] for kind in kernels}
    for kind in cases:
        result = subprocess.check_output([
            K / 'target/release/isolated', D / f'coefficients/L4-N{length}-B31.f64',
            '4', '32', kind, '600'], text=True)
        timings[kind].append(float(result.strip().split(',')[5]))
    with (R / 'accumulation-frontier.csv').open('w', newline='') as out:
        writer = csv.writer(out)
        writer.writerow(['kernel','n','factor','beta','host','input_block','blocks_per_repeat',
                         'trial1_us','trial2_us','trial3_us','median_us','music_peak','noise_peak','sign_peak'])
        for kind in kernels:
            error = {r['signal']: float(r['peak_abs']) for r in corpus if r['kernel'] == kind}
            writer.writerow([kind,length,4,31,'Apple M1',32,600,*timings[kind],statistics.median(timings[kind]),
                             error['music'],error['noise'],error['matched-sign']])


if __name__ == '__main__':
    main()
