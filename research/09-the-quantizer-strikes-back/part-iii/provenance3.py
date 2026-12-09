"""Fingerprint the prior evidence, new recipes, local tools and native fixture inputs."""
from pathlib import Path
import hashlib,json,platform,subprocess,sys
import numpy,scipy
P=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    previous=['kernel.cpp','finalists.json','verification.csv','pi4/capture-runs.csv','pi4/usb-noise.csv','pi4/usb_pipeline.cpp','pi4/worker.csv']
    recipes=['picks.json','shelves.json','bounded.json','free-sos.json']
    info=dict(machine=platform.machine(),platform=platform.platform(),cpu=subprocess.check_output(['sysctl','-n','machdep.cpu.brand_string'],text=True).strip(),
        python=sys.version,numpy=numpy.__version__,scipy=scipy.__version__,compiler=subprocess.check_output(['c++','--version'],text=True).splitlines()[0],
        historical_sha256={f:digest(P.parent/f) for f in previous},recipe_sha256={f:digest(P/f) for f in recipes})
    (P/'provenance.json').write_text(json.dumps(info,indent=2)+'\n')
if __name__=='__main__':main()
