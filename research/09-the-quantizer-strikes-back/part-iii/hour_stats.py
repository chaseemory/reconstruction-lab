"""Run on the Mac against copied hour traces, or on the Pi with Python and NumPy installed."""
from pathlib import Path
import csv,json,re,sys
from study import save
import numpy as np
def main(src):
    totals=[];hist=[];status=[]
    telemetry=[json.loads(z) for z in (src/'telemetry.jsonl').read_text().splitlines()]
    for f in sorted(src.glob('deep-*.json')):
        name=f.stem;r=json.loads(f.read_text());fs=r['rate'];budget=2048e6/fs
        # Retain quantiles and the complete block-count histogram in 10-us bins.
        dat=np.loadtxt(src/(name+'.csv.gz'),delimiter=',',skiprows=1)
        assert len(dat)==r['blocks'] and r['frames']==r['blocks']*2048
        t=[z for z in telemetry if z['name']==name and 'RUNNING' in z['status']]
        assert t and all(f'rate: {fs} (' in z['hw'] for z in t)
        row=dict(**r,audio_seconds=r['frames']/fs,budget_us=budget,telemetry_n=len(t),
            freq_min_khz=min(z['core3_khz'] for z in t),freq_max_khz=max(z['core3_khz'] for z in t),
            temp_min_c=min(z['temp_mC'] for z in t)/1000,temp_max_c=max(z['temp_mC'] for z in t)/1000,
            min_prepared=int(min(dat[:,5])),max_submitted_gap_ms=float(1000*max(np.diff(dat[:,4]))))
        for j,k in enumerate(('fir','peq','quant')):
            z=dat[:,j];row.update({k+'_mean':z.mean(),k+'_p99':np.quantile(z,.99),k+'_p999':np.quantile(z,.999),
                k+'_max':z.max(),k+'_work_over':int(sum(z>budget)),k+'_cpu_pct':100*r[k+'_cpu']*fs/r['frames']})
            bins,counts=np.unique(np.floor(z/10).astype(int),return_counts=True)
            hist.extend(dict(trial=name,stage=k,lower_us=10*i,count=c) for i,c in zip(bins,counts))
        totals.append(row)
        status.extend(dict(trial=name,elapsed=z['seconds'],temp_mC=z['temp_mC'],core3_khz=z['core3_khz'],running='RUNNING' in z['status'])
                      for z in telemetry if z['name']==name)
    assert totals
    save('hours.csv',totals);save('hour-histograms.csv',hist)
    durations = [dict(rate=r['rate'],bits=r['bits'],audio_seconds=r['audio_seconds'],
                  frames=int(r['frames']),duration_source='accepted frames and successful ALSA drain',
                  quant_cpu_pct=r['quant_cpu_pct'],xruns=r['xruns'],work_trace=True) for r in totals]
    for path in sorted(src.glob('shortened-*.json')):
        r=json.loads(path.read_text())
        fields=dict(re.findall(r'^([a-z_]+)\s*:\s*(\d+)\s*$',r['status'],re.M))
        frames=int(fields['hw_ptr'])
        assert 'state: RUNNING' in r['status'] and f"rate: {r['rate']} (" in r['hw']
        duration=frames/r['rate']
        tasks=[line.split(') ',1)[1].split() for line in r['threads'].values()]
        # proc_pid_stat numbers fields starting at 1; this array begins at field 3.
        quant=[task for task in tasks if int(task[39-3])==3]
        assert len(quant)==1
        ticks=int(quant[0][14-3])+int(quant[0][15-3])
        name=f"deep-{r['rate']}-{r['bits']}"
        observed=[t for t in telemetry if t['name']==name]
        durations.append(dict(rate=r['rate'],bits=r['bits'],audio_seconds=duration,frames=frames,
                         duration_source='live ALSA hw_ptr immediately before requested stop',
                         quant_cpu_pct=100*ticks/r['clk_ticks']/duration,xruns='',work_trace=False,
                         submitted_hw_pointer=int(fields['appl_ptr']),sampled_running=sum('RUNNING' in t['status'] for t in observed),
                         sampled_nonrunning=sum('RUNNING' not in t['status'] for t in observed)))
        status.extend(dict(trial=name,elapsed=z['seconds'],temp_mC=z['temp_mC'],core3_khz=z['core3_khz'],
                           running='RUNNING' in z['status']) for z in observed)
    save('hour-telemetry.csv',status)
    save('playback-durations.csv',durations)
if __name__=='__main__':main(Path(sys.argv[1]))
