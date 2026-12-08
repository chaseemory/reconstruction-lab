"""Uninstrumented streaming times plus kernel-accounted P/E CPU time."""
import argparse
import csv
import random
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('banks',type=Path)
p.add_argument('--exe',default='/tmp/contour-m1-amx')
opts=p.parse_args()
with (HERE/'streaming.csv').open('w',buffering=1) as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow('mode rep k kernel workers loops wall_s cpu_s p_ticks all_ticks mean_us p99_us max_response_us tick_us checksum p_cpu_per_wall e_cpu_per_wall'.split())
    for mode in ['account','paced']:
        names=['stride','wings'] if mode=='paced' else ['neon','stride','wings']
        for rep in (1,2):
            cases=[(65536,name,n) for name in names for n in [1,2,4]]
            if mode=='paced':
                cases=[(k,name,n) for name in names for k,n in [(65536,1),(65536,2),(98304,4)]]
            random.Random(289+rep).shuffle(cases)
            for k,name,n in cases:
                loops=375 if mode=='paced' else 32
                vals=subprocess.check_output([opts.exe,opts.banks/f'k{k}.bank',name,str(n),'1024',
                                              str(loops),mode,'-','-','128'],text=True).strip().split(',')
                wall,cpu,pt,total,_,_,_,tick,_=map(float,vals)
                assert 0<=pt<=total and abs(total*tick*1e-6-cpu)<max(.01,.02*cpu)
                w.writerow([mode,rep,k,name,n,loops,*vals,pt*tick*1e-6/wall,(total-pt)*tick*1e-6/wall])
