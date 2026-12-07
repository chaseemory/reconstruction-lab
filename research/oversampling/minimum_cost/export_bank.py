"""Generate one high-precision prototype and export all four raw and direct-packed subsets."""
import argparse
import hashlib
import math
from common import FACTORS, design, subsets
from pathlib import Path

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--k',required=True,type=int,help='even support in input sample intervals')
    parser.add_argument('--beta',required=True,type=float)
    parser.add_argument('--quadratic',type=float,default=0,help='coefficient a in 1+a*u²')
    parser.add_argument('destination',type=Path)
    args=parser.parse_args()
    if args.k<2 or args.k%2 or args.k>1000000:parser.error('K must be even and between 2 and 1000000')
    if not 0<args.beta<=40 or not math.isfinite(args.quadratic):parser.error('use the studied beta range (0,40] and a finite shape coefficient')
    args.destination.mkdir(parents=True,exist_ok=True)
    master=design(args.k,args.beta,args.quadratic)
    for factor in FACTORS:
        raw,_,_,_,packed=subsets(master,factor)
        for extension,values in [('f64',raw),('packed',packed)]:
            path=args.destination/f'L{factor}.{extension}'
            path.write_bytes(values.tobytes())
            print(hashlib.sha256(path.read_bytes()).hexdigest(),path.name)
if __name__=='__main__':main()
