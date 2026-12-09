"""Positive XRUN control and matched buffering trials on the scratch pipeline only."""
from worker import *
def main():
    rows=[];fs=768000;b=32;n=4500
    for depth,stall in [(4,0),(4,60),(32,60)]:
        if '[playing]' in subprocess.check_output(['mpc','status'],text=True) or textpath('/proc/asound/AUDIO/pcm0p/sub0/hw_params')!='closed':
            raise RuntimeError('playback active')
        out=subprocess.check_output(['./reservoir-pipeline',str(fs),str(b),str(n),str(depth),'128','hw:CARD=AUDIO,DEV=0','reservoir-times.csv'],
            env={**os.environ,'IX_STALL_MS':str(stall)},text=True)
        keys='frames drain_seconds xruns recoveries partial_writes empty_sw_on_arrival hw_sbits period buffer peak_fs word_or clips faults fir_cpu_s peq_cpu_s quant_cpu_s writer_cpu_s'.split()
        with Path('reservoir-times.csv').open() as f:t=list(csv.DictReader(f))
        rows.append(dict(depth=depth,requested_pause_ms=stall,block1500_quant_ms=float(t[1500]['quant_us'])/1000,**dict(zip(keys,out.strip().split(','),strict=True))))
        write('reservoir-control.csv',rows)
if __name__=='__main__':main()
