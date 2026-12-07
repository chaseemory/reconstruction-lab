"""FP64 timing fixtures. Release candidates are generated separately at 80 digits."""
from sweep import ROOT, prototype
import numpy as np
import sys
from pathlib import Path
out=Path(sys.argv[1]); out.mkdir(exist_ok=True,parents=True)
for l in (2,4):
    for n in (9,513,1025,2049,4097,6145,8193,12289,16385,24577,32769,40961,49153,57345,65537,81921,98305,131073):
        prototype(np.kaiser(n,31),l).astype('<f8').tofile(out/f'{l}-{n}.bin')
prototype(np.kaiser(8193,31),4,23750/192000).astype('<f8').tofile(out/'strict.bin')
