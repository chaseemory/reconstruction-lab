"""Collect completed trials from an existing research host. Network disconnects are retried."""
from pathlib import Path
import json,os,subprocess,sys,time
def main(host,alias,remote,folder):
    local=Path(folder);local.mkdir(parents=True,exist_ok=True)
    opts=['-o','HostKeyAlias='+alias,'-o','StrictHostKeyChecking=yes','-o','BatchMode=yes','-o','ConnectTimeout=6']
    def copy(name):
        path=local/name;path.parent.mkdir(parents=True,exist_ok=True)
        tmp=path.with_suffix(path.suffix+'.partial')
        subprocess.run(['scp','-q',*opts,host+':'+remote+'/'+name,str(tmp)],check=True)
        os.replace(tmp,path)
    def available():
        return set(subprocess.check_output(['ssh',*opts,host,'ls -1 '+remote],text=True).splitlines())
    def snapshot():
        found=available()
        for rate in [705600,768000]:
            for bits in [24,32]:
                name=f'deep-{rate}-{bits}'
                archive, record = name+'.csv.gz', name+'.json'
                if archive in found and record in found and name+'.csv' not in found:
                    missing = [part for part in (archive, record) if not (local/part).exists()]
                    if missing:
                        for part in missing:
                            copy(part)
                        print('Collected',name,flush=True)
        if 'telemetry.jsonl' in found:
            copy('telemetry.jsonl')
        if 'completed.txt' in found:
            for name in ['identity.csv','dd-identity.json','layouts.csv','worker.csv','physical-captures.csv','wide-perf.csv',
                        'thermal-history.csv','telemetry.jsonl','stream-identity.json','completed.txt']:copy(name)
            for name in found:
                if name.endswith('.txt') and any(name.startswith(p) for p in ['free18','shelf18']):copy(name)
            for policy in ['free18n32','free18n48','shelf18']:
                for rate in [705600,768000]:
                    for bits in [24,32]:
                        for suffix in ['s32','f64']:copy(f'captures/{policy}-{rate}-{bits}.{suffix}')
            return True
        return False
    while True:
        try:
            if snapshot():return
        except subprocess.CalledProcessError as e:print('Read-only transfer will retry',e.returncode,flush=True)
        time.sleep(45)
if __name__=='__main__':main(*sys.argv[1:])
