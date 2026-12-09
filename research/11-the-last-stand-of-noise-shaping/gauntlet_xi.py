"""Replay the unchanged Lab X measurement code with a frozen, independent bank cohort."""
from base import *
from concurrent.futures import ProcessPoolExecutor
from importlib.util import spec_from_file_location,module_from_spec
import os
from fixtures import jobs,is_history,init_large,protected_case
spec=spec_from_file_location('xi_gauntlet_runner',X/'run.py')
runner=module_from_spec(spec);spec.loader.exec_module(runner)
def banks(fs,extension,extra):
    for r in json.loads((D/('one-section.json' if extra==2 else 'challengers.json' if extra else 'frozen-banks.json')).read_text()):
        if r['fs']==fs and (not extension or r['name'] in ('feather','moderate')):
            yield r['name'],np.array(r['sos']),'XI',r['sha256']
def one(job):
    shape,band,fs,offsets,view,extension,chunk,extra=job
    out=D/'observations'/view/('single-section' if extra==2 else 'challengers' if extra else 'expanded' if extension else 'principal')/str(chunk)
    out.mkdir(parents=True,exist_ok=True)
    path=out/f'{shape}-{band}-{fs}.npz'
    if path.exists():return
    if not getattr(one,'ready',False):init_large();one.ready=True
    runner.candidates=lambda fs,bits:banks(fs,extension,extra)
    runner.arrays((shape,band,fs,offsets),protected=view=='protected',directory=out)
def main():
    from argparse import ArgumentParser
    p=ArgumentParser();p.add_argument('--single-section',action='store_true');p.add_argument('--challengers',action='store_true');p.add_argument('--expanded',action='store_true');p.add_argument('--workers',type=int,default=3);opt=p.parse_args()
    tasks=[]
    for (shape,band),offsets in jobs().items():
        primary=sorted(o for o in offsets if is_history(shape,band,o) or shape.startswith('hold'))
        expanded=sorted(set(offsets)-set(primary))
        for fs in RATES:
            for view in ('full','protected'):
                selected=(expanded if opt.expanded else primary)
                if opt.expanded and view=='protected':selected=[o for o in selected if protected_case(shape,band,o)]
                width=2 if shape=='exact-edge' else 40
                for j in range(0,len(selected),width):
                    tasks.append((shape,band,fs,selected[j:j+width],view,opt.expanded,j//width,2 if opt.single_section else opt.challengers))
    tasks.sort(key=lambda job:(job[0]!='exact-edge',job[4]!='protected',-len(job[3])))
    with ProcessPoolExecutor(opt.workers) as pool:list(pool.map(one,tasks,chunksize=1))
if __name__=='__main__':main()
