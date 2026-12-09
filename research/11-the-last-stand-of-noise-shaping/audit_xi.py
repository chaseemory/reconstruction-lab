"""Verify published coverage, content hashes, exact bank identities and signed energy accounting."""
from collections import Counter
import argparse, platform, subprocess, re
from base import *
from aggregate_xi import historical
from fixtures import jobs,is_history,protected_case,seedlist
from paths import IX,V,VI
import scipy,mpmath
def files():
    return sorted(p for p in D.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix in ('.py','.md','.json','.csv','.npz','.png') and p.name!='fingerprints.json')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audit():
    manifest=rows('manifest.csv');assert len(manifest)==4*(17+11)
    assert all(checksum(r['sos'])==r['sha256'] for r in all_banks())
    for r in all_banks():
        for b in (24,32):
            ref=next(x for x in manifest if (x['name'],int(x['fs']),int(x['bits']))==(r['name'],r['fs'],b))
            assert ref['sos_sha256']==r['sha256']
    assert all(r['certified']=='True' for r in rows('stability.csv'))
    assert len(rows('stationary.csv'))==12*28 and len(rows('music.csv'))==11*28
    for r in rows('overload.csv'):assert all(int(r[k])==0 for k in ('unaffected_differences','post_reset_differences','faults'))
    for r in rows('pooled-budgets.csv'):assert float(r['worst_db'])<=float(r['budget_db'])+.000002
    assert max(abs(float(r['difference_db'])) for r in rows('response-verification.csv'))<1e-5
    assert max(abs(float(r['error_db'])) for r in rows('independent-limits.csv'))<1e-7
    seen=set();stats=Counter();actual={};from collections import defaultdict
    coverage=defaultdict(set)
    for group in ('full','protected'):
        for (sh,band),offs in jobs().items():
            for fs in RATES:
                stem=f'{sh}-{band}-{fs}';paths=list((D/'observations'/group).glob('*/*/'+stem+'.npz'))
                if not paths:continue
                old=historical(group,stem);k=old['keys'];standard=list(old['names']).index('standard')
                ref=np.zeros((256,2,len(old['views'])));ix=(k[:,2]==standard)
                ref[k[ix,0],k[ix,1]//8-3,k[ix,4]]=old['wave'][ix,1,0]**2
                for path in paths:
                    cohort=path.parent.parent.name
                    with np.load(path) as z:
                        k=z['keys'];w=z['wave'];t=z['timing'];names=list(z['names'])
                        wanted=({'feather','moderate'} if cohort=='expanded' else {'gentle','twopole'} if cohort=='challengers' else {'one_strict','one_relaxed'} if cohort=='single-section' else {r['name'] for r in all_banks() if r['fs']==fs and 'recipe' in r})
                        assert set(names)==wanted and np.array_equal(old['views'],z['views']) and not np.any(z['faults_clips'])
                        assert len(np.unique(k,axis=0))==len(k) and np.array_equal(t[:,:,5]==0,np.isfinite(t[:,:,0]))
                        offsets=set(k[:,0]);key=group,cohort,sh,band,fs
                        assert not coverage[key].intersection(offsets);coverage[key].update(offsets)
                        expected=sum(2*len(names)*len(z['views'])*len(seedlist(sh,band,int(o))) for o in offsets)
                        assert len(k)==expected
                        qp=w[:,0,0]**2;ip=ref[k[:,0],k[:,1]//8-3,k[:,4]]
                        assert np.all(abs(w[:,1,0]**2-(ip+qp+w[:,1,-1]))<4e-13*(ip+qp)+1e-80),path
                        stats['view_observations']+=len(k);stats['feature_requests']+=t.shape[0]*t.shape[1];stats['matched_roots']+=int((t[:,:,5]==0).sum());stats['shards']+=1
    for (sh,b),oss in jobs().items():
        for fs in RATES:
            for g in ('full','protected'):
                orig={o for o in oss if g=='full' or protected_case(sh,b,o)}
                primary={o for o in orig if is_history(sh,b,o) or sh.startswith('hold')}
                for role in ('principal','challengers','single-section','expanded'):
                    assert coverage[g,role,sh,b,fs]==(orig-primary if role=='expanded' else primary),(g,role,sh,b,fs)
    for p in D.glob('*.md'):
        for url in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if not url.startswith(('http','#')):assert (D/url.split('#')[0]).exists(),(p,url)
    print(json.dumps(stats,indent=2));return stats
def main():
    p=argparse.ArgumentParser();p.add_argument('--seal',action='store_true');seal=p.parse_args().seal
    s=audit()
    parents=[X/'run.py',X/'observe.py',X/'fixtures.py',X/'historical-replay.csv',X/'resolution.csv',X/'fingerprints.json',V/'banks/9808/L16.packed',VI/'variants.cpp',IX/'bench.cpp',IX/'kernel.cpp',IX/'part-iii/stability.py',IX/'part-iii/meter.cpp']
    if seal:
        state=dict(local={str(p.relative_to(D)):digest(p) for p in files()},inputs={p.name:digest(p) for p in parents},counts=dict(s),environment=dict(platform=platform.platform(),machine=platform.machine(),python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,mpmath=mpmath.__version__,compiler=subprocess.check_output(['c++','--version'],text=True).splitlines()[0]))
        (D/'fingerprints.json').write_text(json.dumps(state,indent=2)+'\n')
    else:
        known=json.loads((D/'fingerprints.json').read_text())
        for name,h in known['local'].items():assert digest(D/name)==h,name
        for p in parents:assert digest(p)==known['inputs'][p.name],p
        assert known['counts']==dict(s)
if __name__=='__main__':main()
