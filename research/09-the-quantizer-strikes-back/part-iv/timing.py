"""Use the unchanged chapter benchmark, measured stereo kernel work only."""
from shared import *
import argparse
import os
import subprocess
import tempfile
import time

def stage(directory):
    directory.mkdir(exist_ok=True,parents=True)
    for bank in json.loads((HERE/'finalists.json').read_text()):
        np.savetxt(directory/f"{bank['design']}-{bank['fs']}.txt",np.array(bank['sos']).reshape(-1),fmt='%.17g')
    for fs in RATES:
        np.savetxt(directory/f'deep-{fs}.txt',references(fs,32)['deep'].reshape(-1),fmt='%.17g')

def main():
    # Pi reuses the previously reviewed Part III executable. Its native S32 code
    # is identical for a given section count and includes the Cortex-A72 counters.
    parser=argparse.ArgumentParser()
    parser.add_argument('--export',type=Path)
    args=parser.parse_args()
    if args.export:
        stage(args.export);return
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp);stage(root);exe=root/'bench'
        subprocess.run(['c++','-O3','-std=c++17','-mcpu=native','-ffp-contract=off','-pthread',
                        HERE.parent/'bench.cpp','-o',exe],check=True)
        rows=[]
        for repeat in range(3):
            for path in sorted(root.glob('*.txt'),reverse=bool(repeat%2)):
                label,rate=path.stem.split('-');fs=int(rate)
                for b in [24,32]:
                    reps=480;trace=root/'trace'
                    raw=subprocess.check_output([exe,str(fs),str(b),'4','2048',str(reps),'0',path,trace],text=True)
                    cpu,elapsed,cycles,ins,checksum=raw.strip().split(',')
                    w=np.loadtxt(trace,delimiter=',')[:,0]
                    frames=2048*reps
                    rows.append(dict(design=label,fs=fs,bits=b,repeat=repeat,frames=frames,
                        cpu_pct=float(cpu)*fs/frames*100,p99_work_us=np.quantile(w,.99),max_work_us=max(w),
                        cycles_per_frame=int(cycles)/frames,instructions_per_frame=int(ins)/frames))
        save('m1-cost.csv',rows)
if __name__=='__main__':main()
