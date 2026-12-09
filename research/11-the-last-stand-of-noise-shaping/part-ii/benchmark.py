"""Same-cohort warmed, shuffled scalar/SIMD comparison on the local native machine."""
from four import *
from paths import IX
import subprocess,tempfile,platform
def main():
    rows=[];rng=np.random.default_rng(713);reps=512;block=2048
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp);exe=root/'bench'
        subprocess.run(['c++','-O3','-std=c++17','-mcpu=native','-ffp-contract=off','-pthread',str(IX/'bench.cpp'),'-o',str(exe)],check=True)
        tasks=[]
        for r in banks():
            fs,b,name=r['output_hz'],r['bits'],r['profile'];p=root/f'{fs}-{b}-{name}.txt'
            np.savetxt(p,bank(name,fs,b).reshape(-1),fmt='%.17g')
            for mode in (0,4):tasks.append((fs,b,name,p,mode))
        for rep in range(5):
            for ix in rng.permutation(len(tasks)):
                fs,b,name,p,mode=tasks[ix];trace=root/'trace.csv'
                text=subprocess.check_output([str(exe),str(fs),str(b),str(mode),str(block),str(reps),'0',str(p),str(trace)],text=True)
                cpu,wall,cyc,ins,check=text.strip().split(',');elapsed=np.loadtxt(trace,delimiter=',')[:,0]
                n=reps*block
                rows.append(dict(fs=fs,bits=b,profile=name,sections=len(bank(name,fs,b)),mode=mode,repeat=rep,frames=n,block=block,cpu_pct=100*float(cpu)*fs/n,wall_ns_per_stereo_frame=float(wall)*1e9/n,mean_block_us=elapsed.mean(),p99_block_us=np.quantile(elapsed,.99),worst_block_us=max(elapsed),cycles_frame=float(cyc)/n,instructions_frame=float(ins)/n,checksum=check))
    for r in rows:
        match=[a for a in rows if (a['fs'],a['bits'],a['profile'],a['repeat'])==(r['fs'],r['bits'],r['profile'],r['repeat'])]
        assert len({a['checksum'] for a in match})==1
        flat=next(a for a in rows if (a['fs'],a['bits'],a['profile'],a['repeat'],a['mode'])==(r['fs'],r['bits'],'TPDF',r['repeat'],r['mode']))
        r['cost_over_flat']=r['cpu_pct']/flat['cpu_pct']
    save('native-cost.csv',rows)
if __name__=='__main__':main()
