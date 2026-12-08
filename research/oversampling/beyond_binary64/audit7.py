"""Offline audit of the published evidence, independent of scratch and Accelerate."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import gzip
import hashlib
import json
import re
import struct

D = Path(__file__).resolve().parent

def rows(name):
    with (D / name).open() as stream:
        return list(csv.DictReader(stream))

def verify():
    for path, digest in json.loads((D/'provenance.json').read_text())['input_sha256'].items():
        assert hashlib.sha256((D/path).read_bytes()).hexdigest() == digest, path
    for path in D.glob('*.md'):
        for target in re.findall(r'\]\(([^ )]+)\)', path.read_text()):
            if '://' not in target:
                assert (D/target.partition('#')[0]).exists(), (path, target)
    for name, expected in [('ingress-check',18),('native-verification',132),('scheduling-builds',36),
            ('root-validation',48),('synthesis-check',126),('precision-thresholds',40),('floating-runtime',282)]:
        assert len(rows(name+'.csv')) == expected, name
    assert all(r['verified_141']=='True' for r in rows('precision-thresholds.csv'))
    assert all(int(r['changed'])==0 for r in rows('coefficient-rounding.csv') if r['fmt']=='fixed')
    cert=defaultdict(set)
    for r in rows('effective-certificates.csv'):
        cert[r['method'],r['k']].add(int(r['f']))
    assert all(f=={2,4,8,16} for f in cert.values())
    assert max(abs(float(r['error'])) for r in rows('synthesis-check.csv'))<2e-67
    assert all(int(r['cohort'])==141 for r in rows('architecture-comparison.csv'))
    for r in rows('comparison.csv'):
        assert (r['method'],r['k']) in cert
        if r['method'].startswith('q'):
            assert float(r['deviation_from_rn_dot_rms'])==0
    assert len(rows('diagnostic-matched.csv'))==16*14
    for r in rows('deep-summary.csv')+rows('diagnostic-comparison.csv'):
        assert int(r['cohort'])==14
    cases=rows('dither-cases.csv')
    names={(r['cohort'],r['seed'],r['bits'],r['index']):r['method'] for r in cases}
    event=Counter(); sites=defaultdict(set)
    for r in rows('dither-locations.csv'):
        m=names[r['cohort_id'],r['seed'],r['bits'],r['method_index']]
        sign=int(r['candidate'])-int(r['baseline'])
        assert abs(sign)==1
        key=(r['cohort_id'],r['bits'],m)
        event[key,sign]+=1
        sites[key].add((r['seed'],r['rep'],r['output_index'],sign))
    for r in rows('dither-summary.csv'):
        key=(r['cohort'],r['bits'],r['method'])
        assert int(r['N'])==209190912
        assert (event[key,-1],event[key,1])==(int(r['negative']),int(r['positive']))
    assert len(sites['0','32','q66x88'])==8
    assert sites['0','32','q66x88']==sites['0','32','analytical']
    for reservoir in (False,True):
        for r in rows('reservoir.csv' if reservoir else 'buffered-stream.csv'):
            k,m,n=r['k'],r['method'],int(r['block'])
            name=f'reservoir-{k}-{m}' if reservoir else f"{k}-{m}-{n}-{r['rep']}"
            points=list(struct.iter_unpack('<dd',gzip.decompress((D/'hardware'/(name+'.f64.gz')).read_bytes())))
            assert len(points)==int(r['blocks'])
            if reservoir:
                assert sum(t>0 for _,t in points)==int(r['late_blocks'])
                assert abs(-1000*max(t for _,t in points)-float(r['minimum_reserve_ms']))<1e-7
            else:
                for depth in (1,2,4):
                    assert sum(t>depth*n/48000 for _,t in points)==int(r[f'misses_depth{depth}'])
    print('Sources, document links, precision checks, exactness tests, dither events and streaming traces verified.')
if __name__=='__main__':
    verify()
