"""Independently reconstruct models from complete traces and summarize stage evidence."""
import csv
import gzip
import json
from pathlib import Path
import numpy as np

D=Path(__file__).resolve().parent

def read_cases(path):
    with path.open() as f:
        return list(csv.DictReader(f))

def main():
    report={}
    for case in read_cases(D/'pi-paced.csv')+read_cases(D/'pi-detail.csv')+read_cases(D/'pi-tile-paced.csv'):
        key=case['case']
        with gzip.open(D/(key+'-blocks.tmp.gz'),'rt') as f:
            data=np.loadtxt(f,delimiter=',',dtype=np.int64)
        block=int(case['block'])*int(case['l'])
        rate=int(case['rate'])*int(case['l'])
        period=int(case['period'])
        assert len(data)==int(case['blocks'])
        frame=np.arange(len(data))*block
        burst=((frame+block+period-1)//period)*period
        delay=(burst-frame)/rate*1e6+data[:,0]/1000
        work=data[:,1]/1000
        counts=[int(sum(delay>2e6*period/rate)),int(sum(delay>(rate//50)/rate*1e6))]
        assert counts==[int(case['late4']),int(case['late20'])]
        assert abs(max(delay)-float(case['queue_us']))<0.002
        assert abs(max(work)-float(case['max_us']))<0.002
        stats=dict(blocks=len(data),peak_required_queue_ms=max(delay)/1000,above_work_667us=int(sum(work>667)),
                   above_work_1ms=int(sum(work>1000)),late_reserve=counts)
        stages=D/(key+'-stages.csv')
        if stages.exists():
            rows=read_cases(stages)
            assert len(rows)==sum((np.arange(len(work))<10)|(work>600))
            peak=max(rows,key=lambda row:float(row['work_us']))
            assert abs(float(peak['work_us'])-max(work))<.002 or max(work)<=600
            if max(work)>600:
                stats['max_work_stage']={k:float(v) for k,v in peak.items()}
            if key=='dual-stages':
                slow=[r for r in rows if float(r['work_us'])>1000]
                def median(field):
                    return float(np.median([float(r[field]) for r in slow])) if slow else None
                stats['over_1ms_stage_medians']={k:median(k) for k in rows[0] if k!='block'}
                ids=np.flatnonzero(delay>4000)
                starts=[i for i in ids if i==0 or delay[i-1]<=4000]
                byblock={int(r['block']):r for r in rows}
                stats['4ms_episode_onsets']=[dict(block=int(i),work_us=work[i],lag_ms=delay[i]/1000,stage=byblock.get(i)) for i in starts]
        report[key]=stats
    (D/'trace-check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__': main()
