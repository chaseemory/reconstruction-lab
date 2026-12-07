"""Interleave the outside-in BLAS candidate with both previous kernels."""
import argparse
import csv
from pathlib import Path
import random
import subprocess

HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('banks',type=Path)
p.add_argument('--exe',default='/tmp/contour-m1-amx')
args=p.parse_args()
with (HERE/'wings-timing.csv').open('w',buffering=1) as f:
    wr=csv.writer(f,lineterminator='\n')
    wr.writerow('repeat k kernel workers block loops wall_s cpu_s ms_per_block cpu_per_wall'.split())
    for rep in range(1,4):
        rows=[(k,name,w) for k in [4096,65536,98304] for name in ['neon','stride','wings']
              for w in ([1] if name=='neon' else [1,2,4])]
        random.Random(9980+rep).shuffle(rows)
        for k,name,w in rows:
            loops=48 if k==4096 else 12
            raw=subprocess.check_output([args.exe,args.banks/f'k{k}.bank',name,str(w),'1024',
                                         str(loops),'bench','-','-','128'],text=True)
            wall,cpu,_=map(float,raw.split(','))
            wr.writerow([rep,k,name,w,1024,loops,wall,cpu,1000*wall/loops,cpu/wall])
with (HERE/'wings-profile.txt').open('w') as f:
    subprocess.run([args.exe,args.banks/'k65536.bank','wings','1','1024','64','profile','-','-','128'],
                   stdout=subprocess.DEVNULL,stderr=f,check=True)
