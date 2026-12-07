"""Enclose the matched reference and spot-check all long playback finalists."""
import argparse
import csv
import json
import math
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'phase1_filter_design'))
from enclose import enclosure
from temporal import grid
from validate import ev


def analyze(folder):
    h=np.fromfile(folder/'k4096.f64','<f8')
    size=64*(len(h)-1)
    values=np.empty(size//2+1)
    assert grid(h,len(h),size,16,values)
    ny=size//32
    guard=736
    bound=lambda v: enclosure(v,math.fsum(abs(h))/16,math.pi/64)
    pb=bound(values[:ny-guard+1]); sb=bound(values[ny+guard:])
    (HERE/'reference-response.json').write_text(json.dumps({
        'k':4096,'output_rate':768000,'nfft':size,'guard_bins':11.5,
        'pass_deviation_bound_db':-20*math.log1p(-pb)/math.log(10),
        'stop_attenuation_lower_db':-20*math.log10(sb)},indent=2)+'\n')
    with (HERE/'frequency-probes.csv').open('w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['k','frequency_hz','target','signed_linear_deviation'])
        for k in [4096,65536,73728,81920,98304]:
            h=np.fromfile(folder/f'k{k}.f64','<f8')
            assert len(h)==16*k+1 and np.array_equal(h,h[::-1])
            edge=11.5*48000/k
            for hz,target in [(0,1),(20000,1),(24000-edge,1),(24000,0.5),
                              (24000+edge,0),(24000+edge*1.05,0),(28000,0),
                              (48000,0),(72000,0),(167000,0),(383000,0),(384000,0)]:
                # ev subtracts an integer target at high precision. The cutoff
                # is exactly half to working precision; record the residual to 1/2.
                value=ev(h,len(h),16,hz/768000, int(target))- (target-int(target))
                writer.writerow([k,hz,target,value])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('banks',type=Path)
    analyze(parser.parse_args().banks)
