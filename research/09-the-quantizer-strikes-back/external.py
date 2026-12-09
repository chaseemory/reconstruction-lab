"""Compile the user's existing quantizer and PEQ in scratch; only digests leave the machine."""
from native import *
import sys

def contour():
    root=Path(os.environ.get('CONTOUR_ROOT',Path.home()/'contour'))
    assert (root/'crates/contourd/src/quantize.rs').is_file()
    return root

@functools.cache
def current():
    p=contour()/'crates/contourd/src/quantize.rs'
    body=p.read_text().split('pub struct Quantizer {',1)[1].split('#[cfg(target_os = "macos")]')[0]
    src='pub struct Quantizer {'+body+"""
#[no_mangle] pub unsafe extern "C" fn production(bits:u32, exact:bool,x:*const f64,y:*mut i32,n:usize) {
 let mut q=Quantizer::new(32,bits);
 for i in 0..2*n {*y.add(i)=q.sample(*x.add(i),i%2,exact)>>(32-bits);}
}
"""
    (W/'current.rs').write_text(src)
    subprocess.run(['rustc','--edition=2021','-O','--crate-type','cdylib',W/'current.rs','-o',W/'current.so'],check=True)
    fn=ct.CDLL(str(W/'current.so')).production;fn.argtypes=[I,ct.c_bool,P,P,ct.c_size_t];return fn
def baseline(x,b,exact=False):
    a=np.ascontiguousarray(x,'f8');y=np.empty(a.shape,'i4')
    current()(b,exact,ptr(a),ptr(y),len(a));return y

@functools.cache
def eq():
    project=W/'eq';(project/'src').mkdir(exist_ok=True,parents=True)
    (project/'Cargo.toml').write_text('[workspace]\n[package]\nname="peq-ix"\nversion="0.1.0"\nedition="2021"\n[lib]\ncrate-type=["cdylib"]\n[dependencies]\ncontour-dsp={path="'+str(contour()/'crates/contour-dsp')+'"}\n')
    (project/'src/lib.rs').write_text("""
use contour_dsp::{BellTarget,StereoBell};
struct Pipeline { bands:Vec<StereoBell>, fs:u32, blocks:usize }
#[no_mangle] pub extern "C" fn eq_new(fs:u32)->*mut std::ffi::c_void {
 let bands=(0..12).map(|i|StereoBell::new(BellTarget::new(fs,60.0*1.6_f64.powi(i),0.9,if i%2==0 {1.5} else {-2.0}).unwrap())).collect();
 Box::into_raw(Box::new(Pipeline{bands,fs,blocks:0})).cast()
}
#[no_mangle] pub unsafe extern "C" fn eq_block(ptr:*mut std::ffi::c_void,x:*mut f64,n:usize){
 let state=&mut *ptr.cast::<Pipeline>();let frames=std::slice::from_raw_parts_mut(x as *mut [f64;2],n);
 for blk in frames.chunks_mut(512){
  for (i,b) in state.bands.iter_mut().enumerate(){
   let next=if i==6 && state.blocks%8==0 {Some(BellTarget::new(state.fs,60.0*1.6_f64.powi(6)*(1.0+0.1*(state.blocks as f64/25.0).sin()),0.9,1.5).unwrap())}else{None};
   b.process_block(blk,next).unwrap();
  }
  state.blocks+=1;
 }
}
#[no_mangle] pub unsafe extern "C" fn eq_free(p:*mut std::ffi::c_void){drop(Box::from_raw(p.cast::<Pipeline>()));}
#[no_mangle] pub unsafe extern "C" fn equalize(x:*mut f64,n:usize,fs:u32){
 let p=eq_new(fs);eq_block(p,x,n);eq_free(p);
}
""")
    subprocess.run(['cargo','build','--offline','--release','--manifest-path',project/'Cargo.toml'],check=True)
    fn=ct.CDLL(str(project/'target/release/libpeq_ix.dylib')).equalize;fn.argtypes=[P,ct.c_size_t,I];return fn

def music(manifest,lab):
    sys.path.insert(0,str(lab))
    from filters import banks,native
    rows=[]
    for i,r in enumerate(json.loads(Path(manifest).read_text())):
        fs=int(r['sample_rate']);raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(r['start']),'-i',r['path'],'-t','1.6','-f','f64le','-'])
        x=np.frombuffer(raw,'<f8').reshape(-1,2)[:65536]
        z=np.ascontiguousarray(np.stack([native(banks()['Standard'],.45*x[:,c],fs) for c in range(2)],axis=1))
        eq()(ptr(z),len(z),fs*16)
        out=z[32768:-32768];np.save(W/f'music-{i}.npy',out)
        rows.append(dict(id=i,fs=fs*16,frames=len(out),input_sha256=hashlib.sha256(x.tobytes()).hexdigest(),peq_sha256=hashlib.sha256(out.tobytes()).hexdigest(),peak=max(abs(out).flat)))
    save('music-sources.csv',rows)
if __name__=='__main__':music(sys.argv[1],Path(sys.argv[2]))
