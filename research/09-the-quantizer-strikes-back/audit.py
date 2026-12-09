"""Validate published cohorts, arithmetic and timing relationships without rendering private music."""
import ast,csv,json,math,re
from pathlib import Path
D=Path(__file__).resolve().parent
def rows(name):
    with (D/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def main():
    def checked(a):
        if not a:raise ValueError("Published evidence failed validation")
    models=json.loads((D/'selected.json').read_text())
    checked(len(models)==10)
    points=rows('operating-points');target=[r for r in points if r['policy']=='target']
    checked(len(target)==10 and len(points)==22)
    for m in models:
        v=next(r for r in target if int(r['fs'])==m['fs'] and int(r['bits'])==m['bits'])
        checked(float(v['seed_max']) < -330 and float(v['guard_bound_db'])<0 and int(v['seeds'])==5)
        checked(abs(float(v['quad_dbfs'])-float(v['mean_measured_dbfs']))<.25)
        checked(all(1+d>abs(a) and d<1 for _,_,a,d in m['sos']))
    for r in rows('independent-meter'):
        checked(abs(float(r['fir20000'])-float(r['window_db']))<.25)
    for r in rows('deep-meter'):
        checked(abs(float(r['fs_measured'])-float(r['fir_estimate']))<.25)
    for r in rows('sensitivity'):
        if r['injected_dbfs']=='-330':checked(abs(float(r['audible'])+330)<.01)
    for r in rows('robustness'):
        checked(r['partition_differences']==r['simd_diff']=='0')
        checked(all(r[k]=='True' for k in ('repeated_positive_rail','repeated_negative_rail','nonfinite_silent')))
    endurance=rows('endurance-m1')
    checked(len(endurance)==4 and all(r['clips']==r['faults']=='0' for r in endurance))
    checked(len(rows('joint-frontier'))==168 and len(rows('fixed-targets'))==84)
    checked(len(rows('frontier'))==6*2*5*7 and len(rows('operation-errors'))==32)
    for r in rows('attribution'):
        if r['mode']=='2':checked(r['exact_fixed_mismatch']=='0')
    checked(all(r['mismatches']=='0' for r in rows('dyadic-checks')))
    checked(len(rows('music'))==42 and len(rows('music-sources'))==7)
    for r in rows('music'):
        if r['method']=='split':checked(float(r['audible']) < -330)
    checked(all(r['partition_diff']=='0' for r in rows('fir-runtime')))
    checked(all(r['right_code_changes']=='0' for r in rows('overload-recovery')))
    for r in rows('pipeline-long-m1'):
        checked(int(r['buffered_late'])==0 and float(r['finish_max_ms'])<=int(r['depth'])*float(r['period_ms']))
    import numpy as np
    with np.load(D/'traces-m1.npz') as z:
        for r in rows('bench-m1'):
            t=z[r['trial']][1];checked(len(t)==int(r['reps']) and np.sum(t>float(r['deadline_us']))==int(r['late']))
    import subprocess,sys
    subprocess.run([sys.executable,D/'pi4/verify.py'],check=True)
    for p in D.rglob('*.py'):ast.parse(p.read_text())
    for p in D.glob('*.md'):
        for dest in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' not in dest and not dest.startswith('#'):
                checked((p.parent/dest.split('#')[0]).exists())
    print(f"Verified {len(points)} compact operating points, {len(rows('runtime'))} runtime rows, {len(rows('music'))} music comparisons and {len(rows('bench-m1'))} native trials.")
if __name__=='__main__':main()
