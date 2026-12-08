from common_vi import *
import subprocess,re
def main():
    rows=[]
    for cpu in ('apple-m1','cortex-a72'):
        for name,body in [('outside','render<16>'),('tail1','tailrender<16,1,false>'),('tail4','tailrender<16,4,false>'),('tail12','tailrender<16,12,false>')]:
            source=(TMP/'variants.cpp').read_text().split('template<int M> struct Dot')[0]
            source+='\nextern "C" void eval(const double*x,const double*c,double*y,int n,int k){'+body+'(x,c,y,n,k);}\n'
            p=TMP/'ins.cpp';p.write_text(source)
            asm=subprocess.check_output(['clang++','-O3','-ffp-contract=off','-std=c++17','-mcpu='+cpu,'-S',p,'-o','-'],text=True)
            section=asm.split('_eval:')[1].split('.cfi_endproc')[0]
            # A wrapper may tail-call an outlined specialization. Include its body in that case.
            if re.search(r'^\s*b\s+__Z',section,re.M):
                target=re.search(r'^\s*b\s+(__Z\S+)',section,re.M)[1];section=asm.split('\n'+target+':',1)[1].split('.cfi_endproc')[0]
            regs=set(re.findall(r'\b[vq](\d+)',section))
            rows.append(dict(cpu_schedule=cpu,method=name,vector_registers=len(regs),static_fmla=len(re.findall(r'^\s*fmla\.',section,re.M)),
                             static_spill_store=sum('Spill' in l and ('str' in l or 'stp' in l) for l in section.splitlines()),
                             static_spill_reload=sum('Reload' in l and ('ldr' in l or 'ldp' in l) for l in section.splitlines())))
            (TMP/f'asm-{cpu}-{name}.s').write_text(section)
    save('assembly.csv',rows)
if __name__=='__main__':main()
