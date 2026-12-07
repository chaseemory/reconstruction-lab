#![allow(dead_code)]
mod envelope;
mod full;
#[path = "../../../../../crates/contourd/src/headroom.rs"]
mod headroom;
mod loudness;
use contour_dsp::{
    BandChannels, BandSpec, FilterKind, Profile, RenderChain, StreamConfig, StreamStart,
};
use std::io::{self, Read, Write};
const BLOCK: usize = 4096;
fn profile(name: &str, rate: u32) -> (RenderChain, f64) {
    let bands: &[(f64, f64, f64)] = match name {
        "flat" => &[],
        "mild_cut" => &[(250., 1., -2.)],
        "tonal" => &[(60., 8., 6.)],
        "corrective" | "corrective_eq" => &[
            (20., 0.5, -6.7),
            (390., 1.9, 2.5),
            (700., 2.3, 1.),
            (1500., 1.7, -0.9),
            (3600., 4., -2.5),
            (7800., 4.2, -3.),
            (12000., 5., -5.),
        ],
        _ => panic!("unknown profile"),
    };
    let mut p = Profile::default();
    for (i, &(hz, q, gain_db)) in bands.iter().enumerate() {
        p.bands.push(BandSpec {
            id: i as u64 + 1,
            kind: FilterKind::Bell,
            channels: BandChannels::Linked,
            hz,
            q,
            gain_db,
        });
    }
    if name == "corrective" {
        loudness::curve(rate, -23.).unwrap().append(&mut p.bands);
    }
    let (auto, _) = headroom::Analysis::default().levels(&p.bands, 0., rate);
    p.preamp_db = if name.starts_with("corrective") {
        auto.min(-3.)
    } else {
        auto
    };
    let prepared = p
        .prepare(
            StreamConfig {
                generation: 1,
                sample_rate: rate,
                max_block_frames: BLOCK,
            },
            0,
        )
        .unwrap()
        .with_headroom_transitions();
    (
        RenderChain::new(&prepared, StreamStart::Immediate).unwrap(),
        p.preamp_db,
    )
}
fn main() {
    let a: Vec<_> = std::env::args().collect();
    let rate = a[2].parse().unwrap();
    if a[1] == "full" || a[1] == "full2" {
        full::run(rate, &a[3], if a[1] == "full" { 4 } else { 2 });
        return;
    }
    let (mut chain, preamp) = profile(&a[1], rate);
    eprintln!("{preamp}");
    let mut input = Vec::new();
    io::stdin().read_to_end(&mut input).unwrap();
    assert_eq!(input.len() % 16, 0);
    let mut frames = vec![[0.; 2]; BLOCK];
    let mut out = io::BufWriter::new(io::stdout().lock());
    for buf in input.chunks_mut(BLOCK * 16) {
        let span = &mut frames[..buf.len() / 16];
        for (frame, pcm) in span.iter_mut().zip(buf.chunks_exact(16)) {
            *frame = [
                f64::from_le_bytes(pcm[..8].try_into().unwrap()),
                f64::from_le_bytes(pcm[8..].try_into().unwrap()),
            ];
        }
        chain.process_block(1, span, None).unwrap();
        for (frame, pcm) in span.iter().zip(buf.chunks_exact_mut(16)) {
            pcm[..8].copy_from_slice(&frame[0].to_le_bytes());
            pcm[8..].copy_from_slice(&frame[1].to_le_bytes());
        }
        out.write_all(buf).unwrap();
    }
}
