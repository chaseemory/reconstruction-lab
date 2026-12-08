"""Check published cross-host, coefficient, trace, selection and suite evidence together."""
from shared import HERE,load,REQUIRED
from trace_stats import collect
from conditions import ELIGIBLE
import hashlib,json,math,struct

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    provenance=json.loads((HERE/'provenance.json').read_text())
    for source,sha in provenance['source_sha256'].items():
        assert digest(HERE.parent/source)==sha,source
    rows=collect()
    meta=[json.loads(p.read_text()) for p in (HERE/'results').glob('*/*.json')]
    assert len(rows)==len(meta)
    assert len({m['binary_sha256'] for m in meta})==1
    recipes={int(r['label']):r for r in load('recipes.csv')}
    assert all(int(r['k'])%2==0 and max(float(r['stop_db']),float(r['pass_db']))<=-330 for r in recipes.values())
    for l in REQUIRED:assert any(int(r['label'])==l and r['cohort']=='screen' for r in rows)
    fp=json.loads((HERE/'results/fingerprints.json').read_text())
    assert all(r['pi4_sha256']==r['m1_sha256'] for r in fp.values())
    chosen=json.loads((HERE/'results/selection.json').read_text())
    assert list(map(int,chosen))==[50,65,75,85]
    n=0
    for target,v in chosen.items():
        for candidate in recipes:
            if float(recipes[candidate]['edge'])<=v['edge']/10000:continue
            for frames in (128,256,512):
                rivals=[r for r in rows if r['label']==str(candidate) and r['block']==frames and r['condition'] in ELIGIBLE]
                if sum(r['blocks']*frames>=48000*90 for r in rivals)<2:continue
                assert (max(r['cpu'] for r in rivals)>(int(target)+2)/100 or any(r['misses'] for r in rivals) or
                        max(r['finish_99.9']/r['period_us'] for r in rivals)>.90),(target,candidate)
        label=str(v['label']);block=v['block']
        assert label in fp and v['edge']==round(10000*float(recipes[int(label)]['edge']))
        trials=[r for r in rows if r['label']==label and r['block']==block and r['condition'] in ELIGIBLE]
        assert len([r for r in trials if r['blocks']*block>=90*48000])>=2
        assert sum(r['misses'] for r in trials)==0
        assert max(r['cpu'] for r in trials)<=(int(target)+2)/100
        assert max(r['finish_99.9']/r['period_us'] for r in trials)<=.90
        if v['label']==9808 and block==256:
            clean=[r for r in trials if r['condition']=='monitored-clear' and r['blocks']*block>=90*48000]
            assert len(clean)>=2
        d=HERE/'validation'/label
        for fn,count in [('exact-edge',64),('transients',532),('independent',4),('timing-origin',24),('edge-shift-stages',8),('transition-transients',24)]:
            assert len(load(d/(fn+'.csv')))==count,(label,fn)
        master=(HERE/'banks'/label/'L16.f64').read_bytes()
        for r in load(HERE/'designs'/label/'cert.csv'):
            f=int(r['factor'])
            for suffix,key in [('f64','raw_sha256'),('packed','packed_sha256')]:
                path=HERE/'banks'/label/f'L{f}.{suffix}'
                assert digest(path)==r[key]
            raw=(HERE/'banks'/label/f'L{f}.f64').read_bytes()
            assert raw==b''.join(master[i:i+8] for i in range(0,len(master),8*(16//f)))
            ys=[x[0] for x in struct.iter_unpack('<d',raw)]
            assert ys==ys[::-1] and ys[len(ys)//2]==1 and sum(x!=0 for x in ys[::f])==1
            n+=2
    print(f'{len(recipes)} nominal designs, {len(meta)} Pi trials, {sum(r["blocks"] for r in rows)} timed blocks, {len(fp)} cross-host fixtures, {n} bank files.')
if __name__=='__main__':main()
