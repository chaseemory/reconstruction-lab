"""Compile instruction probes locally; retain target CPU and disassembly."""
from common7 import *
import subprocess,re
def main():
    cpp=D/'native.cpp'
    target=(cpp.read_text().split('#include <libproc.h>')[0])
    # Isolate exactly the portable NEON, scalar and DD bodies from the Darwin BLAS entry point.
    target=target.replace('#include <Accelerate/Accelerate.h>','').replace('#include <mpfr.h>','')
    i=target.index('struct Workspace');j=target.index('// Folded scalar',i);target=target[:i]+target[j:]
    (T/'arch.cpp').write_text(target);out=[]
    for cpu in ('cortex-a72','apple-m1'):
        asm=subprocess.check_output(['clang++','-O3','-ffp-contract=off','-std=c++17','-mcpu='+cpu,'-S',T/'arch.cpp','-o','-'],text=True)
        for mode,needle in [('scalar','_scalar:'),('intphase16','__ZL5intphILi16EE'),('ddv','_ddvector:')]:
            if mode=='intphase16':
                matches=re.findall(r'^(__Z\S*intphILi16E\S*):',asm,re.M)
                needle=matches[0]+':' if matches else '_intphase:'
            body=asm.split('\n'+needle)[1].split('.cfi_endproc')[0]
            out.append(dict(cpu=cpu,mode=mode,register_names=len(set(re.findall(r'\b[vq](\d+)',body))),mulh=len(re.findall(r'^\s*[su]mulh',body,re.M)),smlal=len(re.findall(r'^\s*smlal',body,re.M)),fmla=len(re.findall(r'^\s*fmla',body,re.M)),spills=sum('Spill' in l for l in body.splitlines())))
    save('target-assembly.csv',out)
    cc='/opt/homebrew/opt/llvm/bin/clang'
    flags=[cc,'-target','x86_64-unknown-linux-gnu','-march=znver5','-ffreestanding']
    macros=subprocess.check_output([*flags,'-dM','-E','-x','c','/dev/null'],text=True)
    assert '__AVX512IFMA__' in macros
    source='#include <immintrin.h>\nvoid halves(__m512i a,__m512i b,__m512i *l,__m512i*h){*l=_mm512_madd52lo_epu64(*l,a,b);*h=_mm512_madd52hi_epu64(*h,a,b);}\n'
    asm=subprocess.check_output([*flags,'-O3','-S','-x','c','-','-o','-'],input=source,text=True)
    assert 'vpmadd52huq' in asm and 'vpmadd52luq' in asm
    (D/'zen5-probe.txt').write_text('\n'.join([l for l in macros.splitlines() if '__AVX' in l]+[l for l in asm.splitlines() if 'vpmadd52' in l])+'\n')
if __name__=='__main__':main()
