"""Validate published counts, raw tables, reference dependencies and optional private WAVs."""
import argparse
import csv
import gzip
import hashlib
import json
import math
import re
import wave
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def rows(file):
    with (HERE / file).open() as stream:
        return list(csv.DictReader(stream))


def check_counts(kind):
    summary = rows(kind + '-pcm.csv')
    keys = ('name', 'reference', 'bits', 'cohort') if kind == 'analytical' else (
        'name', 'reference', 'bits', 'id', 'channel', 'mode')
    histogram = Counter()
    for r in rows(kind + '-pcm-bins.csv'):
        histogram[tuple(r[k] for k in keys), np.sign(int(r['signed_bin']))] += int(r['count'])
    for r in summary:
        k = tuple(r[field] for field in keys)
        neg, zero, pos = (histogram[k, sign] for sign in (-1, 0, 1))
        assert (neg, pos, neg + pos, neg + zero + pos) == tuple(
            int(r[f]) for f in ('negative', 'positive', 'different', 'n')), k
        if r['name'] == r['reference']:
            assert int(r['different']) == 0
        assert int(r['max_abs']) >= float(r['all_rms']) - 1e-12
    return len(summary)


def check_quantizer():
    from pcm import codes, draws
    rng = np.random.default_rng(27861)
    for bits in (24, 32):
        y = np.r_[rng.uniform(-.99, .99, 256), np.ldexp(np.arange(-128.5, 128), 1-bits)]
        lo = np.spacing(abs(y)) * rng.choice([-.49, 0, .49], len(y))
        for d in (draws(2281, len(y)), np.zeros(len(y), dtype='i8'),
                  np.full(len(y), (1<<51)-1, dtype='i8'), np.full(len(y), -(1<<51), dtype='i8')):
            got = codes(y, lo, d, bits)
            for a, b, di, val in zip(y, lo, d, got):
                ideal = math.floor((Fraction(float(a)) + Fraction(float(b))) * (1<<(bits-1))
                                   + Fraction(int(di), 1<<52) + Fraction(1, 2))
                assert int(val) == ideal


def check_waves(folder):
    decoded = {}
    roles = dict(line.strip().split(' = ')[::-1] for line in (folder/'KEY.txt').read_text().splitlines()
                 if ' = ' in line)
    assert len(roles) == 5
    for p in folder.glob('*.wav'):
        with wave.open(str(p)) as w:
            assert (w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()) == (
                2, 3, 768000, 3145728), p
            u = np.frombuffer(w.readframes(w.getnframes()), np.uint8).reshape(-1, 3)
            v = u[:, 0].astype('i4') | u[:, 1].astype('i4') << 8 | u[:, 2].astype('i4') << 16
            decoded[p.stem] = (v ^ (1<<23)) - (1<<23)
    assert len(decoded) == 9
    for name, a in decoded.items():
        if name.startswith('residual-'):
            left, right = name.removeprefix('residual-').split('-minus-')
            assert np.array_equal(a, decoded[roles[left]] - decoded[roles[right]]), name


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--listening-folder', type=Path)
    parser.add_argument('--quantizer', action='store_true', help='also load the local native research dependencies')
    args = parser.parse_args()
    for p, wanted in json.loads((HERE/'provenance.json').read_text())['source_sha256'].items():
        assert hashlib.sha256((HERE/p).read_bytes()).hexdigest() == wanted, p
    for f in HERE.glob('*.md'):
        for target in re.findall(r'\]\(([^ )]+)\)', f.read_text()):
            if '://' not in target:
                assert (f.parent / target.split('#')[0]).exists(), (f, target)
    with gzip.open(HERE/'transients.csv.gz', 'rt') as stream:
        cases = Counter(r['name'] for r in csv.DictReader(stream))
    assert len(cases) == 8 and set(cases.values()) == {1727}, cases
    assert len(rows('music.csv')) == 7*2*3*8
    assert all(r['same_source_hash'] == 'True' for r in rows('music-boundary.csv'))
    assert len(rows('comparison.csv')) == len(cases)
    counts = [check_counts(k) for k in ('analytical', 'music')]
    if args.quantizer:
        check_quantizer()
    if args.listening_folder:
        check_waves(args.listening_folder)
    print(f'{sum(cases.values())} transient rows, {counts[0]} analytical and {counts[1]} music PCM summaries verified.')


if __name__ == '__main__':
    main()
