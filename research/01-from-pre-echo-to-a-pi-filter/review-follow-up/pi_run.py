"""Run in the dedicated Pi lab. Monitor MPD, retain native output and telemetry."""
import csv,os,sys,json,time,subprocess
from pathlib import Path
ROOT=Path('research/01-from-pre-echo-to-a-pi-filter')
sys.path.insert(0,str(ROOT/'pi4-benchmarks'))
from matrix import header,mpd_idle,observe
D=ROOT/'review-follow-up'
COEFF=ROOT/'filter-design/coefficients'
def run(cmd, env=None):
    if not mpd_idle(): raise SystemExit('MPD is playing')
    p=subprocess.Popen(list(map(str,cmd)),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env)
    samples=[]
    while True:
        try:
            out,err=p.communicate(timeout=2)
            break
        except subprocess.TimeoutExpired:
            samples.append(observe())
            if not mpd_idle():
                p.terminate();p.wait();raise SystemExit('Playback started')
    if p.returncode:raise RuntimeError(err)
    return out.strip(),err.strip(),samples
def main():
    review=ROOT/'independent-review/kernels/target/release/review-kernels'
    harness=ROOT/'review-timing-scratch/target/release/interp-lab'
    coeff=COEFF/'L4-N16385-B36.f64'
    with (D/'pi-isolated.csv').open('w',buffering=1) as f:
        w=csv.writer(f);w.writerow(['beta','n','l','block','kernel','loops','median_us','min_us','checksum'])
        for beta in (35,36):
            for kind in ('s4','sd4','sd4','s4'):
                out,_,_=run(['taskset','-c','2',review,'time',COEFF/f'L4-N16385-B{beta}.f64',4,kind,32,700])
                w.writerow([beta,*out.split(',')])
    with (D/'pi-paced.csv').open('w',buffering=1) as f,(D/'pi-environment.jsonl').open('w',buffering=1) as g:
        w=csv.writer(f);w.writerow(['case',*header,'period','late4','late20','min4_us','queue_us'])
        for case,kind,pace,blocks in [('s4-control','s4','gestures',450000),('sd4-control','sd4','gestures',450000)]:
            env=dict(os.environ,CONTOUR_LAB_ABSOLUTE='1',CONTOUR_LAB_TRACE=str(D/f'{case}-blocks.tmp'))
            out,err,samples=run([harness,coeff,4,48000,32,kind,'single',blocks,128,pace],env)
            w.writerow([case,*out.split(','),*err.split(',')[1:]])
            for sample in samples:g.write(json.dumps([case,*sample])+'\n')
            subprocess.run(['gzip','-f',D/f'{case}-blocks.tmp'],check=True)
if __name__=='__main__':main()
