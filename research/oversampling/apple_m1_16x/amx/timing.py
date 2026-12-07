"""Same input, kernel and scheduling comparisons. Run separately from the oracle."""
import argparse
import csv
import random
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
def run(exe, banks):
    rows=[]
    for k in [4096,65536]:
        for name,chunk in [('neon',128),('gemm',128),('panel-neon',128),('stride',128),
                           ('nt',128),('partial',32),('partial',128),('partial',512),('hot-gemm',128)]:
            workers=[1,2,4] if name in ('stride','neon','hot-gemm') else [1]
            for w in workers:
                rows.append((k,name,chunk,w))
    with (HERE/'timing.csv').open('w',buffering=1) as out:
        wr=csv.writer(out,lineterminator='\n')
        wr.writerow('repeat k kernel chunk workers block loops wall_s cpu_s ms_per_block cpu_per_wall'.split())
        for rep in range(1,4):
            random.Random(2910+rep).shuffle(rows)
            for k,name,chunk,w in rows:
                block=1024;loops=64 if k==4096 else 12
                result=subprocess.check_output([exe,banks/f'k{k}.bank',name,str(w),str(block),
                       str(loops),'bench','-','-',str(chunk)],text=True)
                wall,cpu,_=map(float,result.split(','))
                wr.writerow([rep,k,name,chunk,w,block,loops,wall,cpu,1000*wall/loops,cpu/wall])
    with (HERE/'profiles.txt').open('w') as out:
        for name,w in [('neon',1),('panel-neon',1),('gemm',1),('stride',1),('stride',2),
                       ('stride',4),('partial',1),('nt',1),('hot-gemm',4)]:
            result=subprocess.run([exe,banks/'k65536.bank',name,str(w),'1024','64',
                                   'profile','-','-','128'],check=True,capture_output=True,text=True)
            out.write(f'kernel={name} workers={w}\n{result.stderr}\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('banks',type=Path)
    p.add_argument('--exe',default='/tmp/contour-m1-amx')
    a=p.parse_args()
    run(a.exe,a.banks)
