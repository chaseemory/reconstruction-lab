"""Run inside the dedicated research directory, beside fixtures/ and interp-lab."""
import csv,itertools,json,os,random,socket,subprocess,sys,time
from pathlib import Path
header='n,l,rate,block,kernel,split,blocks,bands,paced,budget_us,p50_us,p99_us,p999_us,max_us,response_p999_us,response_max_us,misses,main_core,worker_core_with_warmup,checksum,check_error'.split(',')
def mpd_idle():
    if sys.platform!='linux':return True
    with socket.create_connection(('127.0.0.1',6600),2) as s:
        s.recv(256);s.sendall(b'status\nclose\n')
        return b'state: play\n' not in s.makefile('rb').read()
def observe():
    def read(p):
        try:return Path(p).read_text().strip()
        except OSError:return None
    return [time.time(),read('/sys/class/thermal/thermal_zone0/temp'),read('/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq'),read('/proc/loadavg')]
def main():
    series=sys.argv[1]
    cases=[]
    def add(n,l,rate,b,kind,split,blocks,bands=0,pace=0): cases.append((n,l,rate,b,kind,split,blocks,bands,pace))
    if series=='screen':
        for n in (2049,8193,32769):
            for kind in ('scalar','fma','tap','wide','fold','t1','t2','t4','t8','kahan'):
                add(n,4,48000,32,kind,'single',200)
            for mode,kind in [('time','t4'),('phase','fold'),('channel','tap')]:
                add(n,4,48000,32,kind,mode,200)
        for k in ('t1','t2','t4','t8','tap','fold'):
            add('strict',4,48000,32,k,'single',200)
        for n in (9,513,1025,4097,12289,16385,24577,49153,65537):
            for mode in ('single','time'):add(n,4,48000,32,'t4',mode,200)
        for b in (8,16,64,128):add(8193,4,48000,b,'t4','time',200)
    elif series=='secondary':
        for rate,l in ((44100,2),(44100,4),(48000,2),(88200,2),(96000,2),(48000,4)):
            for n in (4097,8193,12289,16385):
                for mode in ('single','time'):add(n,l,rate,128//l,'t4',mode,600,30)
    else:
        raise ValueError(series)
    cases=cases*3
    random.Random(731).shuffle(cases)
    with open(series+'.csv','w',buffering=1) as f,open(series+'-environment.jsonl','w',buffering=1) as env:
        w=csv.writer(f);w.writerow(header)
        for n,l,rate,b,kind,split,blocks,bands,pace in cases:
            if not mpd_idle():raise SystemExit('Playback started; stopping between trials')
            file=f'fixtures/{l}-{n}.bin' if n!='strict' else 'fixtures/strict.bin'
            cmd=['./interp-lab',file,*map(str,(l,rate,b,kind,split,blocks,bands,pace))]
            res=subprocess.run(cmd,check=True,capture_output=True,text=True)
            row=res.stdout.strip().split(','); assert len(row)==len(header)
            w.writerow(row);env.write(json.dumps([file,*observe()])+'\n')
if __name__=='__main__':main()
