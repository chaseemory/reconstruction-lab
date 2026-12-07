"""Classify historical and monitored cohorts without reference to their timing outcome."""
from pathlib import Path
import json
# Start of the first verified load step, confirm256/9808-r2. Older misses remain included.
CUTOFF=1796680342.7227132

def condition(root,meta):
    cohort=meta['cohort'];label=meta['profile']
    trace=Path(root)/'controls'/f'{cohort}-{label}-r{meta["rep"]}.monitor'
    if trace.exists():
        states=json.loads(trace.read_text())
        return 'compiler-observed' if any(s['compilers'] for s in states) else 'monitored-clear'
    duration=meta['blocks']*meta['block']/48000*float(meta['native'].split(',')[7])
    marker=Path(root)/'baseline-until.txt'
    cutoff=float(marker.read_text()) if marker.exists() else CUTOFF
    if meta['start_unix']+duration<=cutoff:return 'initial-baseline'
    if cohort=='confirm256' and label=='9808' and meta['rep']==2 and abs(meta['start_unix']-CUTOFF)<1:return 'build-load-step'
    return 'unmonitored-after-build'
ELIGIBLE=('initial-baseline','monitored-clear')
