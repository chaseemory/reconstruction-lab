"""Illustrative fresh prepare using recorded s4 work and a continuously draining sink."""
import csv
import gzip
import math
from pathlib import Path

D = Path(__file__).resolve().parent
RATE, BLOCK, PERIOD, BUFFER = 192000, 128, 384, 4224
with gzip.open(D/'s4-control-blocks.tmp.gz','rt') as f:
    work=[int(line.split(',')[1])*1e-9 for _,line in zip(range(2000),f)]

def simulate(periods,event,stall_ms):
    now=0.; queued=0.; start=None; reached=None; event_queue=None
    for cost in work:
        if start is not None:
            # Write when a block fits. If it doesn't fit the device wakes us
            # on a period boundary, with the ALSA avail_min of one period.
            if BUFFER-queued < BLOCK-1e-7:
                earliest=now+(PERIOD-(BUFFER-queued))/RATE
                wake=start+math.ceil((earliest-start)/(PERIOD/RATE)-1e-10)*PERIOD/RATE
                queued-=max(0.,wake-now)*RATE
                now=max(wake,now)
            if event_queue is None and (event=='start' or now-start>=1):
                event_queue=queued
                cost+=stall_ms/1000
            if queued+1e-7<cost*RATE:
                return start,reached,event_queue,True
            queued-=cost*RATE
        now+=cost
        queued+=BLOCK
        if start is None and queued>=periods*PERIOD:
            start=now
        if start is not None and reached is None and queued>=0.02*RATE:
            reached=now-start
    return start,reached,event_queue,False

with (D/'startup-model.csv').open('w')as f:
    w=csv.writer(f)
    w.writerow(['threshold_periods','stall_stage','injected_ms','pcm_start_after_prepare_ms','first_20ms_after_start_ms','queue_before_stall_ms','exhausted_queue'])
    for threshold in (2,4,6):
        for stage in ('start','warm'):
            for delay in (0,5,10,25):
                start,reached,q,under=simulate(threshold,stage,delay)
                w.writerow([threshold,stage,delay,round(start*1000,3),'' if reached is None else round(reached*1000,3),round(q*1000/RATE,3),under])
