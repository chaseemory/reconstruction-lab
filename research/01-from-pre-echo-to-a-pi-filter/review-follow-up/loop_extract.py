"""Extract the two steady inner loops from the exact archived-identity Pi review binary."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys
D=Path(__file__).resolve().parent
binary=Path(sys.argv[1])
assert hashlib.sha256(binary.read_bytes()).hexdigest()=='e3f5311c57722a412e32c6fa89bd5f56360a67d23fbaad07c9ee078a37659b23'
asm=subprocess.check_output(['objdump','-d','--demangle',binary],text=True)
with (D/'pi-review-inner-loops.asm').open('w') as f:
    for title,start,end in [('s4, slide::<4,true>',0x29d80,0x29f68),('sd4, inlined in K::run',0x35730,0x35950)]:
        print('//',title,file=f)
        for line in asm.splitlines():
            addr=re.match(r'\s*([a-f0-9]+):',line)
            if addr and start<=int(addr[1],16)<=end:print(line,file=f)
