"""Low-interference five-minute controls following a failed scheduler-tail trial."""
import csv,gzip,json,os,subprocess,time,sys
from pathlib import Path
from matrix import mpd_idle,observe,header
def main():
    name=sys.argv[1] if len(sys.argv)>1 else 'recovery'
    runs = {'recovery': [('single',8193), ('time',16385)],
            'same-length': [('single',16385)],
            'aggressive': [('time',32769)]}[name]
    with open(name+'.csv','w',buffering=1)as f,open(name+'-environment.jsonl','w',buffering=1)as envlog:
        w=csv.writer(f);w.writerow(header+['period_frames','late_at_2period','late_at_20ms','min_2period_slack_us','max_required_queue_us'])
        for mode,n in runs:
            if not mpd_idle():raise SystemExit('MPD playback started')
            env=os.environ.copy();trace=f'{name}-{mode}-trace.csv'
            env.update(CONTOUR_LAB_TRACE=trace,CONTOUR_LAB_ABSOLUTE='1')
            cmd=['./interp-lab',f'research/01-from-pre-echo-to-a-pi-filter/filter-design/coefficients/L4-N{n}-B35.f64','4','48000','32','s4',mode,'450000','128','gestures']
            p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env)
            while True:
                try:out,err=p.communicate(timeout=2);break
                except subprocess.TimeoutExpired:
                    threads={}
                    for t in Path(f'/proc/{p.pid}/task').glob('*'):
                        try:threads[t.name]=(t/'schedstat').read_text().strip()
                        except FileNotFoundError:pass
                    envlog.write(json.dumps([mode,*observe(),threads])+'\n')
                    if not mpd_idle():p.terminate();p.wait();raise SystemExit('MPD playback started')
            if p.returncode:raise ValueError(err)
            w.writerow(out.strip().split(',')+err.strip().split(',')[1:])
            with open(trace,'rb') as src,gzip.open(trace+'.gz','wb',compresslevel=2)as dst:dst.writelines(src)
if __name__=='__main__':main()
