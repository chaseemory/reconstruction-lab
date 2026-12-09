from native import *
import platform,sys,time

def temp(name):
    p=Path('/sys/class/thermal/thermal_zone0/temp') if name=='temp' else Path(f'/sys/devices/system/cpu/cpu{os.getenv("IX_PIN","0")}/cpufreq/scaling_cur_freq')
    return p.read_text().strip() if p.exists() else ''
def main():
    arch=platform.system();out=W/'bench';tag='m1' if arch=='Darwin' else 'linux-arm64'
    subprocess.run(['c++','-O3','-std=c++17','-ffp-contract=off','-mcpu=native','-pthread',D/'bench.cpp','-o',out],check=True)
    rows=[];traces={};plans=[]
    for p in getchoices():
        if p['fs']<352800:continue
        for m in (0,1,2,4):
            for b in (256,2048):plans.append((p,m,b,600,0))
        if p['fs']>=705600:
            for b in (512,2048):
                plans.append((p,4,b,16000 if b==512 else 4000,1))
    for fs in (705600,768000):
        plans.append(({'fs':fs,'bits':32,'n':0,'sos':[]},0,2048,1200,0))
    for i,(p,mode,b,reps,pace) in enumerate(plans):
        fs=p['fs'];h=W/'bench-taps.txt';np.savetxt(h,np.array(p['sos']).reshape(-1))
        tr=W/'bench-trace.csv';t0=temp('temp');f0=temp('freq')
        cpu,elapsed,cycles,ins,check=map(float,subprocess.check_output([out,str(fs),str(p['bits']),str(mode),str(b),str(reps),str(pace),h,tr],text=True).split(','))
        work,finish=np.loadtxt(tr,delimiter=',').T;deadline=1e6*b/fs
        traces[str(i)]=np.stack([work,finish])
        rows.append(dict(trial=i,fs=fs,bits=p['bits'],order=p['n'],mode=mode,block=b,reps=reps,paced=pace,audio_seconds=b*reps/fs,wall_seconds=elapsed,
            cpu_pct=cpu*100*fs/(b*reps),cycles_frame=cycles/(b*reps) if cycles else '',instructions_frame=ins/(b*reps) if ins else '',
            work_mean_us=work.mean(),work_p99_us=np.percentile(work,99),finish_p99_us=np.percentile(finish,99),finish_p999_us=np.percentile(finish,99.9),finish_max_us=max(finish),
            deadline_us=deadline,late=int(sum(finish>deadline)),late_4block=int(sum(finish>4*deadline)),state_bytes=2128,input_output_bytes_per_frame=24,
            start_temp=t0,end_temp=temp('temp'),start_freq=f0,end_freq=temp('freq'),checksum=int(check)))
        save('bench-'+tag+'.csv',rows)
    np.savez_compressed(D/('traces-'+tag+'.npz'),**traces)
if __name__=='__main__':main()
