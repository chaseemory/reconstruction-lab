"""Recreate banks with a second FP64 limb for the 224-bit mathematical prototype."""
from pathlib import Path
import subprocess, sys, hashlib
D=Path(__file__).resolve().parent
CACHE=Path('/tmp/contour-transient')
KS=[32,256,1024,2048,4096,16384,65536,98304]
def build():
    CACHE.mkdir(exist_ok=True)
    src=(D.parent/'01-from-pre-echo-to-a-pi-filter/apple-silicon/precise.c').read_text()
    src=src.replace('if (argc != 4)', 'if (argc != 5)').replace('if (!raw || !packed || !h)', 'double *tail=calloc(length,sizeof(double)); FILE *tf=fopen(argv[4],"wb");\n  if (!raw || !packed || !h || !tail || !tf)')
    marker='h[index] = h[length - 1 - index] = mpfr_get_d(phase[p], R);'
    assert marker in src
    src=src.replace(marker,marker+'\n      mpfr_sub_d(value,phase[p],h[index],R); tail[index]=tail[length-1-index]=mpfr_get_d(value,R);')
    src=src.replace('return fclose(raw) || fclose(packed);','if(fwrite(tail,sizeof(double),length,tf)!=length)return 1; return fclose(tf)||fclose(raw)||fclose(packed);')
    (CACHE/'coeff.c').write_text(src)
    cc=['-O3','-I/opt/homebrew/include','-L/opt/homebrew/lib','-lmpfr']
    subprocess.run(['cc',CACHE/'coeff.c',*cc,'-o',CACHE/'coeff'],check=True)
    hashes={}
    for k in KS:
        files=[CACHE/f'k{k}.{ext}' for ext in ['f64','bank','tail']]
        if not all(p.exists() for p in files):subprocess.run([CACHE/'coeff',str(k),*files],check=True)
        hashes.update({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
    old=(D.parent/'01-from-pre-echo-to-a-pi-filter/apple-silicon/qualified-sha256.txt').read_text().splitlines()
    for line in old:
        digest,name=line.split()
        if name in hashes:assert hashes[name]==digest
    (D/'bank-sha256.txt').write_text(''.join(f'{v}  {n}\n' for n,v in hashes.items()))
if __name__=='__main__':build()
