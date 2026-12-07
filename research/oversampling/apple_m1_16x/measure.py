"""Sequential runs on one Mac. Each sweep row starts a new process."""
import argparse
import csv
import os
import random
import subprocess
import tempfile
from pathlib import Path
from statistics import mean

from design import bank

HERE = Path(__file__).resolve().parent
HEADER = ('k kernel workers block loops paced budget_us median_work_us p99_work_us '
          'max_work_us p99_response_us max_response_us over_one_period wall_per_audio '
          'cpu_per_audio checksum').split()
QUEUE = 'mean_work_us first_quarter_us last_quarter_us over_four_periods over_eight_periods'.split()


def measure(args, specs):
    with (HERE / (args.stage + '.csv')).open('w', buffering=1) as output:
        writer = csv.writer(output, lineterminator='\n')
        writer.writerow(['repeat', 'tile', *HEADER, *QUEUE])
        for rep, k, kernel, workers, block, loops, paced, *tile_arg in specs:
            tile = tile_arg[0] if tile_arg else 32
            prefix = args.banks / f'k{k}'
            if not all(prefix.with_suffix(ext).exists() for ext in ['.bank','.f64']):
                if args.stage in {'paced','minute','million','buffered'}:
                    raise FileNotFoundError(f'Generate the high-precision bank for K={k} with qualify.sh')
                bank(args.banks, k)
            with tempfile.TemporaryDirectory() as tmp:
                trace = Path(tmp) / 'trace'
                row = subprocess.check_output([
                    args.exe, prefix.with_suffix('.bank'), kernel, str(workers), str(block),
                    str(loops), str(int(paced)), 'trace', trace], text=True, env={**os.environ, 'CONTOUR_M1_GROUP': str(tile)}).strip().split(',')
                with trace.open() as trace_stream:
                    points = list(csv.reader(trace_stream))
                assert len(points) == loops
                work = [float(p[0]) for p in points]
                lag = [float(p[1]) for p in points]
                period = block / .048
                quarter = max(1, len(work) // 4)
                writer.writerow([rep, tile, *row, round(mean(work), 3), round(mean(work[:quarter]), 3),
                                 round(mean(work[-quarter:]), 3), sum(x > 4*period for x in lag),
                                 sum(x > 8*period for x in lag)])


def matrix(stage):
    if stage == 'fine':
        return [(k,'stride',w,1024,48,False) for w, lengths in
                [(1,[75776,77824,79872]), (2,[83968,86016,88064]),
                 (4,[100352,102400,104448])] for k in lengths]
    if stage == 'paced':
        return [(k,'stride',w,1024,563,True) for k, w in
                [(4096,1),(4096,2),(4096,4),(65536,1),(65536,2),(65536,4),
                 (73728,1),(81920,2),(98304,4),(81920,1)]]
    if stage == 'large_blocks':
        same_length = [(65536,'stride',w,b,max(8,24576//b),False)
                       for w in (1,2,4) for b in (256,1024,4096)]
        beyond = [(k,'stride',w,4096,16,False)
                  for w,k in [(1,81920),(2,90112),(4,106496)]]
        return same_length + beyond
    if stage == 'neon_four':
        return [(k,'neon',4,256,1500,True) for k in [32768,40960]]
    if stage == 'neon_paced':
        return [(k,'neon',w,256,1500,True) for w,k in [(1,16384),(2,28672),(4,49152)]]
    if stage == 'buffered':
        return [(73728,'stride',2,1024,1407,True),(81920,'stride',4,1024,1407,True)]
    if stage == 'million':
        return [(65536,'stride',w,1024,2813,True) for w in [1,2,4]]
    if stage == 'minute':
        return [(98304,'stride',4,1024,2813,True)]
    if stage == 'limits':
        return [(k, 'stride', w, 1024, 48, False) for w in [1, 2, 4]
                for k in [57344, 65536, 73728, 81920, 90112, 98304, 106496, 114688]]
    if stage == 'neon_limits':
        return [(k, 'neon', w, 256, 80, False) for w, lengths in
                [(1, [16384, 20480, 22528, 24576]), (2,[28672,32768,36864,40960]),
                 (4,[40960,49152,57344,65536])] for k in lengths]
    if stage == 'tiles':
        return [(65536, 'stride', w, block, max(24, 16000//block), False, tile)
                for w in [1, 2, 4] for block in [256, 1024]
                for tile in [16, 32, 64, 128] if tile*w <= block]
    if stage == 'screen':
        return [(k, name, w, 256, 48, False)
                for k in [4096, 16384, 32768, 65536, 98304, 131072]
                for w in [1, 2, 4] for name in ['neon', 'stride']]
    if stage == 'blocks':
        return [(4096, name, w, block, max(48, 10000//block), False)
                for name in ['neon', 'gemm', 'stride'] for w in [1, 2, 4]
                for block in [8, 32, 128, 256, 512]]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=[
        'screen','blocks','tiles','limits','neon_limits','fine','paced','minute',
        'million','buffered','neon_paced','large_blocks','neon_four'])
    parser.add_argument('--exe', default='/tmp/contour-m1-16bench')
    parser.add_argument('--banks', type=Path, default=Path('/tmp/contour-m1-16x-banks'))
    parser.add_argument('--repeats', type=int, default=1)
    args = parser.parse_args()
    specs = []
    for repeat in range(1, args.repeats+1):
        rows = matrix(args.stage)
        random.Random(763+repeat).shuffle(rows)
        specs.extend((repeat, *row) for row in rows)
    measure(args, specs)
