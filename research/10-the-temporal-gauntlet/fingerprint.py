"""Record exact native sources, bank words, host/compiler and published artifact hashes."""
from paths import *
import hashlib,json,platform,subprocess
import numpy,scipy,mpmath
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    files=list(D.glob('*.py'))+list(D.glob('*.csv'))+list(D.glob('*.npz'))+list((D/'figures').glob('*.png'))+list((D/'records').rglob('*.zst'))+list((D/'banks').glob('*.txt'))
    inputs=[V/'banks/9808/L16.packed',VI/'variants.cpp',VI/'trials.py',IX/'kernel.cpp',IX/'finalists.json',III/'free-sos.json',IV/'finalists.json',IV/'search.csv',IV/'search-banks.json']
    system=dict(machine=platform.machine(),os=platform.platform(),python=platform.python_version(),numpy=numpy.__version__,scipy=scipy.__version__,mpmath=mpmath.__version__,compiler=subprocess.check_output(['c++','--version'],text=True).splitlines()[0])
    (D/'fingerprints.json').write_text(json.dumps(dict(environment=system,inputs={p.name+' '+str(i):digest(p) for i,p in enumerate(inputs)},published={p.relative_to(D).as_posix():digest(p) for p in sorted(files)}),indent=2)+'\n')
if __name__=='__main__':main()
