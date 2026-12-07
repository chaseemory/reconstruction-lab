use std::arch::aarch64::*;
use wide::f64x2;

pub type Frame = [f64; 2];

pub struct Bank {
    pub l: usize,
    pub k: usize,
    pub c: Vec<Vec<f64>>,
    pub packed: Vec<f64>,
    pub copy: bool,
}

impl Bank {
    pub fn new(h: &[f64], l: usize) -> Self {
        assert!(matches!(l, 2 | 4) && h.len() > 2 * l);
        assert!(
            h.iter()
                .zip(h.iter().rev())
                .all(|(a, b)| a.is_finite() && a == b)
        );
        assert_eq!((h.len() - 1) % (2 * l), 0);
        let k = (h.len() - 1) / l;
        let copy = h
            .iter()
            .step_by(l)
            .enumerate()
            .all(|(i, &v)| v == if i == k / 2 { 1.0 } else { 0.0 });
        // Oldest to newest. Phase zero alone includes the oldest frame.
        let c: Vec<Vec<f64>> = (0..l)
            .map(|p| h[p..].iter().step_by(l).rev().copied().collect())
            .collect();
        let packed = (0..k)
            .flat_map(|j| {
                (usize::from(copy)..l).map({
                    let c = &c;
                    move |p| c[p][j + usize::from(p == 0)]
                })
            })
            .collect();
        Self {
            l,
            k,
            c,
            packed,
            copy,
        }
    }

    #[inline(never)]
    unsafe fn tiled<const T: usize, const P: usize>(&self, x: &[Frame], y: &mut [Frame]) {
        let l = self.l;
        let base = l - P;
        let mut i = 0;
        while i + T <= y.len() / l {
            // The checked caller supplies k preceding frames and a complete tile.
            unsafe {
                let mut acc = [[vdupq_n_f64(0.); P]; T];
                for j in 0..self.k {
                    let coeff = self.packed.as_ptr().add(P * j);
                    let pair = if P >= 2 {
                        vld1q_f64(coeff)
                    } else {
                        vdupq_n_f64(*coeff)
                    };
                    for t in 0..T {
                        let v = vld1q_f64(x.get_unchecked(i + t + j + 1).as_ptr());
                        acc[t][0] = vfmaq_laneq_f64::<0>(acc[t][0], v, pair);
                        if P >= 2 {
                            acc[t][1] = vfmaq_laneq_f64::<1>(acc[t][1], v, pair);
                        }
                        if P >= 3 {
                            acc[t][2] = vfmaq_n_f64(acc[t][2], v, *coeff.add(2));
                        }
                        if P == 4 {
                            acc[t][3] = vfmaq_n_f64(acc[t][3], v, *coeff.add(3));
                        }
                    }
                }
                for t in 0..T {
                    if self.copy {
                        y[(i + t) * l] = x[i + t + self.k / 2];
                    } else {
                        let oldest = vld1q_f64(x[i + t].as_ptr());
                        acc[t][0] = vfmaq_n_f64(acc[t][0], oldest, self.c[0][0]);
                    }
                    for p in 0..P {
                        vst1q_f64(y[(i + t) * l + p + base].as_mut_ptr(), acc[t][p]);
                    }
                }
            }
            i += T;
        }
        if i < y.len() / l {
            self.direct("scalar", &x[i..], &mut y[i * l..], 0..l, 0..2);
        }
    }

    #[inline(never)]
    unsafe fn wings<const T: usize, const FOUR: bool>(&self, x: &[Frame], y: &mut [Frame]) {
        let l = if FOUR { 4 } else { 2 };
        let k = self.k;
        let mut i = 0;
        while i + T <= y.len() / l {
            unsafe {
                let zero = vdupq_n_f64(0.);
                let mut lo = [zero; T];
                let mut mid = [zero; T];
                let mut hi = [zero; T];
                // The outside taps enter first. Conjugate phases exchange their
                // coefficients across the center. The half phase folds on itself.
                for j in 0..k / 2 {
                    let coeff = self.packed.as_ptr().add(j * (l - 1));
                    let pair = if FOUR {
                        vld1q_f64(coeff)
                    } else {
                        vdupq_n_f64(*coeff)
                    };
                    for t in 0..T {
                        let left = vld1q_f64(x.get_unchecked(i + t + j + 1).as_ptr());
                        let right = vld1q_f64(x.get_unchecked(i + t + k - j).as_ptr());
                        let both = vaddq_f64(left, right);
                        if FOUR {
                            lo[t] = vfmaq_laneq_f64::<0>(lo[t], left, pair);
                            lo[t] = vfmaq_n_f64(lo[t], right, *coeff.add(2));
                            hi[t] = vfmaq_n_f64(hi[t], left, *coeff.add(2));
                            hi[t] = vfmaq_laneq_f64::<0>(hi[t], right, pair);
                            mid[t] = vfmaq_laneq_f64::<1>(mid[t], both, pair);
                        } else {
                            mid[t] = vfmaq_laneq_f64::<0>(mid[t], both, pair);
                        }
                    }
                }
                for t in 0..T {
                    let frame = (i + t) * l;
                    y[frame] = x[i + t + k / 2];
                    vst1q_f64(y[frame + l / 2].as_mut_ptr(), mid[t]);
                    if FOUR {
                        vst1q_f64(y[frame + 1].as_mut_ptr(), lo[t]);
                        vst1q_f64(y[frame + 3].as_mut_ptr(), hi[t]);
                    }
                }
            }
            i += T;
        }
        if i < y.len() / l {
            // A short final tile preserves the same outside-in FP64 order.
            unsafe {
                self.wings::<1, FOUR>(&x[i..], &mut y[i * l..]);
            }
        }
    }

    // An input-vector sliding window across adjacent output instants. Unroll a
    // complete rotation so physical registers can keep the previous vectors.
    #[inline(never)]
    unsafe fn slide<const T: usize, const FOUR: bool>(&self, x: &[Frame], y: &mut [Frame]) {
        let l = if FOUR { 4 } else { 2 };
        let k = self.k;
        let mut i = 0;
        while i + T <= y.len() / l && (k / 2) % T == 0 {
            unsafe {
                let zero = vdupq_n_f64(0.);
                let mut a = [zero; T];
                let mut b = [zero; T];
                let mut c = [zero; T];
                let mut left = [zero; T];
                let mut right = [zero; T];
                for t in 0..T {
                    left[t] = vld1q_f64(x.get_unchecked(i + 1 + t).as_ptr());
                    right[t] = vld1q_f64(x.get_unchecked(i + k + t).as_ptr());
                }
                for base in (0..k / 2).step_by(T) {
                    for q in 0..T {
                        let j = base + q;
                        let coeff = self.packed.as_ptr().add(j * (l - 1));
                        let v = if FOUR {
                            vld1q_f64(coeff)
                        } else {
                            vdupq_n_f64(*coeff)
                        };
                        for t in 0..T {
                            let f = left[(q + t) % T];
                            let g = right[(T + t - q) % T];
                            if FOUR {
                                a[t] = vfmaq_laneq_f64::<0>(a[t], f, v);
                                a[t] = vfmaq_n_f64(a[t], g, *coeff.add(2));
                                c[t] = vfmaq_n_f64(c[t], f, *coeff.add(2));
                                c[t] = vfmaq_laneq_f64::<0>(c[t], g, v);
                                b[t] = vfmaq_laneq_f64::<1>(b[t], vaddq_f64(f, g), v);
                            } else {
                                b[t] = vfmaq_laneq_f64::<0>(b[t], vaddq_f64(f, g), v);
                            }
                        }
                        left[q] = vld1q_f64(x.get_unchecked(i + j + T + 1).as_ptr());
                        right[T - 1 - q] = vld1q_f64(x.get_unchecked(i + k - j - 1).as_ptr());
                    }
                }
                for t in 0..T {
                    let frame = (i + t) * l;
                    y[frame] = x[i + t + k / 2];
                    vst1q_f64(y[frame + l / 2].as_mut_ptr(), b[t]);
                    if FOUR {
                        vst1q_f64(y[frame + 1].as_mut_ptr(), a[t]);
                        vst1q_f64(y[frame + 3].as_mut_ptr(), c[t]);
                    }
                }
            }
            i += T;
        }
        if i < y.len() / l {
            // A short final tile preserves the same outside-in FP64 order.
            unsafe {
                self.wings::<1, FOUR>(&x[i..], &mut y[i * l..]);
            }
        }
    }

    // Lanes are two consecutive outputs of the same phase and channel.
    unsafe fn time_lanes(&self, x: &[Frame], y: &mut [Frame], lanes: std::ops::Range<usize>) {
        let l = self.l;
        let count = y.len() / l;
        for i in (0..count - count % 2).step_by(2) {
            for ch in lanes.clone() {
                for p in 0..l {
                    if self.copy && p == 0 {
                        y[i * l][ch] = x[i + self.k / 2][ch];
                        y[(i + 1) * l][ch] = x[i + 1 + self.k / 2][ch];
                        continue;
                    }
                    let from = i + usize::from(p != 0);
                    unsafe {
                        let mut sums = [vdupq_n_f64(0.); 4];
                        for (j, &c) in self.c[p].iter().enumerate() {
                            let pair = vld2q_f64(x.as_ptr().add(from + j).cast());
                            sums[j % 4] =
                                vfmaq_n_f64(sums[j % 4], if ch == 0 { pair.0 } else { pair.1 }, c);
                        }
                        let v = vaddq_f64(vaddq_f64(sums[0], sums[2]), vaddq_f64(sums[1], sums[3]));
                        y[i * l + p][ch] = vgetq_lane_f64::<0>(v);
                        y[(i + 1) * l + p][ch] = vgetq_lane_f64::<1>(v);
                    }
                }
            }
        }
        if count % 2 == 1 {
            self.direct(
                "scalar",
                &x[count - 1..],
                &mut y[(count - 1) * l..],
                0..l,
                lanes,
            );
        }
    }

    // Lanes are two polyphase outputs of one channel. The third active phase
    // runs in a separate scalar accumulator for the centered 4x comparison.
    unsafe fn phase_lanes(&self, x: &[Frame], y: &mut [Frame], lanes: std::ops::Range<usize>) {
        for (i, out) in y.chunks_exact_mut(4).enumerate() {
            for ch in lanes.clone() {
                unsafe {
                    let mut pair = vdupq_n_f64(0.);
                    let mut third = 0.;
                    for j in 0..self.k {
                        let c = self.packed.as_ptr().add(3 * j);
                        let v = x[i + j + 1][ch];
                        pair = vfmaq_n_f64(pair, vld1q_f64(c), v);
                        third = v.mul_add(*c.add(2), third);
                    }
                    out[0][ch] = x[i + self.k / 2][ch];
                    out[1][ch] = vgetq_lane_f64::<0>(pair);
                    out[2][ch] = vgetq_lane_f64::<1>(pair);
                    out[3][ch] = third;
                }
            }
        }
    }

    pub fn run(
        &self,
        kind: &str,
        x: &[Frame],
        y: &mut [Frame],
        phases: std::ops::Range<usize>,
        lanes: std::ops::Range<usize>,
    ) {
        assert_eq!(y.len() % self.l, 0);
        assert!(x.len() >= self.k + y.len() / self.l);
        if phases == (0..self.l) {
            if kind == "output-lanes" {
                return unsafe { self.time_lanes(x, y, lanes) };
            }
            if kind == "phase-lanes" && self.copy && self.l == 4 {
                return unsafe { self.phase_lanes(x, y, lanes) };
            }
        }
        if phases == (0..self.l) && lanes == (0..2) {
            if self.copy {
                macro_rules! slide {
                    ($t:literal) => {
                        unsafe {
                            if self.l == 4 {
                                self.slide::<$t, true>(x, y)
                            } else {
                                self.slide::<$t, false>(x, y)
                            }
                        }
                    };
                }
                match kind {
                    "s2" => return slide!(2),
                    "s4" => return slide!(4),
                    "s8" => return slide!(8),
                    _ => (),
                }
                macro_rules! wings {
                    ($t:literal) => {
                        unsafe {
                            if self.l == 4 {
                                self.wings::<$t, true>(x, y)
                            } else {
                                self.wings::<$t, false>(x, y)
                            }
                        }
                    };
                }
                match kind {
                    "w2" => return wings!(2),
                    "w4" => return wings!(4),
                    "w8" => return wings!(8),
                    _ => (),
                }
            }
            macro_rules! tile {
                ($n:literal) => {
                    // AArch64 mandates Advanced SIMD on the two research platforms.
                    unsafe {
                        match self.l - usize::from(self.copy) {
                            1 => self.tiled::<$n, 1>(x, y),
                            2 => self.tiled::<$n, 2>(x, y),
                            3 => self.tiled::<$n, 3>(x, y),
                            4 => self.tiled::<$n, 4>(x, y),
                            _ => unreachable!(),
                        }
                    }
                };
            }
            match kind {
                "t1" => return tile!(1),
                "t2" => return tile!(2),
                "t4" => return tile!(4),
                "t8" => return tile!(8),
                _ => (),
            }
        }
        self.direct(kind, x, y, phases, lanes)
    }

    fn direct(
        &self,
        kind: &str,
        x: &[Frame],
        y: &mut [Frame],
        phases: std::ops::Range<usize>,
        lanes: std::ops::Range<usize>,
    ) {
        for (i, frame) in y.chunks_exact_mut(self.l).enumerate() {
            for p in phases.clone() {
                if self.copy && p == 0 {
                    for ch in lanes.clone() {
                        frame[0][ch] = x[i + self.k / 2][ch];
                    }
                    continue;
                }
                let c = &self.c[p];
                let start = i + usize::from(p != 0);
                let v = &x[start..start + c.len()];
                if kind == "wide" || kind == "fold" {
                    let mut sums = [f64x2::splat(0.); 4];
                    if kind == "fold" && p * 2 == self.l {
                        for j in 0..c.len() / 2 {
                            let pair = f64x2::new(v[j]) + f64x2::new(v[c.len() - 1 - j]);
                            sums[j % 4] = pair.mul_add(f64x2::splat(c[j]), sums[j % 4]);
                        }
                    } else {
                        for (j, (&s, &a)) in v.iter().zip(c).enumerate() {
                            sums[j % 4] = f64x2::new(s).mul_add(f64x2::splat(a), sums[j % 4]);
                        }
                    }
                    let z = ((sums[0] + sums[2]) + (sums[1] + sums[3])).to_array();
                    for ch in lanes.clone() {
                        frame[p][ch] = z[ch];
                    }
                } else {
                    for ch in lanes.clone() {
                        frame[p][ch] = match kind {
                            "scalar" => v.iter().zip(c).fold(0., |s, (a, b)| s + a[ch] * b),
                            "kahan" => {
                                let (mut s, mut e) = (0., 0.);
                                for (a, b) in v.iter().zip(c) {
                                    let t = a[ch] * b - e;
                                    let u = s + t;
                                    e = (u - s) - t;
                                    s = u;
                                }
                                s
                            }
                            "tap" => unsafe {
                                let mut s = [vdupq_n_f64(0.); 4];
                                for j in (0..c.len() - 1).step_by(2) {
                                    let a = vld2q_f64(v.as_ptr().add(j).cast());
                                    let k = j / 2 % 4;
                                    s[k] = vfmaq_f64(
                                        s[k],
                                        if ch == 0 { a.0 } else { a.1 },
                                        vld1q_f64(c.as_ptr().add(j)),
                                    );
                                }
                                vaddvq_f64(vaddq_f64(vaddq_f64(s[0], s[1]), vaddq_f64(s[2], s[3])))
                                    + if c.len() % 2 == 1 {
                                        v[c.len() - 1][ch] * c[c.len() - 1]
                                    } else {
                                        0.
                                    }
                            },
                            _ => v.iter().zip(c).fold(0., |s, (a, b)| a[ch].mul_add(*b, s)),
                        }
                    }
                }
            }
        }
    }
}
