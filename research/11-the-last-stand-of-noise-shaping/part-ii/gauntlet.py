"""Plan measurements from the actual archived keys and fill only missing blocks."""
from four import *
from archive import read_case
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from gauntlet_xi import runner
import argparse, inspect, os
from types import FunctionType
GROUPS={'base':VIEWS[:5],'downstream':VIEWS[5:8],'protected':VIEWS[8:]}
ALL=('Standard',*PROFILES)
CODE={**OLD_NAMES,'Deep':'absolute330'}
REVERSE={v:k for k,v in CODE.items()}
def sources(stem):
    for category in ('cases','protected'):
        p=X/category/(stem+'.npz')
        if not p.exists():p=X/'records'/category/(stem+'.zst')
        if p.exists():yield 'X',p
    for group in ('full','protected'):
        for role in ('principal','single-section'):
            for p in sorted((XI/'observations'/group/role).glob('*/'+stem+'.npz')):yield 'XI',p
def get(path,fields):
    if path.suffix=='.zst':
        z=read_case(path);return {k:z[k] for k in fields}
    with np.load(path) as z:return {k:z[k] for k in fields}
def relevant(lab,alias):
    return (lab=='X' and alias in ('standard','flat')) or (lab=='XI' and alias in ('one_relaxed','hump2')) or lab=='II'
def plan():
    entries=[];tasks=[]
    for (shape,band),offsets in jobs().items():
        for fs in RATES:
            stem=f'{shape}-{band}-{fs}';seen=defaultdict(set)
            for lab,path in sources(stem):
                z=get(path,['keys','names','views']);k=z['keys']
                for i,name in enumerate(z['names']):
                    if not relevant(lab,name):continue
                    for j,v in enumerate(z['views']):
                        keys=k[(k[:,2]==i)&(k[:,4]==j)];seen[REVERSE[name],v].update(map(tuple,keys[:,[0,1,3]]))
            for group,views in GROUPS.items():
                blocks=defaultdict(list)
                for off in sorted(offsets):
                    missing=[]
                    for profile in ALL:
                        seeds=[0] if profile=='Standard' else seedlist(shape,band,off)
                        match=[(off,b,se) in seen[profile,v] for v in views for b in (24,32) for se in seeds]
                        assert all(match) or not any(match),(stem,profile,off)
                        if not any(match):missing.append(profile)
                    blocks[tuple(missing)].append(int(off))
                for names,offs in blocks.items():
                    for profile in ALL:
                        entries.append(dict(shape=shape,band=band,fs=fs,group=group,profile=profile,provenance='new' if profile in names else 'X' if profile in ('Standard','TPDF') else 'XI',offsets=' '.join(map(str,offs)),observations=len(views)*2*sum(1 if profile=='Standard' else len(seedlist(shape,band,o)) for o in offs)))
                    if not names:continue
                    width=2 if shape=='exact-edge' else 32
                    for j in range(0,len(offs),width):
                        tasks.append(dict(shape=shape,band=band,fs=fs,group=group,names=names,offs=offs[j:j+width]))
    save('coverage.csv',entries)
    (HERE/'schedule.json').write_text(json.dumps(tasks,separators=(',',':'))+'\n')
def path_for(t):
    return HERE/'records'/t['group']/('-'.join(t['names']))/str(t['offs'][0])/f"{t['shape']}-{t['band']}-{t['fs']}.npz"
def run(t):
    dest=path_for(t)
    if dest.exists() or dest.with_suffix('.zst').exists():return
    dest.parent.mkdir(parents=True,exist_ok=True)
    if not getattr(run,'initialized',False):init_large();run.initialized=True
    # Supply explicit view and profile selections to the archived observation loop.
    # Require its original source digest and replace just the view selection statements.
    if not hasattr(run,'measure'):
        import textwrap
        assert digest(X/'run.py')==json.loads((XI/'fingerprints.json').read_text())['inputs']['run.py']
        src=inspect.getsource(runner.arrays)
        first=src.index('    views=[');last=src.index('    geom=',first)
        space=dict(runner.__dict__);exec(src[:first]+'    views=list(selected_views)\n'+src[last:],space)
        run.measure=space['arrays']
    space=run.measure.__globals__;space['selected_views']=GROUPS[t['group']]
    space['candidates']=lambda fs,b: [(CODE[name],bank(name,fs,b),'fixed','') for name in t['names']]
    run.measure((t['shape'],t['band'],t['fs'],t['offs']),t['group']=='protected',dest.parent)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--plan',action='store_true');p.add_argument('--workers',type=int,default=4);a=p.parse_args()
    if a.plan:plan()
    else:
        tasks=json.loads((HERE/'schedule.json').read_text());tasks.sort(key=lambda t:(t['shape']!='exact-edge',-len(t['names'])*len(t['offs'])))
        with ProcessPoolExecutor(a.workers) as pool:
            for _ in pool.map(run,tasks,chunksize=1):pass
