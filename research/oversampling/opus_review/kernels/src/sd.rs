//! Review prototype: the research's rotating four-instant 4x kernel rewritten
//! to accumulate the sum and difference of the two mirrored phases.
//!
//! Phase 1 at a tap pair is c1*f + c3*g and phase 3 is c3*f + c1*g, where f and
//! g are the outer-left and outer-right history frames and c3[j] = c1[K-1-j].
//! Hence  S = y1 + y3 = sum (c1+c3)(f+g)  and  D = y1 - y3 = sum (c1-c3)(f-g),
//! and the half phase already needs f+g. Per tap pair and instant this is one
//! FADD, one FSUB and three FMLA instead of one FADD and five FMLA.
//! p = c1+c3 and q = c1-c3 are rounded once offline; the effective prototype
//! coefficients are then (p+q)/2 and (p-q)/2, whose response must be verified.
use std::arch::aarch64::*;

pub type Frame = [f64; 2];

pub struct SdBank {
    pub k: usize,
    /// [p_j, q_j, c2_j] for j < K/2, outermost first.
    pub packed: Vec<f64>,
}

impl SdBank {
    pub fn new(h: &[f64]) -> Self {
        let l = 4;
        assert_eq!((h.len() - 1) % (2 * l), 0);
        let k = (h.len() - 1) / l;
        let c: Vec<Vec<f64>> = (0..l)
            .map(|p| h[p..].iter().step_by(l).rev().copied().collect())
            .collect();
        for j in 0..k {
            assert_eq!(c[3][j], c[1][k - 1 - j]);
            assert_eq!(c[2][j], c[2][k - 1 - j]);
        }
        let mut packed = Vec::with_capacity(3 * k / 2);
        for j in 0..k / 2 {
            packed.push(c[1][j] + c[3][j]);
            packed.push(c[1][j] - c[3][j]);
            packed.push(c[2][j]);
        }
        Self { k, packed }
    }

    /// Effective binary64 prototype implied by p and q, as exact (hi, lo) pairs
    /// of c1 and c3: (p+q)/2 and (p-q)/2 computed with an error-free sum.
    pub fn effective(&self) -> Vec<[f64; 4]> {
        (0..self.k / 2)
            .map(|j| {
                let (p, q) = (self.packed[3 * j], self.packed[3 * j + 1]);
                let two = |a: f64, b: f64| {
                    let s = a + b;
                    let bb = s - a;
                    (s, (a - (s - bb)) + (b - bb))
                };
                let (s1, e1) = two(p, q);
                let (s3, e3) = two(p, -q);
                [s1 * 0.5, e1 * 0.5, s3 * 0.5, e3 * 0.5]
            })
            .collect()
    }

    /// # Safety
    /// x holds k history frames followed by y.len()/4 new frames; aarch64 only.
    pub unsafe fn slide<const T: usize>(&self, x: &[Frame], y: &mut [Frame]) {
        let k = self.k;
        assert!(x.len() >= k + y.len() / 4 && y.len() % 4 == 0);
        let mut i = 0;
        while i + T <= y.len() / 4 && (k / 2) % T == 0 {
            unsafe {
                let zero = vdupq_n_f64(0.);
                let mut s = [zero; T];
                let mut d = [zero; T];
                let mut b = [zero; T];
                let mut left = [zero; T];
                let mut right = [zero; T];
                for t in 0..T {
                    left[t] = vld1q_f64(x.get_unchecked(i + 1 + t).as_ptr());
                    right[t] = vld1q_f64(x.get_unchecked(i + k + t).as_ptr());
                }
                for base in (0..k / 2).step_by(T) {
                    for q in 0..T {
                        let j = base + q;
                        let coeff = self.packed.as_ptr().add(3 * j);
                        let v = vld1q_f64(coeff);
                        for t in 0..T {
                            let f = left[(q + t) % T];
                            let g = right[(T + t - q) % T];
                            let sum = vaddq_f64(f, g);
                            let dif = vsubq_f64(f, g);
                            s[t] = vfmaq_laneq_f64::<0>(s[t], sum, v);
                            d[t] = vfmaq_laneq_f64::<1>(d[t], dif, v);
                            b[t] = vfmaq_n_f64(b[t], sum, *coeff.add(2));
                        }
                        if i + j + T + 1 < x.len() {
                            left[q] = vld1q_f64(x.get_unchecked(i + j + T + 1).as_ptr());
                        }
                        right[T - 1 - q] = vld1q_f64(x.get_unchecked(i + k - j - 1).as_ptr());
                    }
                }
                let half = vdupq_n_f64(0.5);
                for t in 0..T {
                    let frame = (i + t) * 4;
                    y[frame] = x[i + t + k / 2];
                    vst1q_f64(y[frame + 1].as_mut_ptr(), vmulq_f64(vaddq_f64(s[t], d[t]), half));
                    vst1q_f64(y[frame + 2].as_mut_ptr(), b[t]);
                    vst1q_f64(y[frame + 3].as_mut_ptr(), vmulq_f64(vsubq_f64(s[t], d[t]), half));
                }
            }
            i += T;
        }
        if i < y.len() / 4 {
            unsafe { self.slide::<1>(&x[i..], &mut y[i * 4..]) };
        }
    }
}
