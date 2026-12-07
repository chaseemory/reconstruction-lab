"""Recompute block statistics from little-endian (wake, finish) nanoseconds after nominal release."""
from shared import *
from conditions import condition
import gzip,json,math
import numpy as np

def summary(meta,trace):
    record=np.frombuffer(gzip.decompress(trace.read_bytes()),'<i8').reshape(-1,2)
    assert len(record)==meta['blocks']
    wake,finish=record.T
    work=finish-wake
    assert (work>0).all() and (wake>=0).all()
    raw=meta['native'].split(',')
    period=meta['block']*1e6/48000
    misses=int(np.sum(finish*48000>meta['block']*1000000000))
    # Nominal releases were truncated to the nearest lower clock tick. At most
    # one nanosecond differs from the harness's floating-point deadline check.
    assert misses==int(raw[12]),(misses,raw)
    result=dict(condition=condition(HERE/'results',meta),cohort=meta['cohort'],label=meta['profile'],rep=meta['rep'],k=meta['k'],block=meta['block'],period_us=period,blocks=len(record),
                cpu=float(raw[8]),misses=misses,start_epoch=meta['start_unix'],
                start_C=int(meta['start']['temperature_mC'])/1000,end_C=int(meta['end']['temperature_mC'])/1000)
    for name,v in [('work',work),('wake',wake),('finish',finish)]:
        for quantile in (50,99,99.9,100):
            result[name+'_'+str(quantile)]=float(np.percentile(v,quantile,method='inverted_cdf'))/1000
    worst=int(np.argmax(finish))
    result.update(worst_block=worst,wake_at_worst_us=wake[worst]/1000,work_at_worst_us=work[worst]/1000,slack_p999=1-result['finish_99.9']/period)
    return result

def collect():
    rows=[]
    for path in sorted((HERE/'results').glob('*/*.json')):
        rows.append(summary(json.loads(path.read_text()),path.with_suffix('.bin.gz')))
    write('trials.csv',rows)
    return rows
if __name__=='__main__':collect()
