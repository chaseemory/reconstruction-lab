"""Physical USB playback with provenance, periodic telemetry and native block-time distributions."""
from worker import *
import io,hashlib
def usb_status():
    return textpath('/proc/asound/AUDIO/stream0').split('  Interface 1\n',1)[0].strip()
def main():
    rows=[];telemetry=[];profiles=[]
    plans=[(705600,32,128,16,40),(705600,24,128,16,40),(768000,24,128,16,40),(768000,32,128,16,40),
           (768000,32,128,32,240),(768000,24,128,32,180),(705600,32,128,32,100),(705600,24,128,32,100)]
    for i,(fs,b,src,depth,sec) in enumerate(plans):
        if '[playing]' in subprocess.check_output(['mpc','status'],text=True):
            raise RuntimeError('music playback started before trial')
        if textpath('/proc/asound/AUDIO/pcm0p/sub0/hw_params')!='closed':raise RuntimeError('USB DAC occupied')
        name=f'usb-{i:02}';block=16*src;n=math.ceil(sec*fs/block)
        proc=subprocess.Popen(['./pipeline',str(fs),str(b),str(n),str(depth),str(src),'hw:CARD=AUDIO,DEV=0','usb-times.csv'],stdout=subprocess.PIPE,text=True)
        first='';start=time.monotonic();ts=[]
        while proc.poll() is None:
            t=temp();ts.append(t);hw=textpath('/proc/asound/AUDIO/pcm0p/sub0/hw_params')
            status=textpath('/proc/asound/AUDIO/pcm0p/sub0/status');usb=usb_status()
            if hw!='closed' and 'Status: Running' in usb and not first:
                first=hw+'\n'+usb
            status_map=dict(line.split(':',1) for line in status.splitlines() if ':' in line)
            telemetry.append(dict(trial=name,seconds=round(time.monotonic()-start,3),temp_c=t,core3_khz=freq(),pcm_status=status_map.get('state','').strip(),device_delay=status_map.get('delay','').strip()))
            time.sleep(1)
        output=proc.stdout.read().strip()
        if proc.returncode:raise RuntimeError((name,proc.returncode,output))
        if not first or f'rate: {fs} (' not in first:raise RuntimeError((name,'missing negotiated rate'))
        profiles.append(dict(trial=name,fs=fs,bits=b,params=first))
        (R/'usb-negotiated.json').write_text(json.dumps(profiles,indent=2)+'\n')
        vals=output.split(',');keys='frames drain_seconds xruns recoveries partial_writes empty_sw_on_arrival hw_sbits period buffer peak_fs word_or clips faults fir_cpu_s peq_cpu_s quant_cpu_s writer_cpu_s'.split()
        v=dict(zip(keys,vals,strict=True))
        assert int(v['frames'])==block*n and (b!=24 or int(v['word_or'])%256==0)
        raw=Path('usb-times.csv').read_bytes();(R/(name+'.csv.gz')).write_bytes(gzip.compress(raw,mtime=0))
        times=list(csv.DictReader(io.StringIO(raw.decode())));budget=block*1e6/fs
        row=dict(trial=name,rate=fs,bits=b,blocks=n,source_frames=src,queue_blocks=depth,audio_seconds=block*n/fs,block_us=budget,temp_min=min(ts),temp_max=max(ts),**v)
        for stage in ('fir','peq','quant'):
            s=[float(r[stage+'_us']) for r in times]
            row.update({stage+'_'+k:value for k,value in dict(cpu_pct=100*float(v[stage+'_cpu_s'])/(block*n/fs),mean_us=sum(s)/n,p99_us=pct(s,.99),p999_us=pct(s,.999),max_us=max(s),over_period=sum(t>budget for t in s)).items()})
        row['writer_cpu_pct']=100*float(v['writer_cpu_s'])/(block*n/fs)
        row['min_ready_after_wait']=min(int(r['ready_blocks']) for r in times)
        rows.append(row);write('usb-playback.csv',rows);write('usb-telemetry.csv',telemetry)
if __name__=='__main__':main()
