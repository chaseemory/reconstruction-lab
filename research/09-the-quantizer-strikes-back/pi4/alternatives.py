"""Export documented lower-gain and deep NTFs alongside the compact finalists."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from design import bank,read,D
def configs(dest):
    rows=[]
    opts=read('low-gain.csv')
    for p in json.loads((D/'finalists.json').read_text()):
        fs=p['fs'];b=p['bits']
        if fs<700000:continue
        if p['policy']=='target':
            r=next(r for r in opts if (r['fs'],r['bits'])==(str(fs),str(b)))
            arr=bank(fs,int(r['order']),r['kind'],float(r['rp']),float(r['rs']))
            rows.append(('lowgain',fs,b,int(r['order']),arr))
        rows.append(('compact' if p['policy']=='target' else 'deep',fs,b,p['n'],p['sos']))
    dest.mkdir(parents=True,exist_ok=True)
    for name,fs,b,n,h in rows:
        (dest/f'{name}-{fs}-{b}.txt').write_text(''.join(f'{x:.17g}\n' for r in h for x in r))
if __name__=='__main__':configs(Path(sys.argv[1]))
