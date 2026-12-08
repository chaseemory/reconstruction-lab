"""Check the directly rounded basis using the review's exhaustive and coherent references."""
import json,os,re,shutil,subprocess,sys,tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
REV=HERE.parent/'independent-review'
def main(tile=False):
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        crate=tmp/'kernels'
        shutil.copytree(REV/'kernels',crate,ignore=shutil.ignore_patterns('target'))
        p=crate/'src/sd.rs';src=p.read_text()
        if tile:
            from tile_check import refine
            src=refine(src)
        key='        Self { k, packed }'
        assert src.count(key)==1
        p.write_text(src.replace(key,'''        if let Ok(path)=std::env::var("CONTOUR_PQ") {
            let bytes=std::fs::read(path).unwrap();
            assert_eq!(bytes.len(),packed.len()*8);
            for (v,buf) in packed.iter_mut().zip(bytes.chunks_exact(8)) {
                *v=f64::from_le_bytes(buf.try_into().unwrap());
            }
        }
'''+key))
        env=dict(os.environ,CARGO_TARGET_DIR=str(tmp/'target'),RUSTFLAGS='-C target-cpu=native',
                 CONTOUR_PQ=str(HERE/'coefficients/L4-N16385-B36.pq2'))
        subprocess.run(['cargo','build','--locked','--offline','--release','--manifest-path',crate/'Cargo.toml'],env=env,check=True)
        binary=tmp/'target/release/review-kernels'
        for name in ('e5_runtime','e8_coherent'):
            s=(REV/(name+'.py')).read_text().replace('-B35','-B36')
            s=re.sub(r"^C = .*?$",'C = Path('+repr(str(HERE/'coefficients'))+')',s,flags=re.M)
            s=re.sub(r"'/private/tmp/claude-[^']+'",lambda m:repr(str(binary if m[0].endswith("review-kernels'") else tmp/'out')),s)
            if name=='e5_runtime':
                s=s.replace("es, us = errors(ys, rh, rl)","""es, us = errors(ys, rh, rl)
            ragged=run_kernel(coef,l,'sd4',x,'7,1,32,13,2,31,5')
            assert np.array_equal(ys.view('u8'),ragged.view('u8'))""")
            (tmp/(name+'.py')).write_text(s)
            shutil.copy(REV/'ddfft.py',tmp)
            subprocess.run([sys.executable,tmp/(name+'.py')],env=env,stdout=subprocess.DEVNULL,check=True)
            if tile:
                result=json.loads((tmp/(name+'.json')).read_text())
                assert result==json.loads((HERE/(name+'-direct.json')).read_text())
            else:
                shutil.copy(tmp/(name+'.json'), HERE/(name+'-direct.json'))
        # Cross-platform input is generated from integers without relying on a platform RNG.
        import numpy as np,hashlib
        x=np.random.default_rng(3941).integers(-32768,32768,size=(8192,2)).astype('<f8')/32768
        full=HERE/'cross-input.f64';x.tofile(full)
        src=HERE/'coefficients/L4-N16385-B36.f64'
        for kernel in ('s4','sd4'):
            dest=tmp/'out.f64'
            subprocess.run([binary,'stream',src,'4',kernel,full,'7,1,32,13,2,31,5',dest],check=True,env=env)
            print(kernel,hashlib.sha256(dest.read_bytes()).hexdigest())
if __name__=='__main__':main('--tile' in sys.argv)
