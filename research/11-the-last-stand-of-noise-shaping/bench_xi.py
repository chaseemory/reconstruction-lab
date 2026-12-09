"""Warm unpaced M1 cost with identical stereo input, random bank order and no I/O."""
from base import *
from paths import IX
import tempfile,subprocess,platform
def main():
    out=[];rng=np.random.default_rng(113)
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp);exe=root/'bench'
        subprocess.run(['c++','-O3','-std=c++17','-mcpu=native','-ffp-contract=off','-pthread',str(IX/'bench.cpp'),'-o',str(exe)],check=True)
        tasks=[]
        for fs in RATES:
            for bits in (24,32):
                h=[(n,s) for n,s,*_ in archived(fs,bits) if n in ('flat','retune360','lowgain','deep','compact','reach400R')]
                h += [(r['name'],np.array(r['sos'])) for r in all_banks() if r['fs']==fs]
                for name,s in h:
                    path=root/f'{fs}-{bits}-{name}.txt';np.savetxt(path,s.reshape(-1),fmt='%.17g');tasks.append((fs,bits,name,path))
        for it in range(5):
            for index in rng.permutation(len(tasks)):
                fs,bits,name,path=tasks[index];rep=320;block=2048;trace=root/'work.csv'
                res=subprocess.check_output([str(exe),str(fs),str(bits),'4',str(block),str(rep),'0',str(path),str(trace)],text=True)
                cpu,elapsed,cycles,instr,check=res.strip().split(',');t=np.loadtxt(trace,delimiter=',')[:,0];n=rep*block
                out.append(dict(fs=fs,bits=bits,name=name,repeat=it,frames=n,block=block,cpu_pct=float(cpu)*100*fs/n,wall_ns_frame=float(elapsed)*1e9/n,
                    cycles_per_frame=float(cycles)/n,instructions_per_frame=float(instr)/n,p99_us=np.quantile(t,.99),max_us=max(t),checksum=check))
            write('m1-cost.csv',out)
if __name__=='__main__':main()
