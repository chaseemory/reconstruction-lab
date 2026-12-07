mod kernel;
use contour_dsp::{
    BandChannels, BandSpec, FilterKind, LiveRenderChain, Profile, StreamConfig, StreamStart,
};
use kernel::{Bank, Frame};
use std::{
    hint::black_box,
    sync::{Arc, mpsc::sync_channel},
    time::{Duration, Instant},
};

#[cfg(target_os = "linux")]
fn pin(cpu: usize) {
    unsafe {
        let mut set: libc::cpu_set_t = std::mem::zeroed();
        libc::CPU_SET(cpu, &mut set);
        assert_eq!(
            libc::sched_setaffinity(0, std::mem::size_of_val(&set), &set),
            0
        );
    }
}
#[cfg(not(target_os = "linux"))]
fn pin(_: usize) {}
#[cfg(target_os = "linux")]
fn monotonic_ns() -> u64 {
    unsafe {
        let mut ts = std::mem::zeroed();
        assert_eq!(libc::clock_gettime(libc::CLOCK_MONOTONIC, &mut ts), 0);
        ts.tv_sec as u64 * 1_000_000_000 + ts.tv_nsec as u64
    }
}
#[cfg(target_os = "linux")]
fn sleep_until_ns(ns: u64) {
    let ts = libc::timespec {
        tv_sec: (ns / 1_000_000_000) as _,
        tv_nsec: (ns % 1_000_000_000) as _,
    };
    loop {
        let rc = unsafe {
            libc::clock_nanosleep(
                libc::CLOCK_MONOTONIC,
                libc::TIMER_ABSTIME,
                &ts,
                std::ptr::null_mut(),
            )
        };
        if rc != libc::EINTR {
            assert_eq!(rc, 0);
            break;
        }
    }
}
fn cpu_time() -> f64 {
    unsafe {
        let mut t = std::mem::zeroed();
        assert_eq!(
            libc::clock_gettime(libc::CLOCK_THREAD_CPUTIME_ID, &mut t),
            0
        );
        t.tv_sec as f64 + t.tv_nsec as f64 * 1e-9
    }
}
#[path = "../../../../crates/contourd/src/quantize.rs"]
mod quantize;

fn main() {
    let a: Vec<_> = std::env::args().collect();
    assert!(
        a.len() >= 10,
        "coefficients factor input_hz input_block kernel single|time|phase|channel blocks bands pace [dump]"
    );
    let h: Vec<_> = std::fs::read(&a[1])
        .unwrap()
        .chunks_exact(8)
        .map(|v| f64::from_le_bytes(v.try_into().unwrap()))
        .collect();
    let l = a[2].parse().unwrap();
    let rate: usize = a[3].parse().unwrap();
    let b: usize = a[4].parse().unwrap();
    let bank = Bank::new(&h, l);
    let k = bank.k;
    let mode = a[6].as_str();
    let parallel = mode != "single";
    assert!(matches!(mode, "single" | "time" | "phase" | "channel"));
    let blocks: usize = a[7].parse().unwrap();
    let bands: usize = a[8].parse().unwrap();
    let intermittent = a[9] == "gestures";
    let device = a[9] == "device" || intermittent;
    let revision_at = |block: usize| {
        let frames = block * b;
        if intermittent {
            frames / (30 * rate) * 240 + (frames % (30 * rate) * 120 / rate).min(240)
        } else {
            frames * 120 / rate
        }
    };
    let paced = a[9] == "1" || device;
    let hw_period = (rate * l / 500).max(128);
    let mut updates = Vec::new();
    let split = b / 2;
    let kind = &a[5];
    let mut chain = if bands == 0 {
        None
    } else {
        let profile = Profile {
            bands: (0..bands)
                .map(|i| BandSpec {
                    id: i as u64 + 1,
                    kind: FilterKind::Bell,
                    channels: BandChannels::Linked,
                    hz: 60. * 200f64.powf(i as f64 / (bands - 1).max(1) as f64),
                    q: 0.9,
                    gain_db: if i % 2 == 0 { 2. } else { -2. },
                })
                .collect(),
            ..Profile::default()
        };
        let cfg = StreamConfig {
            generation: 1,
            sample_rate: rate as u32,
            max_block_frames: b,
        };
        if device {
            let count = revision_at(blocks + 64) + 1;
            for rev in 1..=count {
                let mut next = profile.clone();
                let theta = (rev as f64) * std::f64::consts::TAU / 240.;
                let idx = (bands / 2).min(bands - 1);
                next.bands[idx].hz *= 2f64.powf(theta.sin() * 0.5);
                next.bands[idx].gain_db += 2. * theta.sin();
                updates.push(
                    next.prepare(cfg, rev as u64)
                        .unwrap()
                        .with_headroom_transitions(),
                );
            }
        }
        Some(
            LiveRenderChain::new(
                &profile.prepare(cfg, 0).unwrap(),
                StreamStart::Immediate,
                128,
            )
            .unwrap(),
        )
    };
    let mut quant = quantize::Quantizer::new(24, 24);
    let mut input = Arc::new(vec![[0.; 2]; k + b]);
    let mut out = vec![[0.; 2]; b * l];
    let (send, recv) = sync_channel::<Arc<Vec<Frame>>>(1);
    let (done, ready) = sync_channel(1);
    let (recycle, store) = sync_channel(1);
    let mut times = Vec::with_capacity(blocks);
    let mut walltimes = Vec::with_capacity(blocks);
    let mut checksum = 0.;
    let mut rng = 731u32;
    pin(2);
    std::thread::scope(|scope| {
        let bank = &bank;
        let worker = if parallel {
            Some(scope.spawn(move || {
                pin(1);
                let mut startcpu = cpu_time();
                let mut count = 0;
                let mut dst = vec![[0.; 2]; b * l];
                while let Ok(src) = recv.recv() {
                    if count == 64 {
                        startcpu = cpu_time();
                    }
                    count += 1;
                    match mode {
                        "time" => bank.run(kind, &src[split..], &mut dst[split * l..], 0..l, 0..2),
                        "channel" => bank.run(kind, &src, &mut dst, 0..l, 1..2),
                        _ => bank.run(
                            kind,
                            &src,
                            &mut dst,
                            l / 2 + usize::from(l == 4 && bank.copy)..l,
                            0..2,
                        ),
                    }
                    drop(src);
                    done.send(dst).unwrap();
                    dst = store.recv().unwrap();
                }
                cpu_time() - startcpu
            }))
        } else {
            None
        };
        let mut host_start = 0.;
        let mut start = Instant::now();
        let period = Duration::from_secs_f64(b as f64 / rate as f64);
        #[cfg(target_os = "linux")]
        let absolute = std::env::var_os("CONTOUR_LAB_ABSOLUTE").is_some();
        #[cfg(target_os = "linux")]
        let mut origin = 0;
        let warm = 64;
        let mut worst_check = 0f64;
        let mut last_revision = 0;
        let mut queue_misses = 0;
        let mut full_queue_misses = 0;
        let mut min_queue_us = f64::INFINITY;
        let mut max_lag_us = 0.0f64;
        let mut trace = Vec::with_capacity(blocks);
        for n in 0..blocks + warm {
            if n == warm {
                host_start = cpu_time();
                start = Instant::now();
                #[cfg(target_os = "linux")]
                {
                    origin = monotonic_ns();
                }
            }
            let block = n.saturating_sub(warm);
            let consumed = ((block + 1) * b * l).div_ceil(hw_period) * hw_period;
            let release = if device {
                start + Duration::from_secs_f64(consumed as f64 / (rate * l) as f64)
            } else {
                start + period * (block as u32)
            };

            if paced && n >= warm {
                let wait = release.saturating_duration_since(Instant::now());
                if !wait.is_zero() {
                    #[cfg(target_os = "linux")]
                    if absolute {
                        sleep_until_ns(origin + (release - start).as_nanos() as u64);
                    } else {
                        std::thread::sleep(wait);
                    }
                    #[cfg(not(target_os = "linux"))]
                    std::thread::sleep(wait);
                }
            }
            let begin = Instant::now();
            let x = Arc::get_mut(&mut input).unwrap();
            // Compact the previous history once per callback. No extra block of lookahead.
            x.copy_within(b..k + b, 0);
            for s in &mut x[k..] {
                for ch in s {
                    rng ^= rng << 13;
                    rng ^= rng >> 17;
                    rng ^= rng << 5;
                    *ch = f64::from(rng) / 4294967296. - 0.5;
                }
            }
            if let Some(c) = &mut chain {
                let rev = revision_at(n);
                let update = if device && rev > last_revision {
                    Some(&updates[rev - 1])
                } else {
                    None
                };
                c.process_block(1, &mut x[k..], update).unwrap();
                if update.is_some() {
                    assert_eq!(c.applied_revision(), rev as u64);
                }
                last_revision = rev;
            }
            if parallel {
                send.send(input.clone()).unwrap();
            }
            match mode {
                "single" => bank.run(kind, &input, &mut out, 0..l, 0..2),
                "time" => bank.run(kind, &input, &mut out[..split * l], 0..l, 0..2),
                "channel" => bank.run(kind, &input, &mut out, 0..l, 0..1),
                _ => bank.run(
                    kind,
                    &input,
                    &mut out,
                    0..l / 2 + usize::from(l == 4 && bank.copy),
                    0..2,
                ),
            }
            if parallel {
                let dst = ready.recv().unwrap();
                match mode {
                    "time" => out[split * l..].copy_from_slice(&dst[split * l..]),
                    "channel" => {
                        for (x, y) in out.iter_mut().zip(&dst) {
                            x[1] = y[1];
                        }
                    }
                    _ => {
                        for (i, x) in out.iter_mut().enumerate() {
                            if i % l >= l / 2 + usize::from(l == 4 && bank.copy) {
                                *x = dst[i];
                            }
                        }
                    }
                }
                recycle.send(dst).unwrap();
            }
            if bands > 0 {
                for s in &out {
                    for (ch, &v) in s.iter().enumerate() {
                        black_box(quant.sample(v, ch, false));
                    }
                }
            }
            checksum += black_box(&out)[n % (b * l)][n % 2];
            let finish = Instant::now();
            if n >= warm {
                times.push((finish - begin).as_secs_f64() * 1e6);
                if device {
                    let output_hz = (rate * l) as f64;
                    let lag = (finish - start).as_secs_f64() * 1e6
                        - 1e6 * (block * b * l) as f64 / output_hz;
                    let left = 1e6 * (2 * hw_period) as f64 / output_hz - lag;
                    let full = 1e6 * (rate * l / 50) as f64 / output_hz - lag;
                    queue_misses += usize::from(left < 0.);
                    full_queue_misses += usize::from(full < 0.);
                    min_queue_us = min_queue_us.min(left);
                    max_lag_us = max_lag_us.max(lag);
                    trace.push((
                        finish.duration_since(release).as_nanos() as u64,
                        (finish - begin).as_nanos() as u64,
                    ));
                }
                walltimes.push(if paced {
                    (finish - release).as_secs_f64() * 1e6
                } else {
                    *times.last().unwrap()
                });
            }
            if n == warm - 1 {
                let mut reference = vec![[0.; 2]; b * l];
                bank.run("scalar", &input, &mut reference, 0..l, 0..2);
                for (x, r) in out.iter().flatten().zip(reference.iter().flatten()) {
                    worst_check = worst_check.max((x - r).abs());
                }
                assert!(worst_check < 2e-12 && checksum.is_finite(), "{worst_check}");
                if let Some(name) = a.get(10) {
                    for (s, data) in [("input", input.as_slice()), ("output", out.as_slice())] {
                        let bytes: Vec<_> = data
                            .iter()
                            .flatten()
                            .flat_map(|v| v.to_le_bytes())
                            .collect();
                        std::fs::write(format!("{name}.{s}"), bytes).unwrap();
                    }
                }
            }
        }
        let host_cpu = cpu_time() - host_start;
        if device {
            eprintln!(
                "queue,{hw_period},{queue_misses},{full_queue_misses},{min_queue_us:.4},{max_lag_us:.4}"
            );
            if let Ok(name) = std::env::var("CONTOUR_LAB_TRACE") {
                use std::io::Write;
                let mut f = std::io::BufWriter::new(std::fs::File::create(name).unwrap());
                for (response, work) in trace {
                    writeln!(f, "{response},{work}").unwrap();
                }
            }
        }
        drop(send);
        let other = worker.map_or(0., |w| w.join().unwrap());
        let audio = blocks as f64 * b as f64 / rate as f64;
        times.sort_by(f64::total_cmp);
        walltimes.sort_by(f64::total_cmp);
        let p = |t: &Vec<f64>, v: f64| t[((t.len() - 1) as f64 * v).round() as usize];
        let budget = 1e6 * b as f64 / rate as f64;
        println!(
            "{},{l},{rate},{b},{kind},{mode},{blocks},{bands},{paced},{:.4},{:.4},{:.4},{:.4},{:.4},{:.4},{:.4},{},{:.6},{:.6},{:.12},{:.3e}",
            h.len(),
            budget,
            p(&times, 0.5),
            p(&times, 0.99),
            p(&times, 0.999),
            p(&times, 1.),
            p(&walltimes, 0.999),
            p(&walltimes, 1.),
            walltimes.iter().filter(|&&t| t > budget).count(),
            host_cpu / audio,
            other / audio,
            checksum,
            worst_check
        );
    });
}
