"""Audit the published archive without building native libraries or accessing recordings."""
from pathlib import Path
from collections import Counter
import csv,json,hashlib,re
import numpy as np
from paths import D,IX,V
from archive import read_case

def csvrows(name):
    with (D/name).open() as f:return list(csv.DictReader(f))
def expected_offsets(sh,b,mode):
    old={(s,n) for s,n in [('asymmetric',20000),('pair',5000),('background',5000),('edge-rich',21500),('edge-rich',23500),('edge-burst',21500),('edge-burst',23500)]}
    base=set(range(0,256,16))|{7,44,255}
    offsets=base
    if b==23500 and sh in ('pulse','asymmetric','pair','edge-rich'):offsets=offsets|set(range(0,256,2))
    if sh=='exact-edge':offsets={0,7,16,44,64,128,191,255}
    if sh=='edge-burst' and b>23500:offsets={0,44,128}
    if sh.startswith('tone'):offsets={0,7,44,128,255}
    if mode=='protected':offsets={o for o in offsets if ((sh,b) in old and o in base) or sh=='exact-edge' or sh.startswith('hold') or o==44}
    return offsets
def main():
    state=json.loads((D/'fingerprints.json').read_text())
    for name,sha in state['published'].items():
        assert hashlib.sha256((D/name).read_bytes()).hexdigest()==sha,name
    manifest=csvrows('manifest.csv');assert len(manifest)==68
    assert set(r['standard_packed_sha256'] for r in manifest)=={hashlib.sha256((V/'banks/9808/L16.packed').read_bytes()).hexdigest()}
    stats=Counter()
    for folder in ('cases','protected'):
        paths=sorted((D/'records'/folder).glob('*.zst'));assert len(paths)==140,(folder,len(paths))
        for p in paths:
            sh,b,fs=p.stem.rsplit('-',2);b=int(b);d=read_case(p);k=d['keys'];w=d['wave'];t=d['timing'];views=d['views']
            offsets=expected_offsets(sh,b,folder)
            assert set(k[:,0])==offsets,(p.name,k[:,0])
            assert not np.any(d['faults_clips'])
            assert len(np.unique(k,axis=0))==len(k)
            assert set(d['names'])=={r['name'] for r in manifest}
            required=0
            for o in offsets:
                expanded=o==44 and (sh.startswith('hold') or sh=='exact-edge' or (sh,b) in {('asymmetric',20000),('pair',5000),('background',5000),('edge-rich',21500),('edge-rich',23500),('edge-burst',21500),('edge-burst',23500)})
                count=12 if expanded else 3
                required+=2*len(views)*(2+15*count)
            assert len(k)==required,(p,len(k),required)
            assert set(k[:,1])=={24,32} and set(k[:,4])==set(range(len(views)))
            ref=k[:,2]==list(d['names']).index('standard')
            base=np.zeros((256,2,len(views)));base[k[ref,0],k[ref,1]//8-3,k[ref,4]]=w[ref,1,0]**2
            ip=base[k[:,0],k[:,1]//8-3,k[:,4]];qq=w[:,0,0]**2;total=w[:,1,0]**2
            assert np.all(abs(total-(qq+ip+w[:,1,-1]))<=3e-13*(qq+ip)+1e-80),p
            assert np.array_equal(t[:,:,5]==0,np.isfinite(t[:,:,0])),p
            assert np.all(w[:,0,0]>=0)
            stats['view observations']+=len(k);stats['feature requests']+=t.shape[0]*t.shape[1]
            stats['matched roots']+=np.sum(t[:,:,5]==0);stats[folder+' cases']+=len(offsets)
    assert len(csvrows('historical-replay.csv'))==564
    assert len(csvrows('music.csv'))==448
    assert len(csvrows('exact-identity.csv'))==2 and len(csvrows('lowgain-replay.csv'))==4
    for p in D.glob('*.md'):
        for url in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if not url.startswith(('http','#')):assert (D/url.split('#')[0]).exists(),(p,url)
    print(json.dumps({k:int(v) for k,v in stats.items()},indent=2))
if __name__=='__main__':main()
