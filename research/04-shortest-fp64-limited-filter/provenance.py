"""Record the reusable lab source versions, fixture and optional external control."""
from reference import *
import hashlib,json,platform,scipy
def hash_file(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
    files=['01-from-pre-echo-to-a-pi-filter/apple-silicon/precise.c','01-from-pre-echo-to-a-pi-filter/apple-silicon/amx/probe.cpp','03-one-prototype-for-2x-4x-8x-and-16x/runtime.cpp','02-what-a-million-taps-bought/ddgrid.cpp','02-what-a-million-taps-bought/lab.py','02-what-a-million-taps-bought/setup.py','02-what-a-million-taps-bought/native.cpp','02-what-a-million-taps-bought/tightbands.py','02-what-a-million-taps-bought/validate_timing.py','01-from-pre-echo-to-a-pi-filter/filter-design/response.c']
    details=dict(mac=platform.platform(),cpu=subprocess.check_output(['sysctl','-n','machdep.cpu.brand_string'],text=True).strip(),python=sys.version,numpy=np.__version__,scipy=scipy.__version__,mpmath=mp.__version__ if hasattr(mp,'__version__') else '1.3.0',clang=subprocess.check_output(['clang','--version'],text=True).splitlines()[0],mpfr=subprocess.check_output(['pkg-config','--modversion','mpfr'],text=True).strip(),research_sources={f:hash_file(R/f) for f in files},public_trumpet_sha256=hash_file(sys.argv[1]))
    if len(sys.argv)>2:details['external_device_quantizer_sha256']=hash_file(sys.argv[2])
    (D/'provenance.json').write_text(json.dumps(details,indent=2)+'\n')
if __name__=='__main__':main()
