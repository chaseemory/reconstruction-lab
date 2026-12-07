"""Run inside the generated hardware directory. No DAC or audio service is used."""
import csv,json,random,subprocess,sys,platform,time,os
from pathlib import Path
D=Path(__file__).resolve().parent
def system():
    info=dict(platform=platform.platform(),machine=platform.machine(),python=sys.version)
    if sys.platform.startswith('linux'):
        for dest,path in [('temp','/sys/class/thermal/thermal_zone0/temp'),('clock','/sys/devices/system/cpu/cpu2/cpufreq/scaling_cur_freq'),('model','/proc/device-tree/model')]:
            if Path(path).exists(): info[dest]=Path(path).read_text().strip('\x00\n')
        info['affinity']=sorted(os.sched_getaffinity(0))
    return info
def run():
    profiles=json.loads((D/'profiles.json').read_text()); host=sys.argv[1]
    subset=sys.argv[2] if len(sys.argv)>2 else None
    jobs=[]
    for name,k in profiles.items():
        if (subset and name!=subset) or (not subset and name=='guarded'): continue
        for f in (2,4,8,16):
            for threads in (1,2):
                for rate in (44100,48000):
                    for rep in (1,2,3):
                        block=32 if f<=4 else 128
                        jobs.append((name,k,f,block,threads,rate,96,0,rep))
        if name=='minimum':
            for block in (8,32,256):
                for threads in (1,2):jobs.append((name,k,16,block,threads,48000,256,0,1))
    random.Random(742).shuffle(jobs)
    for threads in (1,2):
        paced_name=subset or 'minimum'
        jobs.append((paced_name,profiles[paced_name],16,128,threads,48000,11250,1,1))
    if subset: host+='-'+subset
    (D/(host+'-start.json')).write_text(json.dumps(system(),indent=2))
    with (D/(host+'.csv')).open('w',buffering=1) as stream:
        stream.write('profile,rep,k,factor,block,workers,rate,blocks,paced,wall_per_audio,cpu_per_audio,p50_us,p99_us,max_us,late,checksum\n')
        for name,k,f,block,threads,rate,count,paced,rep in jobs:
            cmd=[D/'bench',f,k,block,threads,rate,count,paced,D/f'{k}-{f}.lanes']
            line=subprocess.check_output([str(a) for a in cmd],text=True).strip()
            stream.write(f'{name},{rep},{line}\n')
    (D/(host+'-end.json')).write_text(json.dumps(system(),indent=2))
if __name__=='__main__':run()
