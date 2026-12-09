"""Stage source, published coefficients and private scratch fixtures for the native host."""
from pathlib import Path
import argparse,hashlib,io,json,os,shutil,subprocess,tarfile
root=Path(__file__).resolve().parent;lab=root.parent
def prepare(out):
    out.mkdir(parents=True,exist_ok=True)
    for p in root.iterdir():
        if p.suffix in ('.hpp','.cpp','.py'):shutil.copy(p,out/p.name)
    shutil.copy(lab/'kernel.cpp',out/'kernel.cpp')
    src=(lab/'bench.cpp').read_text().replace('#include <sched.h>','#include <sched.h>\n#include "counters.hpp"')
    src=src.replace('#endif\n    return {};','#else\n    static int c=event_fd(PERF_COUNT_HW_CPU_CYCLES), i=event_fd(PERF_COUNT_HW_INSTRUCTIONS);\n    return {count(c),count(i)};\n#endif\n    return {};')
    assert 'return {count(c),count(i)};' in src;(out/'bench.cpp').write_text(src)
    for p in json.loads((lab/'selected.json').read_text()):
        (out/f"{p['fs']}-{p['bits']}.txt").write_text(''.join(f'{x:.17g}\n' for r in p['sos'] for x in r))
def pipeline(out,contour_root):
    revision=json.loads((lab/'provenance.json').read_text())['contour_revision']
    raw=subprocess.check_output(['git','-C',str(contour_root),'archive',revision,'crates/contour-dsp'])
    with tarfile.open(fileobj=io.BytesIO(raw)) as archive:archive.extractall(out,filter='data')
    ix=Path(os.environ.get('IX_TMP','/tmp/quantizer-ix'))
    eq=out/'eq';(eq/'src').mkdir(exist_ok=True,parents=True)
    for name in ['src/lib.rs','Cargo.lock']:shutil.copy(ix/'eq'/name,eq/name)
    manifest=(ix/'eq/Cargo.toml').read_text()
    import re
    manifest,changed=re.subn(r'contour-dsp=\{path="[^"]+"\}', 'contour-dsp={path="../crates/contour-dsp"}',manifest)
    assert changed==1
    (eq/'Cargo.toml').write_text(manifest)
    fir=Path(os.environ.get('MINCOST_TMP','/tmp/reconstruction-mincost'))/'kernel.cpp'
    lanes=Path(os.environ.get('VI_TMP','/tmp/reconstruction-vi'))/'standard.lanes'
    for src,dest,expected in [(fir,'interpolate.cpp','f7678171168710bbf1a46c80f15921e82375b74d727c27eb110a60ac9c66a977'),(lanes,'standard.lanes','32dcbaa8d0a1e4adc1ee79ed3cd8a1593412d4ab71d1c493fa411cb5aa15ceb4')]:
        assert hashlib.sha256(src.read_bytes()).hexdigest()==expected,src
        shutil.copy(src,out/dest)
if __name__=='__main__':
    arg=argparse.ArgumentParser();arg.add_argument('out',type=Path);arg.add_argument('--contour',type=Path);args=arg.parse_args()
    prepare(args.out)
    if args.contour:pipeline(args.out,args.contour)
