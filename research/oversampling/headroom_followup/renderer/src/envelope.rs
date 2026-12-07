// Same linked detector and dB ramps as limiter.py, retaining two short blocks.
use serde::Serialize;
#[derive(Default, Serialize)]
pub struct LimitStats {
    pub over: u64,
    pub reduced: u64,
    pub peak: f64,
    pub max_reduction_db: f64,
    pub input_energy: f64,
    pub delta_energy: f64,
    pub delta_cross: f64,
}
pub struct Detector {
    rate: f64,
    size: usize,
    current: Vec<(f64, f64)>,
    pending: Vec<(f64, f64)>,
    current_peak: f64,
    previous_cap: f64,
    left: f64,
    pub stats: LimitStats,
}
impl Detector {
    pub fn new(rate: u32) -> Self {
        let size = (rate as f64 * 0.001).round() as usize;
        Self {
            rate: rate.into(),
            size,
            current: Vec::with_capacity(size),
            pending: Vec::with_capacity(size),
            current_peak: 0.,
            previous_cap: 0.,
            left: 0.,
            stats: LimitStats::default(),
        }
    }
    #[inline]
    pub fn push(&mut self, peak: f64, power: f64) {
        self.current_peak = self.current_peak.max(peak);
        self.current.push((peak, power));
        if self.current.len() == self.size {
            self.rotate();
        }
    }
    fn rotate(&mut self) {
        let next = 20. * self.current_peak.max(1.).log10();
        if self.pending.is_empty() {
            self.left = next;
        } else {
            self.render(next);
        }
        std::mem::swap(&mut self.current, &mut self.pending);
        self.current.clear();
        self.current_peak = 0.;
        self.previous_cap = next;
    }
    fn render(&mut self, next: f64) {
        let n = self.pending.len() as f64;
        let right = next
            .max(self.previous_cap)
            .max(self.left - 20. * n / self.rate);
        let s = &mut self.stats;
        s.max_reduction_db = s.max_reduction_db.max(self.left.max(right));
        if self.left.max(right) == 0. {
            for &(peak, power) in &self.pending {
                s.peak = s.peak.max(peak);
                s.input_energy += power;
            }
        } else {
            let slope = (right - self.left) / n;
            for (i, &(peak, power)) in self.pending.iter().enumerate() {
                let reduction = self.left + slope * i as f64;
                let g = 10f64.powf(-reduction / 20.);
                let y = peak * g;
                s.over += u64::from(y > 1. + 1e-12);
                s.peak = s.peak.max(y);
                s.reduced += u64::from(reduction > 0.1);
                s.input_energy += power;
                let d = 1. - g;
                s.delta_cross += power * d;
                s.delta_energy += power * d * d;
            }
        }
        self.left = right;
    }
    pub fn finish(mut self) -> LimitStats {
        if !self.current.is_empty() {
            self.rotate();
        }
        if !self.pending.is_empty() {
            self.render(self.previous_cap);
        }
        assert!(self.stats.peak <= 1. + 1e-12);
        self.stats
    }
}
