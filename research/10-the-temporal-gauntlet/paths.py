"""Locate the original labs in either published or working checkout."""
from pathlib import Path
import os, sys
D = Path(__file__).resolve().parent
def labpath(number, working):
    return next(D.parent.glob(f'{number:02}-*'), D.parent/working)
V = labpath(5,'pi4_bandwidth')
VI = labpath(6,'arithmetic_vi')
IX = labpath(9,'quantizer_strikes_back')
IV = IX/'part-iv'
III = IX/'part-iii'
TMP = Path(os.getenv('GAUNTLET_TMP','/tmp/gauntlet-x'))
TMP.mkdir(exist_ok=True,parents=True)
sys.path[:0]=[str(VI),str(IV),str(III)]
