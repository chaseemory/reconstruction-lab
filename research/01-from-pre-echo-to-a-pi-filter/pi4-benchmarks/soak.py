"""One uninterrupted 300-second, physical A72, period-paced moving-EQ trial."""
import csv,json,subprocess,sys,time
from matrix import mpd_idle,header,observe
def main():
    if not mpd_idle():raise SystemExit('MPD playback started')
    n=int(sys.argv[1])
    cmd=['./interp-lab',f'research/01-from-pre-echo-to-a-pi-filter/filter-design/coefficients/L4-N{n}-B35.f64','4','48000','32','s4','time','450000','128','gestures']
    with open('soak-environment.jsonl','w',buffering=1)as e:
        p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        while True:
            try:out,err=p.communicate(timeout=2);break
            except subprocess.TimeoutExpired:
                e.write(json.dumps(observe())+'\n')
                if not mpd_idle():p.terminate();p.wait();raise SystemExit('MPD playback started')
        if p.returncode:raise ValueError(err)
    with open('soak.csv','w')as f:
        w=csv.writer(f);w.writerow(header+['period_frames','late_at_2period','late_at_20ms','min_2period_slack_us','max_required_queue_us'])
        w.writerow(out.strip().split(',')+err.strip().split(',')[1:])
if __name__=='__main__':main()
