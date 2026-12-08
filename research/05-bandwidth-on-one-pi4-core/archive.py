"""Create a portable Pi study bundle or archive raw and compact finalist coefficients."""
from shared import HERE,load
from common import T,design,subsets,FACTORS
from fingerprint import prepare as fixtures
from prepare import prepare as panels
import argparse,hashlib,json,tarfile

def bundle(path):
    panels()
    ids=sorted(int(p.parent.name) for p in (HERE/'designs').glob('*/usable.csv'))
    # The cross-host control uses the 23.5 kHz edge-rich input on the refinement set.
    ids_fp=[l for l in ids if l>=9800 and l not in (9825,9840,9865,9900)]
    fixtures(ids_fp)
    dest=T/'bandwidth-hardware'
    (dest/'edges.json').write_text(json.dumps({str(l):int(load(HERE/'designs'/str(l)/'usable.csv')[0]['edge_label']) for l in ids},indent=2)+'\n')
    with tarfile.open(path,'w:gz') as archive:
        for name in ['kernel.cpp','bench.cpp','profiles.json','edges.json','fingerprints.json',*[f'{l}.lanes' for l in ids],*[f'{l}.history' for l in ids_fp]]:
            archive.add(dest/name,arcname=name)
        for name in ['pi.py','qualify.py','controlled.py','conditions.py','fingerprint.cpp','fingerprint_pi.py']:
            archive.add(HERE/name,arcname=name)

def banks():
    selection=json.loads((HERE/'results/selection.json').read_text())
    for item in selection.values():
        label=str(item['label']);cert=load(HERE/'designs'/label/'cert.csv')
        ds=design(int(cert[0]['k']),float(cert[0]['beta']))
        dest=HERE/'banks'/label;dest.mkdir(parents=True,exist_ok=True)
        for r in cert:
            f=int(r['factor']);h,_,_,_,c=subsets(ds,f)
            for suffix,key,values in [('f64','raw_sha256',h),('packed','packed_sha256',c)]:
                blob=values.tobytes();assert hashlib.sha256(blob).hexdigest()==r[key]
                (dest/f'L{f}.{suffix}').write_bytes(blob)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--pi-bundle');p.add_argument('--banks',action='store_true')
    args=p.parse_args()
    if args.pi_bundle:bundle(args.pi_bundle)
    if args.banks:banks()
