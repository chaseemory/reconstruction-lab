#[path="../../../crates/contourd/src/quantize.rs"] mod quantize;
use quantize::Quantizer;
#[unsafe(no_mangle)]
pub unsafe extern "C" fn quant24(input:*const f64, output:*mut i32,n:usize,lane:usize,skip:usize) {
    let mut q=Quantizer::new(24,24);
    for _ in 0..skip { q.sample(0.1234567,lane,false); }
    for i in 0..n {unsafe{*output.add(i)=q.sample(*input.add(i),lane,false);}}
}
