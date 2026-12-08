"""Run on the Pi after the paced trials. Hash the raw native stereo output."""
from pathlib import Path
import hashlib,json,subprocess
data=json.loads(Path('fingerprints.json').read_text())
for label,r in data.items():
    for suffix in ('lanes','history'):
        assert hashlib.sha256(Path(label+'.'+suffix).read_bytes()).hexdigest()==r[suffix+'_sha256']
    result=subprocess.check_output(['./fingerprint',str(r['k']),str(r['frames']),label+'.history',label+'.lanes'])
    assert len(result)==32*r['frames']*8
    r['pi4_sha256']=hashlib.sha256(result).hexdigest()
    assert r['m1_sha256']==r['pi4_sha256']
Path('results/fingerprints.json').write_text(json.dumps(data,indent=2)+'\n')
