"""RAM capture of the first post-PEQ samples and corresponding words accepted by the real ALSA device."""
from worker import *
from playback import usb_status
def main():
    rows=[];private=P/'capture';private.mkdir(exist_ok=True)
    for fs in (705600,768000):
        for b in (24,32):
            for bank in ('compact','lowgain','deep'):
                if '[playing]' in subprocess.check_output(['mpc','status'],text=True) or textpath('/proc/asound/AUDIO/pcm0p/sub0/hw_params')!='closed':
                    raise RuntimeError('playback active')
                name=f'{bank}-{fs}-{b}';n=math.ceil(12*fs/2048);env={**os.environ,'IX_CAPTURE':str(private/name),'IX_TAPS':f'banks/{name}.txt'}
                proc=subprocess.Popen(['./capture-pipeline',str(fs),str(b),str(n),'32','128','hw:CARD=AUDIO,DEV=0','capture-times.csv'],env=env,stdout=subprocess.PIPE,text=True)
                time.sleep(2);hw=textpath('/proc/asound/AUDIO/pcm0p/sub0/hw_params');usb=usb_status();out=proc.communicate()[0].strip()
                assert proc.returncode==0 and f'rate: {fs} (' in hw and 'Status: Running' in usb
                keys='frames drain_seconds xruns recoveries partial_writes empty_sw_on_arrival hw_sbits period buffer peak_fs word_or clips faults fir_cpu_s peq_cpu_s quant_cpu_s writer_cpu_s'.split()
                row=dict(bank=bank,fs=fs,bits=b,blocks=n,**dict(zip(keys,out.split(','),strict=True)))
                row['quant_cpu_pct']=float(row['quant_cpu_s'])*fs*100/int(row['frames'])
                row['usb_altset']=next(line.split('=')[1].strip() for line in usb.splitlines() if 'Altset =' in line)
                rows.append(row);write('capture-runs.csv',rows)
if __name__=='__main__':main()
