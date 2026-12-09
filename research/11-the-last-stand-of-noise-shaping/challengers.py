"""Freeze the independent direct-pole challengers using spectral results alone."""
from base import *
def main():
    trials=[r for p in sorted((D/'checkpoints').glob('pole-*.json')) for r in json.loads(p.read_text())]
    chosen=[]
    for name,cap,limit,draw in [('gentle',.25,6,1.),('twopole',1.,2,3.)]:
        eligible=[r for r in trials if r['accepted'] and r['cap']==cap and r['n']<=limit and r['draw5']<=draw]
        r=max(eligible,key=lambda x:x['source'])
        for fs in RATES:
            chosen.append(dict(name=name,fs=fs,sos=r['sos'],sha256=checksum(r['sos']),origin={k:r[k] for k in ('n','cap','shape','trial','draw5','source')},coordinate='normalized source Nyquist'))
    simple=[]
    for name,shape in [('one_strict','strict'),('one_relaxed','relaxed')]:
        r=max((r for r in trials if r['accepted'] and r['cap']==1 and r['n']==2 and r['shape']==shape),key=lambda r:r['source'])
        for fs in RATES:
            simple.append(dict(name=name,fs=fs,sos=r['sos'],sha256=checksum(r['sos']),origin={k:r[k] for k in ('n','cap','shape','trial','draw5','source')},coordinate='normalized source Nyquist'))
    (D/'one-section.json').write_text(json.dumps(simple,indent=2)+'\n')
    (D/'challengers.json').write_text(json.dumps(chosen,indent=2)+'\n')
if __name__=='__main__':main()
