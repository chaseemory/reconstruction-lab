"""Coordinates and archive access for the four fixed production candidates."""
from pathlib import Path
import sys, csv, json, hashlib
import numpy as np
HERE = Path(__file__).resolve().parent
XI = HERE.parent
sys.path.insert(0, str(XI))
from base import X, RATES, db, checksum, grid, masks, objective, response
from fixtures import jobs, is_history, protected_case, seedlist, transfer, init_large
from runtime3 import Quant
PROFILES = ('TPDF', 'Gentle', 'Deep', 'Rontist')
OLD_NAMES = {'TPDF':'flat', 'Gentle':'one_relaxed', 'Rontist':'hump2', 'Standard':'standard'}
VIEWS = ('full','audio','source','interior-audio','interior-source','lp40','lp55','lp120','protected-audio','protected-source')
def table(path):
    with Path(path).open() as f: return list(csv.DictReader(f))
def save(path, data):
    data=list(data)
    if not data: raise ValueError(f'empty table {path}')
    dest=HERE/path
    tmp=dest.with_suffix('.pending')
    with tmp.open('w') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for row in data for k in row)),lineterminator='\n')
        w.writeheader();w.writerows(data)
    tmp.replace(dest)
def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def banks():
    return json.loads((HERE/'implementation/banks.json').read_text())['configurations']
from functools import lru_cache
@lru_cache(None)
def bank(name,fs,b):
    if name=='Standard': return np.empty((0,4))
    r=next(r for r in banks() if (r['profile'],r['output_hz'],r['bits'])==(name,fs,b))
    s=np.array(r['nominal'],dtype='<f8').reshape(-1,4)
    assert checksum(s)==r['nominal_sha256']
    return s
