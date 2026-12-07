//! Measure the production output quantizer on coherent tones.
#[path = "../../../../../crates/contourd/src/quantize.rs"]
mod quantize;
use std::io::Write;
fn main() {
    let a: Vec<_> = std::env::args().collect();
    let bits: u32 = a[1].parse().unwrap();
    let amp: f64 = a[2].parse().unwrap();
    let n = 1usize << 17;
    let mut quant = quantize::Quantizer::new(bits, bits);
    let mut out = std::io::BufWriter::new(std::fs::File::create(&a[3]).unwrap());
    for i in 0..n {
        let v = amp * (std::f64::consts::TAU * ((i * 997) % n) as f64 / n as f64).sin();
        let err = (quant.sample(v, 0, false) as f64) * 2f64.powi(1 - bits as i32) - v;
        out.write_all(&err.to_le_bytes()).unwrap();
    }
}
