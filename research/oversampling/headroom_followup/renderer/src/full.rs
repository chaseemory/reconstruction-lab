// Full natural drains, bounded FIR workspace. A complex stream carries independent
// left and right samples; real filter coefficients convolve each component separately.
use super::{BLOCK, profile};
use crate::envelope::{Detector, LimitStats};
use rustfft::{Fft, FftPlanner, num_complex::Complex64};
use serde::Serialize;
use std::{
    io::{self, Read},
    sync::Arc,
};
const FFT: usize = 16384;
const HISTORY: usize = 4096;
const STEP: usize = FFT - HISTORY;
const EPS: f64 = 1.0e-12;
#[derive(Default, Serialize)]
struct Level {
    frames: u64,
    samples: u64,
    runs: u64,
    longest: u64,
    #[serde(skip)]
    last: Option<u64>,
    #[serde(skip)]
    streak: u64,
}
impl Level {
    fn add(&mut self, index: u64, l: f64, r: f64, threshold: f64) {
        self.frames += 1;
        self.samples += u64::from(l > threshold) + u64::from(r > threshold);
        if self.last != index.checked_sub(1) || self.frames == 1 {
            self.runs += 1;
            self.streak = 0;
        }
        self.streak += 1;
        self.longest = self.longest.max(self.streak);
        self.last = Some(index);
    }
}
#[derive(Serialize)]
struct ResultRow {
    profile: String,
    preamp_db: f64,
    source_frames: usize,
    sink_frames: usize,
    limiter: LimitStats,
    source_peak: f64,
    peak: f64,
    source_over: [u64; 4],
    levels: [Level; 4],
}
struct Transfer {
    fwd: Arc<dyn Fft<f64>>,
    inv: Arc<dyn Fft<f64>>,
    h: [Vec<Complex64>; 3],
}
impl Transfer {
    fn new(raw: &[u8]) -> Self {
        let coeff: Vec<_> = raw
            .chunks_exact(8)
            .map(|x| f64::from_le_bytes(x.try_into().unwrap()))
            .collect();
        assert_eq!(coeff.len(), 4 * HISTORY + 1);
        let mut plan = FftPlanner::new();
        let fwd = plan.plan_fft_forward(FFT);
        let inv = plan.plan_fft_inverse(FFT);
        let h = std::array::from_fn(|phase| {
            let mut v = vec![Complex64::default(); FFT];
            for (j, c) in coeff[phase + 1..].iter().step_by(4).enumerate() {
                v[j].re = *c / FFT as f64;
            }
            fwd.process(&mut v);
            v
        });
        Self { fwd, inv, h }
    }
}
fn survey(
    name: &str,
    rate: u32,
    input: &[[f64; 2]],
    transfer: &Transfer,
    factor: usize,
) -> ResultRow {
    let (mut chain, preamp_db) = profile(name, rate);
    let total = input.len() + HISTORY;
    let mut detector = Detector::new(rate * factor as u32);
    let mut row = ResultRow {
        profile: name.to_owned(),
        preamp_db,
        source_frames: input.len(),
        sink_frames: factor * total,
        limiter: Default::default(),
        source_peak: 0.,
        peak: 0.,
        source_over: [0; 4],
        levels: Default::default(),
    };
    let limits = [0., 1., 2., 3.].map(|d| 10f64.powf(d / 20.) * (1. + EPS));
    let mut time = vec![Complex64::default(); FFT];
    let mut freq = time.clone();
    let mut output = [time.clone(), time.clone(), time.clone()];
    let mut scratch = vec![
        Complex64::default();
        transfer
            .fwd
            .get_inplace_scratch_len()
            .max(transfer.inv.get_inplace_scratch_len())
    ];
    let mut work = vec![[0.; 2]; STEP];
    for start in (0..total).step_by(STEP) {
        let n = (total - start).min(STEP);
        time[HISTORY..].fill(Complex64::default());
        let count = input.len().saturating_sub(start).min(n);
        work[..count]
            .copy_from_slice(&input[start.min(input.len())..start.min(input.len()) + count]);
        for chunk in work[..count].chunks_mut(BLOCK) {
            chain.process_block(1, chunk, None).unwrap();
        }
        for (ix, &[l, r]) in work[..count].iter().enumerate() {
            time[HISTORY + ix] = Complex64::new(l, r);
            let peak = l.abs().max(r.abs());
            row.source_peak = row.source_peak.max(peak);
            if peak > limits[0] {
                for (j, &limit) in limits.iter().enumerate() {
                    row.source_over[j] += u64::from(peak > limit);
                }
            }
        }
        freq.copy_from_slice(&time);
        transfer.fwd.process_with_scratch(&mut freq, &mut scratch);
        for (index, (out, h)) in output.iter_mut().zip(&transfer.h).enumerate() {
            if factor == 2 && index != 1 {
                continue;
            }
            for ((y, x), c) in out.iter_mut().zip(&freq).zip(h) {
                *y = x * c;
            }
            transfer.inv.process_with_scratch(out, &mut scratch);
        }
        for j in 0..n {
            let v = HISTORY + j;
            for (phase, x) in [
                time[v - HISTORY / 2],
                output[0][v],
                output[1][v],
                output[2][v],
            ]
            .into_iter()
            .enumerate()
            {
                if factor == 2 && phase % 2 == 1 {
                    continue;
                }
                let (l, r) = (x.re.abs(), x.im.abs());
                let peak = l.max(r);
                assert!(peak.is_finite());
                detector.push(peak, l * l + r * r);
                row.peak = row.peak.max(peak);
                if peak > limits[0] {
                    let ix = (factor * (start + j) + phase / (4 / factor)) as u64;
                    for (stats, &limit) in row.levels.iter_mut().zip(&limits) {
                        if peak <= limit {
                            break;
                        }
                        stats.add(ix, l, r, limit);
                    }
                }
            }
        }
        time.copy_within(STEP..FFT, 0);
    }
    row.limiter = detector.finish();
    row
}
pub fn run(rate: u32, path: &str, factor: usize) {
    let mut raw = Vec::new();
    io::stdin().read_to_end(&mut raw).unwrap();
    assert_eq!(raw.len() % 16, 0);
    let data: Vec<_> = raw
        .chunks_exact(16)
        .map(|p| {
            [
                f64::from_le_bytes(p[..8].try_into().unwrap()),
                f64::from_le_bytes(p[8..].try_into().unwrap()),
            ]
        })
        .collect();
    drop(raw);
    let transfer = Transfer::new(&std::fs::read(path).unwrap());
    let rows: Vec<_> = ["flat", "tonal", "corrective", "corrective_eq", "mild_cut"]
        .into_iter()
        .map(|name| survey(name, rate, &data, &transfer, factor))
        .collect();
    println!("{}", serde_json::to_string(&rows).unwrap());
}
