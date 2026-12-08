"""Run sequential pinned single-thread trials. Keep all timings until after the block loop."""
import argparse
import gzip
import hashlib
import json
import os
import platform
import random
import subprocess
import time
from pathlib import Path

def context():
    paths={'temperature_mC':'/sys/class/thermal/thermal_zone0/temp',
           'clock_kHz':'/sys/devices/system/cpu/cpu2/cpufreq/scaling_cur_freq',
           'governor':'/sys/devices/system/cpu/cpu2/cpufreq/scaling_governor',
           'load':'/proc/loadavg','model':'/proc/device-tree/model',
           'throttled':'/sys/devices/platform/soc/soc:firmware/get_throttled'}
    return {key:Path(p).read_text().strip('\x00\n') for key,p in paths.items() if Path(p).is_file()}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('cohort');parser.add_argument('seconds',type=int)
    parser.add_argument('repetitions',type=int);parser.add_argument('block',type=int)
    parser.add_argument('profiles',nargs='+')
    args=parser.parse_args()
    configs=json.loads(Path('profiles.json').read_text())
    root=Path('results')/args.cohort;root.mkdir(parents=True,exist_ok=True)
    rng=random.Random(4187)
    for rep in range(1,args.repetitions+1):
        labels=args.profiles.copy();rng.shuffle(labels)
        for label in labels:
            stem=f'{label}-r{rep}';trace=root/(stem+'.bin')
            meta=root/(stem+'.json')
            if meta.exists(): continue
            bank=Path(label+'.lanes');spec=configs[label]
            assert hashlib.sha256(bank.read_bytes()).hexdigest()==spec['sha256']
            reps=round(args.seconds*48000/args.block)
            cmd=['./bench','16',str(spec['k']),str(args.block),'1','48000',str(reps),'1',str(bank)]
            before=context();epoch=time.time()
            row=subprocess.check_output(cmd,env=dict(os.environ,MINCOST_STREAM='1',BLOCK_TRACE=str(trace)),text=True)
            end=context()
            assert trace.stat().st_size==reps*16
            trace.with_suffix('.bin.gz').write_bytes(gzip.compress(trace.read_bytes(),compresslevel=6,mtime=0));trace.unlink()
            entry=dict(profile=label,rep=rep,cohort=args.cohort,block=args.block,k=spec['k'],blocks=reps,
                       start_unix=epoch,start=before,end=end,system=platform.platform(),native=row.strip(),
                       compiler=subprocess.check_output(['g++','--version'],text=True).splitlines()[0],
                       binary_sha256=hashlib.sha256(Path('bench').read_bytes()).hexdigest())
            meta.write_text(json.dumps(entry,indent=2)+'\n')
            print(args.cohort,stem,row.strip(),flush=True)
if __name__=='__main__':main()
