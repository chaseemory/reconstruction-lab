"""Replay the supplied review in scratch space, preserving the submitted artifacts."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
REVIEW=HERE.parent/'opus_review'
BINARY=Path(sys.argv[1]).resolve()
def replay(root):
    review=root/'opus_review'
    review.mkdir()
    for src in REVIEW.glob('*.py'):shutil.copy(src,review)
    for name in ('phase1_filter_design','phase3_pi4_benchmarks'):
        (root/name).symlink_to(HERE.parent/name,target_is_directory=True)
    for f in ('e5_runtime.py','e8_coherent.py'):
        p=review/f
        p.write_text(re.sub(r"'/private/tmp/claude-[^']+'",lambda m:repr(str(BINARY if m[0].endswith("review-kernels'") else root/f[:2])),p.read_text()))
    cache=review/'cache'
    cache.mkdir()
    for f in (REVIEW/'cache').glob('tw*.npy'):shutil.copy(f,cache)
    def run(f,*args):
        subprocess.run([sys.executable,review/(f+'.py'),*map(str,args)],check=True,stdout=subprocess.DEVNULL)
    summary={}
    for name in ('e1_coefficients','e3_transition','e4_temporal','e5_runtime','e7_traces','e7b_episodes','e8_coherent'):
        run(name)
        old=json.loads((REVIEW/(name+'.json')).read_text())
        new=json.loads((review/(name+'.json')).read_text())
        summary[name]=dict(exact_json_equality=old==new)
        if old!=new:
            def compare(a,b):
                if isinstance(a,dict):
                    assert a.keys()==b.keys()
                    for k in a:yield from compare(a[k],b[k])
                elif isinstance(a,list):
                    assert len(a)==len(b)
                    for v,w in zip(a,b):yield from compare(v,w)
                elif isinstance(a,(int,float)) and not isinstance(a,bool):
                    if a!=b:yield abs(a-b)
                else:assert a==b,(a,b)
            delta=list(compare(old,new))
            summary[name].update(different_numeric_fields=len(delta),max_absolute_field_difference=max(delta,default=0))
        print(name,summary[name],flush=True)
    for beta in (35,36):run('e2_response',f'L4-N16385-B{beta}',128)
    run('e2b_peak_refine')
    summary['refined']=json.loads((review/'e2b_peak_refine.json').read_text())
    subprocess.run([BINARY,'effective',root/'phase1_filter_design/coefficients/L4-N16385-B35.f64',root/'effective.f64'],check=True)
    run('e6_sd_response',root/'effective.f64')
    summary['effective35']=json.loads((review/'e6_sd_response.json').read_text())
    (HERE/'review-replay.json').write_text(json.dumps(summary,indent=2)+'\n')
    # Same exhaustive corpus, including all samples of the tail, for the proposed arrays.
    for f in ('e5_runtime','e8_coherent'):
        p=review/(f+'.py')
        s=p.read_text().replace("C = ROOT / 'phase1_filter_design' / 'coefficients'","C = Path("+repr(str(HERE/'coefficients'))+")")
        s=s.replace("C = Path(__file__).resolve().parents[1] / 'phase1_filter_design' / 'coefficients'","C = Path("+repr(str(HERE/'coefficients'))+")")
        s=s.replace('-B35','-B36')
        if f=='e5_runtime':
            s=s.replace("es, us = errors(ys, rh, rl)", """es, us = errors(ys, rh, rl)
            ragged_sd=run_kernel(coef,l,'sd4',x,'7,1,32,13,2,31,5')
            assert np.array_equal(ys.view('u8'),ragged_sd.view('u8'))""")
        p.write_text(s)
        run(f)
        shutil.copy(review/(f+'.json'),HERE/(f+'-beta36.json'))
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:replay(Path(d))
