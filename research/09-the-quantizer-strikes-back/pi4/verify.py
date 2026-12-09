"""Audit archived numerical comparisons, USB telemetry, PCM alignment, affinities and block tails."""
from pathlib import Path
import csv,json,io,gzip,math
P=Path(__file__).resolve().parent
def read(n):
    with (P/n).open() as f:return list(csv.DictReader(f))
def main():
    h=read('numeric-hashes.csv');assert len(h)==68 and all(r['mac_sha']==r['pi_sha'] and r['faults']=='0' for r in h)
    assert sum(int(r['n'])*2 for r in h)==23461888
    orig=read('../fingerprints-m1.csv')
    for old in orig:
        row=next(r for r in h if r['name']=='dyadic' and all(r[k]==old[k] for k in ['fs','bits','mode']))
        assert row['pi_sha']==old['sha256_s32le']
    for r in read('native-noise.csv'):
        if 'near-rail' not in r['name']:assert float(r['audible'])< -330 and abs(float(r['fir_dbfs'])-float(r['audible']))<.45
    for r in read('worker.csv'):
        with gzip.open(P/'traces'/(r['trial']+'.csv.gz'),'rt') as f:t=[float(x.split(',')[1]) for x in f]
        assert len(t)==int(r['reps']) and max(t)==float(r['finish_max_us']) and sum(x>float(r['deadline_us']) for x in t)==int(r['late'])
        assert float(r['cycles_frame'])>0 and float(r['instructions_frame'])>0
    runs=read('usb-playback.csv');assert len(runs)==8
    negotiated={r['trial']:r['params'] for r in json.loads((P/'usb-negotiated.json').read_text())}
    for r in runs:
        with gzip.open(P/'traces'/(r['trial']+'.csv.gz'),'rt') as f:t=list(csv.DictReader(f))
        assert len(t)==int(r['blocks']) and int(r['frames'])==len(t)*16*int(r['source_frames'])
        assert 'Status: Running' in negotiated[r['trial']] and 'rate: '+r['rate']+' (' in negotiated[r['trial']]
        assert r['xruns']==r['recoveries']==r['clips']==r['faults']=='0'
        if r['bits']=='24':assert (int(r['word_or'])&255)==0
        for stage in ('fir','peq','quant'):
            assert abs(max(float(z[stage+'_us']) for z in t)-float(r[stage+'_max_us']))<1e-6
    c=read('usb-noise.csv');assert len(c)==12 and all(int(r['m1_different'])==0 and float(r['audible']) < -330 for r in c)
    assert all(abs(float(r['audible'])-float(r['fir_dbfs']))<.6 for r in c)
    captures=read('capture-runs.csv');assert len(captures)==12
    for r in captures:assert r['xruns']==r['recoveries']==r['clips']==r['faults']=='0' and r['usb_altset']=='1' and r['hw_sbits']=='32'
    assert len({(r['bank'],r['fs'],r['bits']) for r in c})==12
    ctrl=read('reservoir-control.csv')
    assert [(r['depth'],r['requested_pause_ms'],r['xruns']) for r in ctrl]==[('4','0','0'),('4','60','1'),('32','60','0')]
    assert sum(int(r['frames']) for r in runs)==581574656
    print(f"{len(h)} native hash matches; {len(runs)} long/short USB traces; {len(c)} matched USB word-capture trials.")
if __name__=='__main__':main()
