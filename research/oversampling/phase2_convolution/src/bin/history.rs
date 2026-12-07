//! Compare history compaction and double-written circular history with the same kernel.
#[path = "../kernel.rs"]
mod kernel;
use kernel::Bank;
use std::{hint::black_box, time::Instant};
fn main() {
    let a: Vec<_> = std::env::args().collect();
    let bytes = std::fs::read(&a[1]).unwrap();
    let h: Vec<f64> = bytes
        .chunks_exact(8)
        .map(|b| f64::from_le_bytes(b.try_into().unwrap()))
        .collect();
    let bank = Bank::new(&h, 4);
    let b = 32;
    let cap = bank.k + b;
    for mode in ["compact", "mirrored"] {
        let mut x = vec![[0.; 2]; if mode == "compact" { cap } else { 2 * cap }];
        let mut pos = 0;
        let mut y = [[0.; 2]; 128];
        let mut sum = 0.;
        let mut start = Instant::now();
        for n in 0..3500 {
            if n == 500 {
                start = Instant::now();
            }
            let input = if mode == "compact" {
                x.copy_within(b..cap, 0);
                for (j, v) in x[bank.k..].iter_mut().enumerate() {
                    let v0 = ((n * b + j) % 147) as f64 / 147.;
                    *v = [v0, 1. - v0];
                }
                &x[..cap]
            } else {
                for j in 0..b {
                    let v = ((n * b + j) % 147) as f64 / 147.;
                    x[pos] = [v, 1. - v];
                    x[pos + cap] = x[pos];
                    pos += 1;
                    if pos == cap {
                        pos = 0;
                    }
                }
                &x[pos..pos + cap]
            };
            bank.run("s4", input, &mut y, 0..4, 0..2);
            sum += black_box(&y)[n % 128][n % 2];
        }
        println!(
            "{},{mode},{:.4},{:.12}",
            h.len(),
            start.elapsed().as_secs_f64() * 1e6 / 3000.,
            sum
        );
    }
}
