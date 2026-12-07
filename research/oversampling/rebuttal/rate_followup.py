"""Short confirmatory beta36 runs for the three other starting conversions."""
import csv, os
from pi_run import D, ROOT, header, run

def main():
    exe=ROOT/'review-detail-scratch/target/release/interp-lab'
    with (D/'pi-other-rates.csv').open('w',buffering=1) as f:
        w=csv.writer(f); w.writerow([*header,'period','late4','late20','min4_us','queue_us'])
        for rate,l,n in [(44100,4,16385),(88200,2,8193),(96000,2,8193)]:
            h=D/f'coefficients/L{l}-N{n}-B36.f64'
            if l==4: h=ROOT/'phase1_filter_design/coefficients'/h.name
            out,err,_=run([exe,h,l,rate,128//l,'s4','single',6000,128,'device'],
                         dict(os.environ,CONTOUR_LAB_ABSOLUTE='1'))
            w.writerow([*out.split(','),*err.split(',')[1:]])
if __name__=='__main__': main()
