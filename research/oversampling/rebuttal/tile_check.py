"""Compare identical full-tile arithmetic after eliminating a redundant per-tap branch."""
import csv
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from pi_run import ROOT,D,header,run

def refine(source):
    old='''                        if i + j + T + 1 < x.len() {
                            left[q] = vld1q_f64(x.get_unchecked(i + j + T + 1).as_ptr());
                        }'''
    new='''                        // B = output input-instants, i + T <= B, j < k/2.
                        // Thus i+j+T+1 <= B+k/2 < B+k <= x.len() for k >= 2.
                        left[q] = vld1q_f64(x.get_unchecked(i + j + T + 1).as_ptr());'''
    assert source.count(old)==1
    return source.replace(old,new)

def main():
    dest=ROOT/'review-tile-scratch'
    shutil.copytree(ROOT/'review-detail-scratch',dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('target'))
    p=dest/'src/sd.rs';p.write_text(refine(p.read_text()))
    subprocess.run(['cargo','build','--manifest-path',dest/'Cargo.toml','--locked','--offline','--release','-j2'],check=True)
    b=dest/'target/release'; env=dict(os.environ,CONTOUR_PQ=str(D/'coefficients/L4-N16385-B36.pq2'),CONTOUR_LAB_ABSOLUTE='1')
    h=ROOT/'phase1_filter_design/coefficients/L4-N16385-B36.f64'
    with tempfile.TemporaryDirectory() as tmp:
        for pattern in ('1','2,3,4,5,7','32','7,1,32,13,2,31,5'):
            out=Path(tmp)/'out'
            run([b/'packed-stream','stream',h,4,'sd4',D/'cross-input.f64',pattern,out],env)
            digest=hashlib.sha256(out.read_bytes()).hexdigest()
            expected=dict(line.split() for line in (D/'pi-cross.sha256').read_text().splitlines())
            assert digest==expected['sd4']
    with (D/'pi-tile-isolated.csv').open('w',buffering=1) as f:
        w=csv.writer(f);w.writerow(['kernel','median_us','cycles_per_block','instructions_per_block'])
        for kind in ('s4','sd4','sd4','s4'):
            out,err,_=run(['taskset','-c','2','perf','stat','-x,','-e','cycles:u,instructions:u',b/'packed-stream',
                           'time',h,4,kind,32,700],env)
            counts={a[2]:int(a[0]) for line in err.splitlines() if len(a:=line.split(','))>=3 and a[2] in ('cycles:u','instructions:u')}
            w.writerow([kind,out.split(',')[5],counts['cycles:u']/4900,counts['instructions:u']/4900])
    with (D/'pi-tile-paced.csv').open('w',buffering=1)as f,(D/'pi-tile-environment.jsonl').open('w') as g:
        w=csv.writer(f);w.writerow(['case',*header,'period','late4','late20','min4_us','queue_us'])
        for case,mode,count in [('tile-gestures','gestures',450000),('tile-profiles','profiles',45000)]:
            trace=D/(case+'-blocks.tmp')
            out,err,samples=run([b/'interp-lab',h,4,48000,32,'sd4','single',count,128,mode],
                                dict(env,CONTOUR_LAB_TRACE=str(trace),CONTOUR_STAGE=str(D/(case+'-stages.csv'))))
            w.writerow([case,*out.split(','),*err.split(',')[1:]])
            for sample in samples:g.write(json.dumps([case,*sample])+'\n')
            subprocess.run(['gzip','-f',trace],check=True)
if __name__=='__main__': main()
