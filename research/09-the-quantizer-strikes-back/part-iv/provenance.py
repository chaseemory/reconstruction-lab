"""Fingerprint the numerical archive and its historical inputs for a completed run."""
from shared import HERE
import hashlib
import json
import platform
import subprocess
import sys
import mpmath
import scipy
import matplotlib
import numpy
def main():
    inputs=['kernel.cpp','measure.py','native.py','external.py','bench.cpp','design.py','music-sources.csv','finalists.json',
            'low-gain.csv','part-iii/free-sos.json','part-iii/stability.py','part-iii/guard.py','part-iii/highmeter.py',
            'part-iii/free_sos.py','part-iii/meter.cpp','part-iii/runtime3.py','part-iii/study.py','part-iii/worker.csv']
    files=[p.name for p in HERE.iterdir() if p.suffix in ('.csv','.npz','.png','.json','.py') and p.name!='provenance.json']
    paths=sorted(files+['../'+name for name in inputs])
    record=dict(cpu=platform.machine(),model=subprocess.check_output(['sysctl','-n','machdep.cpu.brand_string'],text=True).strip(),
        system=platform.platform(),python=sys.version.split()[0],numpy=numpy.__version__,scipy=scipy.__version__,
        mpmath=mpmath.__version__,matplotlib=matplotlib.__version__,
        compiler=subprocess.check_output(['c++','--version'],text=True).splitlines()[0],
        sha256={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in paths})
    (HERE/'provenance.json').write_text(json.dumps(record,indent=2)+'\n')
if __name__=='__main__':main()
