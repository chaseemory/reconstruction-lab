"""One pinned FIR worker on Pi. Compare alternatives in randomized complete blocks."""
import os,sys,time,json,subprocess,random,math,gzip,struct,hashlib,platform
from pathlib import Path
names='outside reverse stripe2 stripe4 tree block32 kahan neumaier center1 center4 center16 full split4 inner4 tail1 tail4 tail12 tail32 wing1'.split()
host,mode=sys.argv[1:3];methods=sys.argv[3:] or names
out=Path('hardware')/host;out.mkdir(parents=True,exist_ok=True)
def state():
    if host=='m1':return dict(platform=platform.platform())
    root=Path('/sys/devices/system/cpu/cpu2/')
    active=[]
    for p in Path('/proc').glob('[0-9]*/comm'):
        try:
            if p.read_text().strip() in ('cargo','rustc','cc1plus'):active.append(p.read_text().strip())
        except OSError:pass
    return dict(temp=int(Path('/sys/class/thermal/thermal_zone0/temp').read_text())/1000,clock_kHz=(root/'cpufreq/scaling_cur_freq').read_text().strip(),siblings=(root/'topology/thread_siblings_list').read_text().strip(),compiler=active)
rng=random.Random(617)
for rep in range(3 if mode=='screen' else 2):
    order=methods.copy();rng.shuffle(order)
    for name in order:
        key=out/f'{mode}-{name}-{rep}.json'
        if key.exists():continue
        paced=mode=='paced';block=256
        blocks=5625 if paced else (1000 if host=='m1' else 128)
        before=state()
        while before.get('compiler') or before.get('temp',0)>=79:
            time.sleep(4);before=state()
        env=dict(os.environ,VI_METHOD=str(names.index(name)),MINCOST_STREAM='1')
        proc=subprocess.Popen(['./bench','16','1236',str(block),'1','48000',str(blocks),str(int(paced)),'standard.lanes'],env=env,stdout=subprocess.PIPE,text=True)
        seen=[]
        while proc.poll() is None:
            if host=='pi4':seen.extend(state()['compiler'])
            time.sleep(.15 if paced else .05)
        raw=proc.stdout.read().strip().split(',');assert proc.returncode==0
        a=Path('finish.bin').read_bytes();assert len(a)==8*blocks
        vals=sorted(x[0] for x in struct.iter_unpack('<d',a))
        r=dict(host=host,method=name,mode=mode,rep=rep,blocks=blocks,block=block,cpu=float(raw[8]),wall=float(raw[7]),work_p50_us=float(raw[9]),work_p99_us=float(raw[10]),work_max_us=float(raw[11]),misses=int(raw[12]),checksum=raw[13],before=before,after=state(),compiler_seen=seen,binary=hashlib.sha256(Path('bench').read_bytes()).hexdigest())
        if host=='m1' and Path('counters.txt').exists():
            ins,cycles=map(int,Path('counters.txt').read_text().split());r.update(instructions_per_frame=ins/(blocks*block),cycles_per_frame=cycles/(blocks*block))
        if paced:
            r.update(p99_us=vals[math.ceil(.99*blocks)-1],p999_us=vals[math.ceil(.999*blocks)-1],max_us=vals[-1]);key.with_suffix('.bin.gz').write_bytes(gzip.compress(a,mtime=0))
        key.write_text(json.dumps(r)+'\n')
        print(host,mode,name,round(r['cpu'],4),r['misses'],flush=True)
