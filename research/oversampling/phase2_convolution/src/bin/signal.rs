//! Stream a caller-supplied stereo test vector and flush the complete FIR tail.
#[path = "../kernel.rs"]
mod kernel;
use kernel::{Bank, Frame};
use std::io::Write;
fn read(name: &str) -> Vec<f64> {
    let bytes = std::fs::read(name).unwrap();
    assert_eq!(bytes.len() % 8, 0);
    bytes
        .chunks_exact(8)
        .map(|v| f64::from_le_bytes(v.try_into().unwrap()))
        .collect()
}
fn main() {
    let a: Vec<_> = std::env::args().collect();
    let h = read(&a[1]);
    let l = a[2].parse().unwrap();
    let bank = Bank::new(&h, l);
    let mut x: Vec<Frame> = read(&a[3]).chunks_exact(2).map(|v| [v[0], v[1]]).collect();
    let blocks: Vec<usize> = a[5].split(',').map(|v| v.parse().unwrap()).collect();
    assert!(blocks.iter().all(|&b| b > 0));
    x.resize(x.len() + bank.k, [0.; 2]);
    let mut hist = vec![[0.; 2]; bank.k + blocks.iter().max().unwrap()];
    let mut y = vec![[0.; 2]; l * blocks.iter().max().unwrap()];
    let mut output = std::io::BufWriter::new(std::fs::File::create(&a[6]).unwrap());
    let mut i = 0;
    for &b in blocks.iter().cycle() {
        if i == x.len() {
            break;
        }
        let b = b.min(x.len() - i);
        hist[bank.k..bank.k + b].copy_from_slice(&x[i..i + b]);
        bank.run(&a[4], &hist[..bank.k + b], &mut y[..l * b], 0..l, 0..2);
        for frame in &y[..l * b] {
            for ch in frame {
                output.write_all(&ch.to_le_bytes()).unwrap();
            }
        }
        hist.copy_within(b..b + bank.k, 0);
        i += b;
    }
    output.flush().unwrap();
}
