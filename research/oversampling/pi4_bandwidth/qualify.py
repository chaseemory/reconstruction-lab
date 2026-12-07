"""Run on Pi. Compare block sizes and confirm the widest measured candidate for each budget."""
from pathlib import Path
from array import array
import gzip
import json
import math
import subprocess
import sys

ROOT=Path('results')
EDGE=json.loads(Path('edges.json').read_text()) if __name__=='__main__' else {}
GROUPS={50:[9800,9805,9808,9810],65:[9845,9850,9855,9858],75:[9860,9870,9873,9875],85:[9880,9885,9888,9890]}

def rows(label,block):
    out=[]
    for p in ROOT.glob('*/'+str(label)+'-r*.json'):
        m=json.loads(p.read_text())
        if m['block']!=block:continue
        a=array('q');a.frombytes(gzip.decompress(p.with_suffix('.bin.gz').read_bytes()))
        if sys.byteorder!='little':a.byteswap()
        finish=sorted(a[1::2]);period=block*1e9/48000
        assert len(finish)==m['blocks']
        r=m['native'].split(',')
        out.append((float(r[8]),finish[math.ceil(.999*len(finish))-1]/period,int(r[12]),len(finish)*block/48000))
    return out

def trial(cohort,sec,reps,block,*labels):
    subprocess.run([sys.executable,'pi.py',cohort,str(sec),str(reps),str(block),*map(str,labels)],check=True)

def passes(records,cap):
    return records and max(x[0] for x in records)<=cap and max(x[1] for x in records)<=.9 and sum(x[2] for x in records)==0

def main():
    trial('bracket',8,2,128,9808,9858,9873,9888,9890)
    selected={}
    for pct,labels in GROUPS.items():
        cap=(pct+2)/100
        for label in sorted(labels,key=lambda x:EDGE[str(x)],reverse=True):
            # 128, 256 and 512 all use the same FIR and carry complete input history.
            # If 128 is over budget, measure at 256 before excluding it on cost.
            for block in (128,256,512):
                hist=rows(label,block)
                if not hist:
                    trial('probe'+str(block),10,2,block,label)
                    hist=rows(label,block)
                if not passes(hist,cap):
                    # A design that exceeds the cap twice at 256 by more than a point
                    # has no plausible scheduling-only reason to pursue an even larger block.
                    if block==256 and min(x[0] for x in hist)>cap+.01:break
                    continue
                if sum(x[3]>=90 for x in hist)<2:
                    trial('confirm'+str(block),90,2,block,label)
                    hist=rows(label,block)
                if passes(hist,cap):
                    selected[pct]=dict(label=label,edge=EDGE[str(label)],block=block)
                    break
            if pct in selected:break
        (ROOT/'selection.json').write_text(json.dumps(selected,indent=2)+'\n')
        print('qualified',pct,selected.get(pct),flush=True)
if __name__=='__main__':main()
