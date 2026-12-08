//! Frozen, nonzero input in cache, no stream or worker overhead.
#[path = "../kernel.rs"]
mod kernel;
use kernel::Bank;
use std::{hint::black_box, time::Instant};
fn main() {
    let a: Vec<_> = std::env::args().collect();
    let h: Vec<_> = std::fs::read(&a[1])
        .unwrap()
        .chunks_exact(8)
        .map(|v| f64::from_le_bytes(v.try_into().unwrap()))
        .collect();
    let l = a[2].parse().unwrap();
    let b: usize = a[3].parse().unwrap();
    let loops: usize = a[5].parse().unwrap();
    let bank = Bank::new(&h, l);
    let x: Vec<_> = (0..b + bank.k)
        .map(|i| [(i as f64 * 0.1).sin(), (i as f64 * 0.3).cos()])
        .collect();
    let mut out = vec![[0.; 2]; l * b];
    let mut sum = 0.;
    let start = Instant::now();
    for j in 0..loops {
        bank.run(&a[4], black_box(&x), &mut out, 0..l, 0..2);
        sum += black_box(&out)[j % out.len()][j % 2];
    }
    println!(
        "{},{l},{b},{},{loops},{:.3},{:.12}",
        h.len(),
        a[4],
        start.elapsed().as_secs_f64() * 1e6 / loops as f64,
        sum
    );
}
