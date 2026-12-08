"""Independent chains, fixed known instruction counts, userspace A72 PMU."""
import csv, subprocess,tempfile
from pathlib import Path
from pi_run import D,run

def measure():
    with tempfile.TemporaryDirectory() as folder,(D/'pi-issue.csv').open('w') as f:
        work=Path(folder)
        w=csv.writer(f);w.writerow(['mix','repeat','vector_ops','cycles','retired','cycles_per_vector_op'])
        for mix in ('M','A','MA','MMMMMA','MMMAB'):
            lines=['.text','.global bench','bench:','movi v28.2d,#0','movi v29.2d,#0']
            regs=[*range(8),*range(16,24)]
            for reg in regs:lines.append(f'movi v{reg}.2d,#0')
            lines.append('1:')
            for i in range(96):
                reg=regs[i%len(regs)]
                op={'M':f'fmla v{reg}.2d,v28.2d,v29.d[0]',
                    'A':f'fadd v{reg}.2d,v{reg}.2d,v28.2d',
                    'B':f'fsub v{reg}.2d,v{reg}.2d,v28.2d'}[mix[i%len(mix)]]
                lines.append(op)
            lines+=['subs x0,x0,#1','b.ne 1b','ret']
            (work/'ops.S').write_text('\n'.join(lines)+'\n')
            (work/'run.c').write_text('extern void bench(unsigned long); int main(void){bench(500000);return 0;}')
            subprocess.run(['cc','-O2',work/'ops.S',work/'run.c','-o',work/'test'],check=True)
            for rep in range(3):
                _,err,_=run(['taskset','-c','2','perf','stat','-x,','-e','cycles:u,instructions:u',work/'test'])
                count=[int(line.split(',')[0]) for line in err.splitlines() if ',cycles:' in line or ',instructions:' in line]
                w.writerow([mix,rep,48000000,*count,count[0]/48000000])
if __name__=='__main__':measure()
