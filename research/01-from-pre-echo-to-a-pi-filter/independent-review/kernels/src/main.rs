//! Review driver around a verbatim copy of the research kernel (kernel.rs) and
//! the sum/difference prototype (sd.rs).
//!
//!   stream COEFFS L KERNEL INPUT.f64 BLOCKS OUTPUT.f64
//!       Streams stereo input through KERNEL (s4, w4, t8, scalar, ... or sd4)
//!       with the comma-separated callback sizes, zero-padding K frames to
//!       flush the tail. Writes interleaved f64 output.
//!   time COEFFS L KERNEL BLOCK LOOPS
//!       Frozen-input timing like the research's isolated.rs. Prints µs/block.
//!   effective COEFFS OUT.f64
//!       Writes the effective (p±q)/2 coefficients of the sd4 bank as hi,lo
//!       pairs in prototype order (2 doubles per tap).
mod kernel;
mod sd;
use kernel::{Bank, Frame};
use std::{hint::black_box, io::Write, time::Instant};

fn read(name: &str) -> Vec<f64> {
    std::fs::read(name)
        .unwrap()
        .chunks_exact(8)
        .map(|v| f64::from_le_bytes(v.try_into().unwrap()))
        .collect()
}

enum K {
    Research(Bank),
    Sd(sd::SdBank),
}

impl K {
    fn k(&self) -> usize {
        match self {
            K::Research(b) => b.k,
            K::Sd(b) => b.k,
        }
    }
    fn run(&self, kind: &str, x: &[Frame], y: &mut [Frame], l: usize) {
        match self {
            K::Research(b) => b.run(kind, x, y, 0..l, 0..2),
            K::Sd(b) => unsafe { b.slide::<4>(x, y) },
        }
    }
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let h = read(&a[2]);
    match a[1].as_str() {
        "effective" => {
            let bank = sd::SdBank::new(&h);
            let k = bank.k;
            let n = h.len();
            let mut out = vec![0f64; 2 * n];
            // centre and copy phase are unchanged
            for i in 0..n {
                out[2 * i] = h[i];
            }
            let eff = bank.effective();
            // c[p][j] = h[p + 4 (k-1-j)] for p = 1, 3 ; mirror taps follow by symmetry
            for (j, e) in eff.iter().enumerate() {
                for (p, hi, lo) in [(1usize, e[0], e[1]), (3usize, e[2], e[3])] {
                    let idx = p + 4 * (k - 1 - j);
                    out[2 * idx] = hi;
                    out[2 * idx + 1] = lo;
                    let mirror = n - 1 - idx;
                    out[2 * mirror] = hi;
                    out[2 * mirror + 1] = lo;
                }
            }
            let bytes: Vec<u8> = out.iter().flat_map(|v| v.to_le_bytes()).collect();
            std::fs::write(&a[3], bytes).unwrap();
        }
        "stream" => {
            let l: usize = a[3].parse().unwrap();
            let kind = a[4].as_str();
            let bank = if kind == "sd4" {
                K::Sd(sd::SdBank::new(&h))
            } else {
                K::Research(Bank::new(&h, l))
            };
            let k = bank.k();
            let mut x: Vec<Frame> = read(&a[5]).chunks_exact(2).map(|v| [v[0], v[1]]).collect();
            let blocks: Vec<usize> = a[6].split(',').map(|v| v.parse().unwrap()).collect();
            x.resize(x.len() + k, [0.; 2]);
            let bmax = *blocks.iter().max().unwrap();
            let mut hist = vec![[0.; 2]; k + bmax];
            let mut y = vec![[0.; 2]; l * bmax];
            let mut out = std::io::BufWriter::new(std::fs::File::create(&a[7]).unwrap());
            let mut i = 0;
            for &b in blocks.iter().cycle() {
                if i == x.len() {
                    break;
                }
                let b = b.min(x.len() - i);
                hist[k..k + b].copy_from_slice(&x[i..i + b]);
                bank.run(kind, &hist[..k + b], &mut y[..l * b], l);
                for f in &y[..l * b] {
                    for v in f {
                        out.write_all(&v.to_le_bytes()).unwrap();
                    }
                }
                hist.copy_within(b..b + k, 0);
                i += b;
            }
        }
        "time" => {
            let l: usize = a[3].parse().unwrap();
            let kind = a[4].as_str();
            let b: usize = a[5].parse().unwrap();
            let loops: usize = a[6].parse().unwrap();
            let bank = if kind == "sd4" {
                K::Sd(sd::SdBank::new(&h))
            } else {
                K::Research(Bank::new(&h, l))
            };
            let k = bank.k();
            let x: Vec<Frame> = (0..b + k)
                .map(|i| [(i as f64 * 0.1).sin(), (i as f64 * 0.3).cos()])
                .collect();
            let mut y = vec![[0.; 2]; l * b];
            let mut samples = Vec::new();
            let mut sum = 0.;
            for rep in 0..7 {
                let start = Instant::now();
                for j in 0..loops {
                    bank.run(kind, black_box(&x), &mut y, l);
                    sum += black_box(&y)[j % y.len()][j % 2];
                }
                if rep > 0 {
                    samples.push(start.elapsed().as_secs_f64() * 1e6 / loops as f64);
                }
            }
            samples.sort_by(f64::total_cmp);
            println!("{},{l},{b},{kind},{loops},{:.3},{:.3},{:.6}", h.len(), samples[samples.len() / 2], samples[0], sum);
        }
        _ => panic!("mode"),
    }
}
