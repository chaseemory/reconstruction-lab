// Standalone adapter for the deployed two- and four-phase native loops.
type Frame = [f64; 2];
const HISTORY: usize = 4096;
const PAIRS: usize = HISTORY / 2;
#[path="../../../crates/contour-dsp/src/oversampling/neon.rs"]
mod neon;
#[unsafe(no_mangle)]
pub unsafe extern "C" fn contour_low(factor: usize, frames: usize, x: *const Frame,
                                     c: *const [f64; 3], y: *mut Frame) {
    unsafe {
        neon::process(factor, std::slice::from_raw_parts(x,HISTORY+frames),
                      std::slice::from_raw_parts(c,PAIRS),
                      std::slice::from_raw_parts_mut(y,frames*factor));
    }
}
