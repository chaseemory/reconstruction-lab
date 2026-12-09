"""Run the original native worker with Linux counters and archive each release/finish trace."""
from pathlib import Path
import csv,gzip,json,math,os,platform,subprocess,sys,time
P=Path.cwd()
R=P/'results';R.mkdir(exist_ok=True)
def textpath(path):
    p=Path(path);return p.read_text().strip() if p.is_file() else ''
def write(name,rows):
    with (R/name).open('w') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def pct(a,p):
    z=sorted(a);k=(len(z)-1)*p;i=int(k)
    return z[i]+(z[min(i+1,len(z)-1)]-z[i])*(k-i)
def temp():return int(textpath('/sys/class/thermal/thermal_zone0/temp'))/1000
def freq(core=3):return textpath(f'/sys/devices/system/cpu/cpu{core}/cpufreq/scaling_cur_freq')
def main():
    rows=[];plans=[]
    for fs in [352800,384000,705600,768000]:
        for b in [24,32]:
            for mode in [0,2,4]:
                plans.append((fs,b,mode,2048,1200,False))
            if fs>=705600:
                plans.append((fs,b,4,512,5000,True))
    for fs in [705600,768000]:
        for b in [24,32]:
            plans.append((fs,b,4,2048,math.ceil(60*fs/2048),True))
    for i,(fs,b,mode,block,reps,paced) in enumerate(plans):
        name=f'worker-{i:02}';t0=temp();f0=freq()
        raw=subprocess.check_output(['./bench',str(fs),str(b),str(mode),str(block),str(reps),str(int(paced)),f'{fs}-{b}.txt','times.csv'],env={**os.environ,'IX_PIN':'3'},text=True)
        cpu,elapsed,cyc,ins,check=raw.strip().split(',')
        data=Path('times.csv').read_bytes()
        (R/(name+'.csv.gz')).write_bytes(gzip.compress(data,mtime=0))
        times=[tuple(map(float,l.split(b','))) for l in data.splitlines()]
        work,finish=map(list,zip(*times));budget=block*1e6/fs;frames=block*reps
        rows.append(dict(trial=name,fs=fs,bits=b,mode=mode,block=block,reps=reps,paced=int(paced),seconds=frames/fs,cpu_pct=100*float(cpu)*fs/frames,
            cycles_frame=int(cyc)/frames,instructions_frame=int(ins)/frames,work_mean_us=sum(work)/reps,finish_p99_us=pct(finish,.99),finish_p999_us=pct(finish,.999),
            finish_max_us=max(finish),deadline_us=budget,late=sum(x>budget for x in finish),late_4block=sum(x>4*budget for x in finish),
            temp_start=t0,temp_end=temp(),khz_start=f0,khz_end=freq(),checksum=check))
        write('worker.csv',rows)
if __name__=='__main__':main()
