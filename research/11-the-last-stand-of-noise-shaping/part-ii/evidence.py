"""Integrity audit of the manifest, archived native words, full-view statistics and coverage."""
from gauntlet import *
from residuals import read,exact_sample,shard
import platform,subprocess
import scipy,mpmath
def check_words():
    checks=[];groups=jobs();tasks=json.loads((HERE/'schedule.json').read_text())
    for (sh,band),offs in groups.items():
        lookup={}
        for fs in RATES:
            stem=f'{sh}-{band}-{fs}';paths=list(sources(stem))
            paths.extend(('II',path_for(t).with_suffix('.zst')) for t in tasks if (t['fs'],t['shape'],t['band'],t['group'])==(fs,sh,band,'base'))
            for lab,p in paths:
                if 'protected' in p.parts:continue
                z=get(p,['names','keys','views','wave'])
                if 'full' not in z['views']:continue
                k=z['keys'];vi=list(z['views']).index('full')
                for i,alias in enumerate(z['names']):
                    if not relevant(lab,alias) or alias=='standard':continue
                    indices=np.flatnonzero((k[:,2]==i)&(k[:,4]==vi))
                    for ix in indices:
                        off,b,_,se,_=k[ix];lookup[off,fs,b,se,REVERSE[alias]]=z['wave'][ix,:,0]
        n=0;trials=0;worst=0.;guard_extra=0
        for o in sorted(offs):
            with read(sh,band,o) as z:
                h=z['ideal_high'];lo=z['ideal_low'];y=z['standard'];ei=(y-h)-lo
                idx=json.loads(z['index'].tobytes());cache={};vals={}
                for fs,b,se,name,guard,key,hsh in idx:
                    hkey=b,key
                    if hkey not in cache:
                        x=np.ldexp(y,b-1);base=np.rint(x);delta=z[key]
                        words=base.astype('i4')+delta
                        cache[hkey]=hashlib.sha256(words.astype('<i4').tobytes()).hexdigest()
                        q=np.ldexp((base-x)+delta,1-b);vals[hkey]=np.array([np.sqrt(np.mean(q*q)),np.sqrt(np.mean((q+ei)**2))])
                    assert cache[hkey]==hsh
                    if guard==(24576 if protected_case(sh,band,o) else 3072):
                        expected=lookup.pop((o,fs,b,se,name))
                        err=max(abs(expected-vals[hkey]))/max(expected[0]+np.sqrt(np.mean(ei*ei)),1e-100)
                        assert err<2e-13,(sh,band,o,name,err)
                        worst=max(worst,err);trials+=1
                    else:guard_extra+=1
                for i in (0,len(h)//2,len(h)-1):
                    fs,b,se,name,guard,*_=idx[i%len(idx)];a,c,e=exact_sample(z,fs,b,se,name,guard,i);assert a+c==e
                n+=len(y)
        assert not lookup
        checks.append(dict(shape=sh,band=band,offsets=len(offs),source_words=n,matched_code_sequences=trials,extra_protected_histories=guard_extra,maximum_relative_rms_discrepancy=worst))
    save('signed-replay-check.csv',checks)
def files():
    # Published observations use the lossless .zst files, not duplicate local NPZ intermediates.
    for p in sorted(HERE.rglob('*')):
        rel=p.relative_to(HERE)
        if not p.is_file() or '__pycache__' in rel.parts or p.name=='fingerprints.json':continue
        if rel.parts[0]=='records' and p.suffix=='.npz' and len(rel.parts)>2:continue
        if p.suffix in ('.py','.cpp','.md','.csv','.json','.npz','.zst','.png'):yield p
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--words',action='store_true');ap.add_argument('--seal',action='store_true');a=ap.parse_args()
    if a.words:check_words()
    schedule=json.loads((HERE/'schedule.json').read_text())
    assert all(path_for(t).with_suffix('.zst').exists() for t in schedule)
    assert sum(len(v) for v in jobs().values())==1647
    assert all(shard(sh,b,o).exists() for (sh,b),offs in jobs().items() for o in offs)
    assert len(banks())==16 and len({(r['output_hz'],r['bits'],r['profile']) for r in banks()})==16
    for r in banks():assert checksum(bank(r['profile'],r['output_hz'],r['bits']))==r['nominal_sha256'] and checksum(r['packed'])==r['packed_sha256']
    assert all(r['certified']=='True' for r in table(HERE/'implementation/rail-certificates.csv'))
    assert max(abs(float(r['difference_db'])) for r in table(HERE/'independent-response.csv'))<1e-7
    assert all(float(r['max_relative_closure'])<2e-13 for r in table(HERE/'closure.csv'))
    for r in table(HERE/'robustness.csv'):
        assert all(int(r[k])==0 for k in ('unaffected_differences','after_reset_differences','partition_differences','scalar_simd_differences','oversample_faults'))
    import re
    for p in HERE.rglob('*.md'):
        for u in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if u.startswith(('http','#')):continue
            target=p.parent/u.split('#')[0]
            if a.seal and target==HERE/'fingerprints.json':continue
            assert target.exists(),(p,u)
    parent={p.name:digest(p) for p in (XI/'absolute-targets.csv',XI/'one-section.json',XI/'frozen-banks.json',X/'fingerprints.json',X/'run.py',X/'observe.py')}
    seal=HERE/'fingerprints.json';hashes={str(p.relative_to(HERE)):digest(p) for p in files()}
    # Capture historical case file dependencies by their canonical public path.
    upstream={}
    for (sh,b),offs in jobs().items():
        for fs in RATES:
            for lab,p in sources(f'{sh}-{b}-{fs}'):
                if lab=='X':
                    g='protected' if 'protected' in p.parts else 'cases';p=X/'records'/g/(p.stem+'.zst')
                key=f'{lab}/'+str(p.relative_to(X if lab=='X' else XI))
                upstream[key]=digest(p)
    if a.seal:
        d=dict(files=hashes,parent=parent,upstream=upstream,environment=dict(platform=platform.platform(),python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,mpmath=mpmath.__version__));seal.write_text(json.dumps(d,indent=2)+'\n')
    else:
        d=json.loads(seal.read_text());assert d['files']==hashes and d['parent']==parent and d['upstream']==upstream
    print(len(hashes),'part files,',len(upstream),'historical shards,',len(schedule),'new measurement shards')
if __name__=='__main__':main()
