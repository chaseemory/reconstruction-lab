from filters import *
import platform,scipy, shutil, time
def main():
    paths=['../02-what-a-million-taps-bought/lab.py','../02-what-a-million-taps-bought/ddgrid.cpp','../06-why-accurate-samples-can-shift-a-transient/trials.py','../06-why-accurate-samples-can-shift-a-transient/metrics.py','../06-why-accurate-samples-can-shift-a-transient/baseline-bounds.csv','../07-beyond-binary64/common7.py','../07-beyond-binary64/dither.py','../07-beyond-binary64/dither.cpp','../05-bandwidth-on-one-pi4-core/banks/9808/L16.packed']
    prefix=Path(subprocess.check_output(['brew','--prefix','sox'],text=True).strip())
    sox_path=Path(shutil.which('sox'))
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    cfg=dict(os=platform.platform(),host='Apple M1',python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,sox_formula=prefix.resolve().name,sox_executable_sha256=sha(sox_path),sox_library_sha256=sha(prefix/'lib/libsox.dylib'),source_sha256={p:sha(D/p) for p in paths})
    (D/'provenance.json').write_text(json.dumps(cfg,indent=2)+'\n')
    r=[];rng=np.random.default_rng(835);x=rng.uniform(-.35,.35,32768);models=banks()
    for m in models.values():
        native(m,x)
        for i in range(3):
            t=time.monotonic();y=native(m,x);e=time.monotonic()-t
            r.append(dict(name=m.name,trial=i,frames=len(x),native_rate=48000*m.f,wall_seconds=e,wall_audio=e*48000/len(x),sum=float(sum(y[::1024]))))
    save('native-context.csv',r)
    np.savez_compressed(D/'representative-banks.npz',**{k:m.h for k,m in models.items() if k not in ('Standard','SoX')})
if __name__=='__main__':main()
