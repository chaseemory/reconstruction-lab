"""Aggregate by recording for percentiles and by accepted-grid frames for clip rates."""
import csv
import json
import math
from pathlib import Path
import numpy as np

D=Path(__file__).resolve().parent
NAMES={'flat':'Flat','mild_cut':'Mild cut','tonal':'Listening','corrective_eq':'Headphone EQ','corrective':'Headphone EQ + loudness'}
PADS=range(4)
def db(v): return 20*math.log10(v) if v>0 else -math.inf
def q(x,p): return float(np.percentile(x,p))
def summarize(records,factor=4):
    out={}
    for profile in NAMES:
        rows=[r for r in records if r['profile']==profile]
        if not rows: continue
        peaks=[db(r['peak']) for r in rows]
        deltas=[db(r['peak']/r['source_peak']) for r in rows]
        srct=sum(r['source_frames']/r['rate'] for r in rows)
        time=sum(r['sink_frames']/(factor*r['rate']) for r in rows)
        frames=sum(r['sink_frames'] for r in rows)
        entry=dict(tracks=len(rows),src_seconds=srct,sink_seconds=time,frames=frames,
                   src_max=max(db(r['source_peak']) for r in rows),
                   peak_quantiles=[q(peaks,p) for p in (0,50,90,95,99,100)],
                   interpolation_rise_db=[q(deltas,p) for p in (50,95,100)],
                   worst_id=max(rows,key=lambda r:r['peak'])['id'],levels={})
        for pad in PADS:
            counts=[r['levels'][pad] for r in rows]
            n=sum(c['frames'] for c in counts)
            entry['levels'][pad]=dict(tracks=sum(c['frames']>0 for c in counts),frames=n,
               channel_samples=sum(c['samples'] for c in counts),frames_per_million=n*1e6/frames,
               runs=sum(c['runs'] for c in counts),
               longest_ms=max(c['longest']*1000/(factor*r['rate']) for r,c in zip(rows,counts)),
               clipped_seconds=sum(c['frames']/(factor*r['rate']) for r,c in zip(rows,counts)),
               source_clipped_tracks=sum(r['source_over'][pad]>0 for r in rows),
               only_after_tracks=sum(r['source_over'][pad]==0 and c['frames']>0 for r,c in zip(rows,counts)))
        if all('limiter' in r for r in rows):
            es=0.;res=0.;changes=[]
            for r in rows:
                ls=r['limiter']; e=ls['input_energy']; d1=ls['delta_cross']/e; d2=ls['delta_energy']/e
                match=1/math.sqrt(1-2*d1+d2); a=match-1
                er=max(0,a*a-2*match*a*d1+match*match*d2)
                es+=e/r['rate'];res+=e/r['rate']*er
                changes.append(-db(match))
            entry['limiter']=dict(clipped_frames=sum(r['limiter']['over'] for r in rows),
                max_gr=max(r['limiter']['max_reduction_db'] for r in rows),
                tracks_gr=sum(r['limiter']['reduced']>0 for r in rows),
                duty=100*sum(r['limiter']['reduced']/(factor*r['rate']) for r in rows)/time,
                median_change=q(changes,50),most_change=min(changes),
                matched_error_dbr=10*math.log10(res/es) if res else None)
        out[profile]=entry
    return out
if __name__=='__main__':
    for stem,filename,factor in [('full','summary',4),('full2','summary-2x',2)]:
        rows=[json.loads(l) for l in (D/(stem+'.jsonl')).open()]
        assert len(rows)==455 and len({(r['id'],r['profile']) for r in rows})==455
        (D/(filename+'.json')).write_text(json.dumps(summarize(rows,factor),indent=2,allow_nan=False)+'\n')
