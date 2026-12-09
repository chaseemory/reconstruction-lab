"""Seven matched, private, un-EQ'd excerpts using Lab X's original decode and crop."""
from base import *
from importlib.util import spec_from_file_location,module_from_spec
import argparse
def main():
    p=argparse.ArgumentParser();p.add_argument('private_manifest');arg=p.parse_args()
    spec=spec_from_file_location('gauntlet_music',X/'programme.py');module=module_from_spec(spec);spec.loader.exec_module(module)
    module.init_large()
    module.candidates=lambda fs,b:((r['name'],np.array(r['sos']),'XI',r['name']) for r in all_banks() if r['fs']==fs)
    module.table=lambda filename,records:write('music.csv',records)
    module.music(arg.private_manifest)
if __name__=='__main__':main()
