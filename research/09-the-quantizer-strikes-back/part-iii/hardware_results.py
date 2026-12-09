"""Join completed host trials with matched analytical measurements and retain raw-trace checksums."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import shutil
from study import save

P = Path(__file__).resolve().parent


def read_csv(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def compare(source, mac_folder):
    rows = []
    for trial, host_file, mac_file, keys, digest in [
        ('continuous', 'stream-identity.json', 'stream-m1.json', ('policy','fs','bits','arithmetic'), 'output_sha256'),
        ('wide', 'dd-identity.json', 'dd-m1.json', ('policy','bits','signal','mode'), 'sha'),
    ]:
        mac = {tuple(r[k] for k in keys): r for r in json.loads((mac_folder/mac_file).read_text())}
        pi = {tuple(r[k] for k in keys): r for r in json.loads((source/host_file).read_text())}
        if mac.keys() != pi.keys():
            raise ValueError(f'Unequal {trial} cohorts')
        for key, r in pi.items():
            m = mac[key]
            metadata = {k: v for k, v in r.items() if k != digest}
            if metadata != {k: v for k, v in m.items() if k != digest}:
                raise ValueError(f'Input or run parameters differ for {key}')
            rows.append(dict(trial=trial, **metadata,
                             codes=r.get('channel_codes', 2*r.get('frames',0)),
                             pi_sha256=r[digest], m1_sha256=m[digest], match=r[digest]==m[digest]))
    save('cross-platform.csv', rows)


def main(source, mac_folder):
    for name in ('identity.csv','worker.csv','layouts.csv','physical-captures.csv','wide-perf.csv','thermal-history.csv'):
        shutil.copyfile(source/name, P/name)
    compare(source, mac_folder)
    archive = P/'raw-hours'
    archive.mkdir(exist_ok=True)
    for name in ('shortened-768000-24.json','telemetry.jsonl'):
        shutil.copyfile(source/name,archive/name)
    manifest = []
    for path in sorted(source.glob('deep-*.csv.gz')):
        with path.open('rb') as stream:
            digest = hashlib.file_digest(stream,'sha256').hexdigest()
        shutil.copyfile(path, archive/path.name)
        shutil.copyfile(path.with_suffix('').with_suffix('.json'), archive/(path.name.removesuffix('.csv.gz')+'.json'))
        manifest.append(dict(trial=path.stem.removesuffix('.csv'),archive=path.name,
                             sha256=digest,compressed_bytes=path.stat().st_size))
    save('hour-traces.csv',manifest)
    worker = {r['bank']: r for r in read_csv(P/'worker.csv') if r['paced']=='1'}
    captures = {(r['policy'],r['fs'],r['bits']):r for r in read_csv(P/'capture-accuracy.csv')}
    inv = {(r['policy'],r['fs'],r['bits']):r for r in read_csv(P/'invariant.csv') if r['ordering']=='original'}
    rows = []
    for r in read_csv(P/'matched.csv'):
        if r['arithmetic']!='split':continue
        key = tuple(r[k] for k in ('policy','fs','bits'))
        native = worker.get('-'.join(key), {})
        rows.append(dict(policy=key[0],rate=key[1],bits=key[2],order=r['zeros_poles_order'],
            m1_stationary_dbfs=r['left_stationary_dbfs'],pi_usb_word_65536_dbfs=captures.get(key,{}).get('stationary_dbfs',''),
            pi_usb_word_131072_dbfs=captures.get(key,{}).get('fine_stationary_dbfs',''),
            predicted_dbfs=r['predicted_dbfs'],guard_gain_db=r['guard_gain'],peak_gain_db=r['peak_gain'],
            total_dbfs=r['total'],peak_lsb=r['peak_instantaneous_lsb'],positive_reserve_lsb=inv.get(key,{}).get('positive_rail_reserve',''),
            pi_cpu_pct=native.get('cpu_pct',''),pi_cycles_stereo_frame=native.get('cycles_frame',''),
            pi_p999_release_finish_us=native.get('finish_p999',''),pi_late_blocks=native.get('late','')))
    save('operating-points.csv',rows)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('mac_folder',type=Path)
    args = parser.parse_args()
    main(args.source,args.mac_folder)
