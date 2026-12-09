"""Check archived numerical cohorts, budgets, lineage, links and section-bank identities."""
from pathlib import Path
import csv,hashlib,json,math,re
from itertools import product
from statistics import median
P=Path(__file__).resolve().parent

def rows(file):
    with (P/(file+'.csv')).open() as stream:return list(csv.DictReader(stream))

def main():
    manifest=json.loads((P/'provenance.json').read_text())
    for name,digest in manifest['sha256'].items():
        assert hashlib.sha256((P/name).read_bytes()).hexdigest()==digest,name
    banks=json.loads((P/'finalists.json').read_text())
    assert len(banks)==12 and len(set((r['design'],r['fs']) for r in banks))==12
    names={r['design'] for r in banks}; rates={'768000','705600'};depths={'24','32'}
    checks=rows('certificates');assert len(checks)==12
    for r in checks:
        assert r['certified']==r['peak_certified']=='True' and float(r['peak_upper'])<=18
        assert abs(float(r['grid_difference_db']))<.005
    historic=rows('spectral')
    for r in historic:
        power=sum(10**(float(v)/10) for k,v in r.items() if k.startswith('band_') and v)
        assert abs(10*math.log10(power)-float(r['total']))<1e-8
        if r['design']=='reach400R':
            h=next(z for z in historic if z['design']=='deep' and (z['bits'],z['fs'])==(r['bits'],r['fs']))
            assert float(r['radius'])<=float(h['radius'])+1e-10
            for k in ('band_20_30','band_30_40','band_40_50','band_50_60','band_60_80'):
                assert float(r[k])<float(h[k])
    runtime=rows('runtime')
    expected={(k,f,b,s,seed) for k,f,b in product(names|{'deep','free18n48'},rates,depths)
              for s,seeds in [('multitone',['11','97','541']),('quiet',['97']),('music',['541'])] for seed in seeds}
    assert len(runtime)==len(expected) and {tuple(r[k] for k in ('design','fs','bits','signal','seed')) for r in runtime}==expected
    assert all(r['clips']==r['faults']=='0' for r in runtime)
    for r in rows('comparison'):
        cohort=[float(z['stationary_dbfs']) for z in runtime if z['signal']=='multitone' and all(z[k]==r[k] for k in ('design','fs','bits'))]
        assert len(cohort)==3 and median(cohort)==float(r['measured_median'])
    ov=rows('overload');assert len(ov)==24 and all(r['clips']=='32' and r['faults']==r['post_reset_differences']==r['unaffected_differences']=='0' for r in ov)
    assert len(rows('m1-cost'))==84 and len(rows('nonlinear'))==192 and len(rows('ideal-bounds'))==54
    coupled = {r['problem']: r for r in rows('coupled-bounds')}
    assert len(coupled) == 5 and all(abs(float(r['audio_dbfs']) + 400) < 1e-8 for r in coupled.values())
    assert float(coupled['least-total']['ultra_dbfs']) < float(coupled['ultrasound-budget']['ultra_dbfs']) < float(coupled['ensemble']['ultra_dbfs'])
    assert float(coupled['worst-relative-model']['maximum_relative_db']) <= float(coupled['equal-relative-models']['maximum_relative_db'])
    for r in rows('kkt-check'):assert abs(float(r['closed_form'])-float(r['independent_slsqp']))<1e-9
    for file in P.glob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',file.read_text()):
            if '://' not in link:assert (P/link.split('#')[0]).exists(),(file,link)
    print(f'{len(banks)} banks, {len(runtime)} native measurements, {len(ov)} recovery cases; archive verified.')
if __name__=='__main__':main()
