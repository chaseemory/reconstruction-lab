// Compiled next to symlinks to the original production module and coefficient directory.
mod oversampling;
use oversampling::Interpolator;
use std::io::{self, Read, Write};

fn main() {
    let mut bytes = Vec::new();
    io::stdin().read_to_end(&mut bytes).unwrap();
    assert_eq!(bytes.len() % 16, 0);
    let frames: Vec<[f64; 2]> = bytes.chunks_exact(16).map(|pair| {
        [f64::from_le_bytes(pair[0..8].try_into().unwrap()),
         f64::from_le_bytes(pair[8..16].try_into().unwrap())]
    }).collect();
    let mut fir = Interpolator::new(4, 32).unwrap();
    let mut out = [[0.; 2]; 128];
    let mut stream = io::BufWriter::new(io::stdout().lock());
    for block in frames.chunks(32) {
        let rendered = &mut out[..block.len()*4];
        fir.process(block, rendered);
        for frame in rendered {
            for sample in frame { stream.write_all(&sample.to_le_bytes()).unwrap(); }
        }
    }
}
