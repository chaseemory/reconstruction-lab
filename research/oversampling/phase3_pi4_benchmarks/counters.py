"""Native instruction timing, cache counters and isolated stereo block measurements."""
import csv,pathlib,subprocess,sys
from matrix import mpd_idle
def call(cmd):
    if not mpd_idle():raise SystemExit("MPD playback started")
    return subprocess.run(cmd,text=True,capture_output=True,check=True)
def main():
    # Use an assembled counted loop. 64 instructions per iteration amortize the branch.
    s=['.text']
    cases=[]
    for reg in ('lane','vector','multiplicand'):
        for banks in (1,2,3,4,8,16):
            label=f'{reg}{banks}';cases.append(label)
            s+=['.global '+label,label+':','stp d8,d9,[sp,#-64]!','stp d10,d11,[sp,#16]','stp d12,d13,[sp,#32]','stp d14,d15,[sp,#48]']
            for i in range(16):s.append(f'fmov v{i}.2d,#1.0')
            s+=['fmov v16.2d,#0.5','fmov v17.2d,#0.5','fmov v18.2d,#1.0','1:']
            for j in range(64):
                i=j%banks
                s.append(f'fmla v{i}.2d, v16.2d, v17.d[0]' if reg=='lane' else
                         f'fmla v{i}.2d, v16.2d, v17.2d' if reg=='vector' else
                         f'fmul v{i}.2d, v{i}.2d, v18.2d')
            s+=['subs x0,x0,#1','b.ne 1b','ldp d14,d15,[sp,#48]','ldp d12,d13,[sp,#32]','ldp d10,d11,[sp,#16]','ldp d8,d9,[sp],#64','ret']
    # True FMLA result to multiplicand latency. Rotate two registers to keep one
    # chain, using alternating add/subtract; the two-state recurrence cycles through small integers.
    s+=['.global full_latency','full_latency:','fmov v0.2d,#1.0','fmov v1.2d,#1.0','fmov v16.2d,#1.0','fmov v17.2d,#-1.0','1:']
    for j in range(64):
        # Use two alternating destinations; original dependent accumulators would grow.
        s.append(f'fmla v{j%2}.2d,v{1-j%2}.2d,v{16+j%2}.d[0]')
    s+=['subs x0,x0,#1','b.ne 1b','ret'];cases.append('full_latency')
    pathlib.Path('chain.S').write_text('\n'.join(s)+'\n')
    c='#include <string.h>\n'+''.join(f'extern void {k}(unsigned long);\n' for k in cases)+'int main(int argc,char **v){if(argc!=2)return 1;'+''.join(f'if(!strcmp(v[1],"{k}")){{{k}(500000);return 0;}}' for k in cases)+'return 2;}\n'
    pathlib.Path('chain.c').write_text(c)
    call(['cc','-O2','-mcpu=cortex-a72','chain.c','chain.S','-o','chain'])
    with open('instructions.csv','w') as file:
        wr=csv.writer(file);wr.writerow(['operation','repeat','cycles','instructions','cycles_per_test_instruction'])
        for k in cases:
            for rep in range(3):
                a=call(['taskset','-c','2','perf','stat','-x,','-e','cycles:u,instructions:u','./chain',k])
                val=[int(l.split(',')[0]) for l in a.stderr.splitlines() if ',cycles' in l or ',instructions' in l]
                wr.writerow([k,rep,*val,val[0]/32000000])
    with open('pmu.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['n','kernel','repeat','event','count','unit','active_pct'])
        for n in (513,2049,8193,32769,65537):
            for k in ('t4','t8','w4'):
                for rep in range(3):
                    cmd=['./isolated',f'fixtures/4-{n}.bin','4','32',k,'2000']
                    a=call(['taskset','-c','2','perf','stat','-x,','-e','cycles:u,instructions:u,l1d_cache_refill:u,l2d_cache_refill:u,branch-misses:u',*cmd])
                    for line in a.stderr.splitlines():
                        parts=line.split(',')
                        if len(parts)>4:wr.writerow([n,k,rep,parts[2],parts[0],parts[1],parts[4]])
if __name__=='__main__':main()
