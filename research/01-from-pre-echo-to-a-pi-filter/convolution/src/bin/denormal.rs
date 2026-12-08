//! Per-process FPCR controls and silence-versus-subnormal arithmetic time.
#[path = "../kernel.rs"]
mod kernel;
use kernel::Bank;
use std::{arch::asm, hint::black_box, time::Instant};
fn main() {
    let a: Vec<_> = std::env::args().collect();
    let h: Vec<_> = std::fs::read(&a[1])
        .unwrap()
        .chunks_exact(8)
        .map(|b| f64::from_le_bytes(b.try_into().unwrap()))
        .collect();
    let bank = Bank::new(&h, 4);
    let fpcr: u64;
    unsafe {
        asm!("mrs {}, fpcr",out(reg)fpcr);
    }
    for fz in [false, true] {
        let config = if fz {
            fpcr | (1 << 24)
        } else {
            fpcr & !(1 << 24)
        };
        unsafe {
            asm!("msr fpcr, {}", "isb",in(reg)config);
        }
        for scale in [0., 0.3, 1e-309] {
            let input: Vec<_> = (0..bank.k + 32)
                .map(|i| [scale * (i as f64 * 0.01).cos(), scale])
                .collect();
            let mut y = [[0.; 2]; 128];
            let start = Instant::now();
            for _ in 0..512 {
                bank.run("w4", black_box(&input), &mut y, 0..4, 0..2);
                black_box(&y);
            }
            let us = start.elapsed().as_secs_f64() * 1e6 / 512.;
            println!(
                "{fpcr},{fz},{:016x},{us:.4},{:016x},{:016x}",
                scale.to_bits(),
                y[0][1].to_bits(),
                y[1][1].to_bits()
            );
        }
    }
    unsafe {
        asm!("msr fpcr, {}", "isb",in(reg)fpcr);
    }
}
