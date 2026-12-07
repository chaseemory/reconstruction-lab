"""Exercise both asymmetric tile tails, positive/negative impulse and the drain."""
import argparse
import csv
import subprocess
from pathlib import Path
import tempfile
import numpy as np

p=argparse.ArgumentParser()
p.add_argument('banks',type=Path)
p.add_argument('--exe',default='/tmp/contour-m1-amx')
args=p.parse_args()
here=Path(__file__).resolve().parent
k=4096
block=k+71
h=np.fromfile(args.banks/f'k{k}.f64','<f8')
x=np.zeros((k+block,2))
x[k]=[1.,-.5]
x[k+13,1]=-0.
ideal=np.zeros((16*block,2))
ideal[:len(h)]=h[:,None]*np.array([1.,-.5])
with tempfile.TemporaryDirectory() as tmp,(here/'impulse.csv').open('w') as out:
    tmp=Path(tmp);x.tofile(tmp/'input')
    wr=csv.writer(out,lineterminator='\n')
    wr.writerow(['kernel','workers','channel_samples','peak_abs','tail_nonzero','copy_bit_errors'])
    for kernel in ['neon','stride','wings']:
        for workers in [1,2,4]:
            subprocess.run([args.exe,args.banks/f'k{k}.bank',kernel,str(workers),str(block),
                            '1','render',tmp/'input',tmp/'output','128'],check=True)
            y=np.fromfile(tmp/'output','<f8').reshape(ideal.shape)
            tail=np.count_nonzero(y[len(h):])
            missed=np.count_nonzero(y[::16].view('u8')!=x[k//2:k//2+block].view('u8'))
            peak=np.max(abs(y-ideal))
            assert tail==missed==0 and peak<=np.finfo(float).eps
            wr.writerow([kernel,workers,y.size,peak,tail,missed])
