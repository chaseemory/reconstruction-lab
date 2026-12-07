"""Compare actual native output with the existing 192-bit independent direct oracle."""
import argparse
import csv
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'phase2_convolution'))
from accuracy import res


def check(args):
    with tempfile.TemporaryDirectory() as folder, (HERE / 'accuracy.csv').open('w') as out:
        result = Path(folder) / 'native'
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(['k','kernel','workers','block','stimulus','outputs_checked','peak_abs_error','copy_bit_errors'])
        for k in [4096,65536,98304]:
            prefix=args.banks/f'k{k}'
            h=np.fromfile(prefix.with_suffix('.f64'),'<f8')
            cases=[(name,w) for name in ['neon','gemm','stride'] for w in [1,2,4]] if k==4096 else [('stride',w) for w in [1,2,4]]
            for name,w in cases:
                # Exercise uneven worker partitions and final partial BLAS panels.
                block=37 if k==4096 else 137
                def render(mode,loops):
                    subprocess.run([args.exe,prefix.with_suffix('.bank'),name,str(w),str(block),str(loops),
                                    '0',mode,result],check=True,stdout=subprocess.DEVNULL,
                                   env={**os.environ,'CONTOUR_M1_GROUP':'32'})
                    return np.fromfile(result,'<f8').reshape(-1,2)
                if k==4096:
                    y=render('impulse',(k+block-1)//block+1)
                    ideal=np.zeros_like(y)
                    ideal[:len(h),0]=h
                    ideal[:len(h),1]=-.5*h
                    error=np.max(abs(y-ideal))
                    assert error <= 2**-52 and np.array_equal(y[len(h):],ideal[len(h):])
                    # Signed zero may differ in interpolated phases. The verbatim
                    # copy phase here copies exactly the impulse or positive zero.
                    # Right-channel input after the impulse is +0, not -0.
                    copies=np.count_nonzero(y[::16].view('u8')!=np.where(ideal[::16]==0,0.,ideal[::16]).view('u8'))
                    assert copies==0
                    writer.writerow([k,name,w,block,'complete impulse and tail',y.size,error,copies])
                raw=render('dump',3)
                x,y=raw[:k+block],raw[k+block:]
                assert len(y)==16*block
                copies=np.count_nonzero(x[k//2:k//2+block].view('u8')!=y[::16].view('u8'))
                indexes=[0,1,block//2,block-2,block-1]
                errors=[res(h,len(h),x,len(x),16,16*(k+i)+p,ch,y[16*i+p,ch])
                        for i in indexes for p in range(16) for ch in (0,1)]
                peak=max(map(abs,errors))
                assert copies==0 and peak<2e-12 and np.all(np.isfinite(y))
                writer.writerow([k,name,w,block,'signed noise / MPFR',len(errors),peak,copies])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('banks',type=Path)
    parser.add_argument('--exe',default='/tmp/contour-m1-16bench')
    check(parser.parse_args())
