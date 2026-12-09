"""Short offline Cortex-A72 benchmark using previously built Part III/bench. No ALSA access."""
import csv
import os
from pathlib import Path
import subprocess
import sys

def main(exe,folder):
    rows=[]
    for p in sorted(folder.glob('*.txt')):
        name,rate=p.stem.split('-');fs=int(rate)
        for b in (24,32):
            if '[playing]' in subprocess.check_output(['mpc','status'],text=True):
                raise SystemExit('Stopped for active MPD playback')
            devices=Path('/proc/asound').glob('card*/pcm*p/sub*/status')
            if any('state: RUNNING' in q.read_text() for q in devices):
                raise SystemExit('Stopped for active PCM playback')
            n=700;trace=folder/'trace.csv'
            v=subprocess.check_output([exe,rate,str(b),'4','2048',str(n),'0',p,trace],text=True,env={**os.environ,'IX_PIN':'3'})
            cpu,wall,cyc,ins,checksum=v.strip().split(',')
            w=sorted(float(row[0]) for row in csv.reader(trace.read_text().splitlines()))
            rows.append(dict(design=name,fs=fs,bits=b,frames=n*2048,cpu_pct=100*float(cpu)*fs/(n*2048),
                cycles_frame=int(cyc)/(n*2048),instructions_frame=int(ins)/(n*2048),p99_work_us=w[int(.99*n)-1],
                max_work_us=w[-1],checksum=checksum))
    with (folder/'pi-cost.csv').open('w') as f:
        out=csv.DictWriter(f,list(rows[0]),lineterminator='\n');out.writeheader();out.writerows(rows)
if __name__=='__main__':main(*(Path(v).resolve() for v in sys.argv[1:]))
