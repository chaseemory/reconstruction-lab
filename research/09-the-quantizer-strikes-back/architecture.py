"""Compile target-tuned ARM assembly; count instructions in the matching stereo state-update loop."""
from native import *
import re
def main():
    asm=W/'cortex-a72.s'
    subprocess.run(['clang++','-O3','-std=c++17','-mcpu=cortex-a72','-ffp-contract=off','-S',D/'kernel.cpp','-o',asm],check=True)
    lines=asm.read_text().splitlines();rows=[]
    for i,line in enumerate(lines):
        if 'Inner Loop Header' not in line and 'Parent Loop' not in line:continue
        label=line.split(':')[0];loop=[]
        for instr in lines[i+1:i+70]:
            if re.match(r'^\w+:',instr):break
            if not instr.startswith('\t'):continue
            mnemonic=instr.strip().split()[0]
            if mnemonic.startswith(('.', ';')):continue
            loop.append(mnemonic)
            if re.search(r'\bb\.ne\s+'+re.escape(label)+r'\b',instr):break
        if any(x.startswith('fmla.2d') for x in loop) and any(x.startswith('fmls.2d') for x in loop):
            rows=[dict(cpu='cortex-a72',abi='Darwin arm64',region='stereo section update',instruction_count=len(loop),mnemonics=' '.join(loop))];break
    assert rows
    save('cortex-a72-static.csv',rows)
if __name__=='__main__':main()
