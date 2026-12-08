"""Validate retained artifacts and write portable provenance for this run."""
from pathlib import Path
import csv, hashlib, json, os, platform, re, subprocess, sys
import mpmath, numpy, scipy, matplotlib
from PIL import Image
from derive import derive, select_packed
D=Path(__file__).resolve().parent
R=D.parent
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def output(*cmd):return subprocess.check_output(cmd,text=True).strip().splitlines()[0]
def run():
    manifest={}
    for line in (D/'sha256.txt').read_text().splitlines():
        expected,name=line.split();assert digest(D/name)==expected,name
        manifest[name]=expected
    assert set(manifest)=={str(p.relative_to(D)) for p in (D/'banks').iterdir() if p.is_file()}
    for p in [D/'README.md',D/'REPRODUCE.md']:
        for path in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' not in path and path!='provenance.json':assert (p.parent/path).exists(),path
    for p in D.glob('*.png'):
        with Image.open(p) as image:image.verify()
    counts={}
    for p in D.glob('*.csv'):
        with p.open() as stream:
            r=csv.DictReader(stream);n=0
            for row in r:
                assert None not in row and None not in row.values(),(p,n)
                n+=1
            assert n>0,p;counts[p.name]=n
    for b in ['36','36.03125','36.125']:
        master=(D/f'banks/L16-B{b}-derived.f64').read_bytes()
        direct=(D/f'banks/L16-B{b}-direct.packed').read_bytes()
        for f in [2,4,8,16]:
            raw,packed=derive(master,f)
            assert raw==(D/f'banks/L{f}-B{b}-bespoke.f64').read_bytes()
            assert packed==(D/f'banks/L{f}-B{b}-rounded.packed').read_bytes()
            assert select_packed(direct,f)==(D/f'banks/L{f}-B{b}-direct.packed').read_bytes()
    sources=[R/'01-from-pre-echo-to-a-pi-filter/filter-design/generate.py',R/'01-from-pre-echo-to-a-pi-filter/filter-design/response.c',R/'01-from-pre-echo-to-a-pi-filter/apple-silicon/precise.c',R/'01-from-pre-echo-to-a-pi-filter/apple-silicon/bench.cpp',R/'01-from-pre-echo-to-a-pi-filter/apple-silicon/amx/probe.cpp',R/'02-what-a-million-taps-bought/ddgrid.cpp',R/'02-what-a-million-taps-bought/lab.py',R/'02-what-a-million-taps-bought/native.cpp',R/'02-what-a-million-taps-bought/tightbands.py',R.parent/'crates/contour-dsp/src/oversampling/neon.rs',R.parent/'crates/contourd/src/quantize.rs']
    doc=dict(platform=platform.platform(),architecture=platform.machine(),processor=os.environ.get('CONTOUR_PROCESSOR') or output('sysctl','-n','machdep.cpu.brand_string'),python=sys.version.split()[0],numpy=numpy.__version__,scipy=scipy.__version__,mpmath=mpmath.__version__,matplotlib=matplotlib.__version__,clang=output('clang++','--version'),rustc=output('rustc','--version'),mpfr=output('pkg-config','--modversion','mpfr'),bank_files=len(manifest),table_rows=counts,reused_source_sha256={str(p.relative_to(R.parent)):digest(p) for p in sources},lab_source_sha256={p.name:digest(p) for p in D.iterdir() if p.suffix in ('.py','.sh','.cpp','.rs')})
    (D/'provenance.json').write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
    print(f'Validated {len(manifest)} bank files and {len(counts)} numerical tables.')
if __name__=='__main__':run()
