"""Compiler-monitored qualification after concurrent compile activity was identified."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from array import array
import gzip,math
from conditions import condition,ELIGIBLE
from qualify import GROUPS,passes

def snapshot():
    compilers=[]
    for p in Path('/proc').glob('[0-9]*/comm'):
        try:name=p.read_text().strip()
        except OSError:continue
        if name in ('cargo','rustc'):compilers.append(name)
    return dict(epoch=time.time(),compilers=sorted(compilers),
                temperature_mC=int(Path('/sys/class/thermal/thermal_zone0/temp').read_text()),
                load1=Path('/proc/loadavg').read_text().split()[0])

root=Path('results')
def evidence(label,block):
    out=[]
    for path in root.glob('*/'+str(label)+'-r*.json'):
        meta=json.loads(path.read_text())
        if meta['block']!=block or condition(root,meta) not in ELIGIBLE:continue
        a=array('q');a.frombytes(gzip.decompress(path.with_suffix('.bin.gz').read_bytes()))
        if sys.byteorder!='little':a.byteswap()
        finish=sorted(a[1::2]);period=block*1e9/48000
        assert len(finish)==meta['blocks']
        native=meta['native'].split(',')
        out.append((float(native[8]),finish[math.ceil(.999*len(finish))-1]/period,int(native[12]),len(finish)*block/48000))
    return out

def trial(label,block,seconds):
    controls=root/'controls';controls.mkdir(exist_ok=True)
    n=1
    while (root/f'quiet{block}_{seconds}_{n}'/f'{label}-r1.json').exists():n+=1
    cohort=f'quiet{block}_{seconds}_{n}'
    clear=0
    while clear<2:
        state=snapshot()
        clear=clear+1 if not state['compilers'] and state['temperature_mC']<78000 else 0
        if clear<2:time.sleep(3)
    states=[state]
    cmd=[sys.executable,'pi.py',cohort,str(seconds),'1',str(block),str(label)]
    proc=subprocess.Popen(cmd)
    while proc.poll() is None:
        states.append(snapshot());time.sleep(1)
    assert proc.returncode==0
    states.append(snapshot())
    (controls/f'{cohort}-{label}-r1.monitor').write_text(json.dumps(states)+'\n')
    print('build observed',any(v['compilers'] for v in states),flush=True)

def main():
    os.sched_setaffinity(0,{0})
    edges=json.loads(Path('edges.json').read_text());selected={}
    for budget,labels in GROUPS.items():
        cap=(budget+2)/100
        for lab in sorted(labels,key=lambda l:edges[str(l)],reverse=True):
            for block in (128,256,512):
                rows=evidence(lab,block)
                while len(rows)<2:
                    trial(lab,block,8);rows=evidence(lab,block)
                if not passes(rows,cap):
                    if block==256 and min(r[0] for r in rows)>cap+.01:break
                    continue
                # If a compile affected this configuration, require two NEW monitored long repeats.
                affected=(lab,block) in ((9808,256),(9855,256))
                def completed():
                    if not affected:return sum(r[3]>=90 for r in rows)
                    return sum(condition(root,m)=='monitored-clear' and m['blocks']*m['block']>=48000*90
                               for p in root.glob(f'quiet{block}_*/{lab}-r1.json') for m in [json.loads(p.read_text())])
                while completed()<2 and passes(rows,cap):
                    trial(lab,block,90);rows=evidence(lab,block)
                if passes(rows,cap) and completed()>=2:
                    selected[budget]=dict(label=lab,edge=edges[str(lab)],block=block)
                    break
            if budget in selected:break
        (root/'selection.json').write_text(json.dumps(selected,indent=2)+'\n')
        print('controlled qualified',budget,selected.get(budget),flush=True)
if __name__=='__main__':main()
