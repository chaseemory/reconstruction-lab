"""Record the reusable lab source versions, fixture and optional external control."""
from reference import *
import hashlib,json,platform,scipy
def hash_file(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
    files=['apple_m1_16x/precise.c','apple_m1_16x/amx/probe.cpp','canonical_reuse/runtime.cpp','transient_reconstruction/ddgrid.cpp','transient_reconstruction/lab.py','transient_reconstruction/setup.py','transient_reconstruction/native.cpp','transient_reconstruction/tightbands.py','transient_reconstruction/validate_timing.py','phase1_filter_design/response.c']
    details=dict(mac=platform.platform(),cpu=subprocess.check_output(['sysctl','-n','machdep.cpu.brand_string'],text=True).strip(),python=sys.version,numpy=np.__version__,scipy=scipy.__version__,mpmath=mp.__version__ if hasattr(mp,'__version__') else '1.3.0',clang=subprocess.check_output(['clang','--version'],text=True).splitlines()[0],mpfr=subprocess.check_output(['pkg-config','--modversion','mpfr'],text=True).strip(),research_sources={f:hash_file(R/f) for f in files},public_trumpet_sha256=hash_file(sys.argv[1]))
    if len(sys.argv)>2:details['external_device_quantizer_sha256']=hash_file(sys.argv[2])
    (D/'provenance.json').write_text(json.dumps(details,indent=2)+'\n')
if __name__=='__main__':main()
