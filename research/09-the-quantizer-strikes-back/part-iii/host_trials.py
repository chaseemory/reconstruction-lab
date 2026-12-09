"""Run in Part II Pi stage after the hour trials, with group audio. Never interrupts another stream."""
import csv,ctypes as ct,gzip,hashlib,json,math,os,subprocess,time
from pathlib import Path
from statistics import mean
P=Path('part-iii')
def save(name,rows):
    with (P/name).open('w') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def pct(z,p):
    s=sorted(z);k=(len(z)-1)*p;i=int(k);return s[i]+(k-i)*(s[min(i+1,len(s)-1)]-s[i])
def idle():
    if '[playing]' in subprocess.check_output(['mpc','status'],text=True) or Path('/proc/asound/AUDIO/pcm0p/sub0/hw_params').read_text().strip()!='closed':
        raise RuntimeError('Music or device active')
def fingerprint():
    lib=ct.CDLL(str(Path('part-iii/native.so').resolve()));p=ct.c_void_p;I=ct.c_int
    lib.create.argtypes=[p,I,I,I,I,ct.c_uint64,ct.c_double];lib.create.restype=p;lib.run.argtypes=[p,p,p,I,p];lib.destroy.argtypes=[p]
    rows=[]
    for item in json.loads((P/'cases.json').read_text()):
        z=(Path('inputs')/(item['input']+'.f64')).read_bytes()
        if hashlib.sha256(z).hexdigest()!=item['input_sha']:raise ValueError('Input mismatch')
        co=list(map(float,(P/(item['bank']+'.txt')).read_text().split()))
        h=(ct.c_double*len(co))(*co);state=lib.create(h,len(co)//4,item['bits'],4,40,12391,1)
        assert state
        frames=len(z)//16;x=ct.create_string_buffer(z);y=(ct.c_int32*(2*frames))()
        i=0
        while i<frames:
            n=min(1+(i*13+173)%1733,frames-i)
            lib.run(state,ct.byref(x,i*16),ct.byref(y,i*8),n,None);i+=n
        lib.destroy(state);sha=hashlib.sha256(bytes(y)).hexdigest()
        rows.append(dict(**item,frames=frames,pi_sha=sha,match=sha==item['mac_sha']))
    save('identity.csv',rows)
def worker():
    rows=[]
    for r in json.loads((P/'bench-plan.json').read_text()):
        for paced in [0,1]:
            fs,b=r['fs'],r['bits'];n=math.ceil((10 if paced else 4)*fs/2048)
            raw=subprocess.check_output(['./part-iii/bench',str(fs),str(b),'4','2048',str(n),str(paced),str(P/(r['bank']+'.txt')),str(P/'worker-times.tmp')],text=True,env={**os.environ,'IX_PIN':'3'})
            cpu,wall,cycles,ins,check=raw.strip().split(',')
            work,finish=zip(*(list(map(float,z.split(','))) for z in (P/'worker-times.tmp').read_text().splitlines()))
            budget=2048*1e6/fs
            rows.append(dict(**r,paced=paced,reps=n,cpu_pct=100*float(cpu)*fs/(n*2048),cycles_frame=int(cycles)/(n*2048),
                instructions_frame=int(ins)/(n*2048),period_us=budget,work_p99=pct(work,.99),work_p999=pct(work,.999),work_max=max(work),
                finish_p99=pct(finish,.99),finish_p999=pct(finish,.999),finish_max=max(finish),late=sum(x>budget for x in finish)))
            save('worker.csv',rows)
def layout():
    rows=[]
    for fs in [768000,705600]:
        for name in ['deep','bounded18n32','lowgain','free18n32','free18n48']:
            for bands in ([30] if name in ('lowgain','free18n32','free18n48') else [12,30]):
                for together in [0,1]:
                    idle();b=32;blocks=math.ceil(60*fs/2048);bank=f'{name}-{fs}-{b}'
                    if not (P/(bank+'.txt')).exists():continue
                    env={**os.environ,'IX_TAPS':str(P/(bank+'.txt')),'IX_BANDS':str(bands),'IX_CACHE':str(P/'cache-counts.tmp')}
                    if together:env['IX_TOGETHER']='1'
                    trace=P/'layout-times.tmp';cmd=['./part-iii/layout',str(fs),str(b),str(blocks),'32','128','hw:CARD=AUDIO,DEV=0',str(trace)]
                    temp=Path('/sys/class/thermal/thermal_zone0/temp');t0=int(temp.read_text())
                    with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True,env=env) as proc:
                        while proc.poll() is None:
                            if '[playing]' in subprocess.check_output(['mpc','status'],text=True):
                                proc.terminate();raise RuntimeError('User resumed music')
                            time.sleep(2)
                        if proc.returncode:
                            rows.append(dict(fs=fs,bank=name,bands=bands,together=together,exit_code=proc.returncode,
                                             status='incomplete physical trial'))
                            save('layouts.csv',rows)
                            continue
                        vals=proc.stdout.read().strip().split(',')
                    keys='frames drain_s xruns recoveries partial empty sbits period buffer peak_fs word_or clips faults fir_cpu peq_cpu quant_cpu writer_cpu'.split()
                    a=dict(zip(keys,map(float,vals),strict=True));period=2048e6/fs
                    times=list(csv.DictReader(trace.open()))
                    r=dict(fs=fs,bank=name,bands=bands,together=together,exit_code=0,status='completed',temp_start_c=t0/1000,temp_end_c=int(temp.read_text())/1000,**a)
                    for k in ['fir_us','peq_us','quant_us','fir_release_to_ready_us','peq_release_to_ready_us']:
                        v=[float(z[k]) for z in times];r.update({k+'_p99':pct(v,.99),k+'_p999':pct(v,.999),k+'_max':max(v),k+'_over':sum(x>period for x in v)})
                    r.update({k+'_pct':100*a[k]*fs/a['frames'] for k in ['fir_cpu','peq_cpu','quant_cpu','writer_cpu']})
                    counts=list(map(int,(P/'cache-counts.tmp').read_text().split()))
                    for stage,group in enumerate(['fir','peq','quant']):
                        for j,metric in enumerate(['l1d_read','l1d_read_miss','last_level_read','last_level_read_miss']):
                            c=counts[4*stage+j]
                            r[group+'_'+metric+'_count']=c
                            r[group+'_'+metric+'_per_frame']=c/a['frames'] if c>=0 else ''
                    rows.append(r);save('layouts.csv',rows)
def captures():
    rows=[];dest=P/'captures';dest.mkdir(exist_ok=True)
    for fs in [705600,768000]:
        for b in [24,32]:
            for name in ['free18n32','free18n48','shelf18']:
                idle();stem=f'{name}-{fs}-{b}';blocks=math.ceil(12*fs/2048)
                env={**os.environ,'IX_TAPS':str(P/(stem+'.txt')),'IX_BANDS':'12','IX_CAPTURE':str(dest/stem)}
                cmd=['./part-iii/layout',str(fs),str(b),str(blocks),'32','128','hw:CARD=AUDIO,DEV=0',str(P/'capture-times.tmp')]
                with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True,env=env) as proc:
                    seen=False
                    while proc.poll() is None:
                        if '[playing]' in subprocess.check_output(['mpc','status'],text=True):
                            proc.terminate();raise RuntimeError('Music resumed')
                        hw=Path('/proc/asound/AUDIO/pcm0p/sub0/hw_params').read_text()
                        seen |= f'rate: {fs} (' in hw
                        time.sleep(1)
                    if proc.returncode or not seen:raise RuntimeError((stem,proc.returncode,seen))
                    vals=proc.stdout.read().strip().split(',')
                keys='frames elapsed xruns recoveries partial empty sbits period buffer peak word_or clips faults fir_cpu peq_cpu quant_cpu writer_cpu'.split()
                rows.append(dict(policy=name,fs=fs,bits=b,**dict(zip(keys,vals,strict=True))))
                save('physical-captures.csv',rows)
if __name__=='__main__':
    idle();fingerprint()
    from dd_identity import run
    run(P/'extended.so',P,Path('inputs'),P/'dd-identity.json')
    worker();layout();captures()
    subprocess.run(['taskset','-c','3','python3',str(P/'stream_compare.py'),str(P),str(P/'native.so'),str(P/'extended.so'),str(P/'stream-identity.json'),'ragged'],check=True)
    subprocess.run(["taskset","-c","3","python3",str(P/"wide_perf.py"),str(P),str(P/"wide-bench"),str(P/"wide-perf.csv")],check=True)
