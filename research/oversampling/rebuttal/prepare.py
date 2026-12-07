"""Prepare a disposable sibling crate with the two kernels in one timed harness."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'phase2_convolution'
DEST = ROOT / 'review-timing-scratch'
DEST.mkdir(exist_ok=True)
(DEST/'src').mkdir(exist_ok=True)
for name in ('Cargo.toml','Cargo.lock','src/kernel.rs'):
    shutil.copy(BASE/name, DEST/name)
shutil.copy(ROOT/'opus_review/kernels/src/sd.rs',DEST/'src/sd.rs')
s=(BASE/'src/main.rs').read_text()
def replace(a,b):
    global s
    assert s.count(a)==1, a
    s=s.replace(a,b)
replace('mod kernel;', 'mod kernel;\nmod sd;')
replace('    let k = bank.k;', '''    let sd = (a[5]=="sd4").then(|| {
        assert!(l==4 && a[6]=="single" && bank.copy);
        sd::SdBank::new(&h)
    });
    let k = bank.k;''')
replace('"single" => bank.run(kind, &input, &mut out, 0..l, 0..2),', '''"single" => match &sd {
                    Some(s) => unsafe {s.slide::<4>(&input, &mut out)},
                    None => bank.run(kind, &input, &mut out, 0..l, 0..2),
                },''')
replace('let device = a[9] == "device" || intermittent;', '''let stress = a[9] == "profiles";
    let device = a[9] == "device" || intermittent || stress;''')
replace('if intermittent {\n            frames', '''if stress {
            frames / (rate / 4)
        } else if intermittent {
            frames''')
replace('                updates.push(','''                if stress {
                    let sign = if rev % 2 == 0 {1.0} else {-1.0};
                    for band in &mut next.bands {
                        band.hz *= 2f64.powf(sign * 0.2);
                        band.gain_db += sign * 2.;
                        if rev % 4 < 2 { band.id += 1000; }
                    }
                    next.trim_db = -3. + 3.*sign;
                }
                updates.push(''')
(DEST/'src/main.rs').write_text(s)
