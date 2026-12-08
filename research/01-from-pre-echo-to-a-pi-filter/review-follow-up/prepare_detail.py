"""Construct the instrumented diagnostic harness from the frozen research source."""
import re
import shutil
from pathlib import Path
import prepare

D=prepare.ROOT/'review-detail-scratch'
D.mkdir(exist_ok=True)
shutil.copytree(prepare.DEST,D,dirs_exist_ok=True,ignore=shutil.ignore_patterns('target'))
src=D/'src'
prod=prepare.ROOT.parents[1]/'crates/contourd/src'
s=(src/'main.rs').read_text()
def change(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
# The pure production DSP design functions have no dependency on the app or ALSA.
head=(prod/'headroom.rs').read_text().split('/// Calculate the preamp')[0]
(src/'headroom.rs').write_text(head)
tilt=(prod/'tilt.rs').read_text().split('#[cfg(test)]')[0]
tilt=tilt.replace('use serde::{Deserialize, Serialize};','').replace('Deserialize, ','').replace(', Serialize','').replace('#[serde(deny_unknown_fields)]','')
(src/'tilt.rs').write_text(tilt)
loud=(prod/'loudness.rs').read_text().split('pub(crate) fn selection_path')[0]
loud=loud.replace('use serde::Serialize;','').replace('#[derive(Serialize)]','').replace(', Serialize','')
loud=re.sub(r'\s*#\[serde\(serialize_with = "serialize_kind"\)\]', '', loud)
loud=loud[:loud.index('fn serialize_kind')]+loud[loud.index('pub(crate) fn is_available'):]
(src/'loudness.rs').write_text(loud)
(src/'loudness').mkdir(exist_ok=True)
shutil.copy(prod/'loudness/fits.rs',src/'loudness/fits.rs')
change('frames / (rate / 4)', 'frames / (rate / 2)')
change('band.gain_db += sign * 2.;','band.gain_db += sign * 1.5;')
# A profile-identity change uses the production warmup/crossfade. The old
# revision remains active during that interval. Check completion by the next
# edit, and give the renderer the pending update until it has applied it.
change('let update = if device && rev > last_revision {',
        """if stress && rev > last_revision {
                    assert_eq!(c.applied_revision(), last_revision as u64);
                }
                let update = if device && rev > c.applied_revision() as usize {""")
change('if update.is_some() {', 'if update.is_some() && !stress {')
change('mod sd;','mod sd;\nmod tilt;\nmod loudness;\nmod headroom;')
change('sd::SdBank::new(&h)','''{
          let mut bank=sd::SdBank::new(&h);
          if let Ok(file)=std::env::var("CONTOUR_PQ") {
              let bytes=std::fs::read(file).unwrap();
              assert_eq!(bytes.len(),bank.packed.len()*8);
              for (p,chunk) in bank.packed.iter_mut().zip(bytes.chunks_exact(8)) {
                 *p=f64::from_le_bytes(chunk.try_into().unwrap());
              }
          }
          bank
        }''')
change('next.trim_db = -3. + 3.*sign;', '''next.trim_db = -3. + 3.*sign;
                    let (_,shelves)=tilt::design(rate as u32,sign,tilt::Limits::default());
                    for (i,shelf) in shelves.into_iter().enumerate() {
                        next.bands.push(BandSpec { id:2000+i as u64, kind:FilterKind::Shelf(shelf.kind),
                             channels:BandChannels::Linked, hz:shelf.hz, q:std::f64::consts::FRAC_1_SQRT_2,
                             gain_db:shelf.gain_db });
                    }
                    loudness::curve(rate as u32,if sign>0. {-12.} else {-24.}).unwrap().append(&mut next.bands);''')
change('.with_headroom_transitions(),','.with_identity(if stress && rev % 4 < 2 {2} else {0}).with_headroom_transitions(),')
change('StreamStart::Immediate,\n                128,','StreamStart::Immediate,\n                160,')
change('                    count += 1;', '                    count += 1;\n                    let wb=Instant::now();let wc=cpu_time();')
change('done.send(dst).unwrap();','done.send((dst,wb,Instant::now(),cpu_time()-wc)).unwrap();')
change('        for n in 0..blocks + warm {','''        let mut slow=Vec::new();
        for n in 0..blocks + warm {''')
change('            let begin = Instant::now();','            let begin = Instant::now(); let c0=cpu_time();')
change('            if parallel {\n                send.send','            let prepared=Instant::now();\n            if parallel {\n                send.send')
change('            if parallel {\n                let dst = ready.recv().unwrap();','''            let own=Instant::now();
            let mut helper=None;
            if parallel {
                let (dst,wb,we,wcpu) = ready.recv().unwrap();
                helper=Some((wb,we,Instant::now(),wcpu));''')
change('            if n >= warm {\n                times.push','''            if n >= warm {
                let us=|a:Instant,b:Instant| b.duration_since(a).as_secs_f64()*1e6;
                let work=us(begin,finish);
                if work>600. || block<10 {
                    let (lag,ww,after,wcpu)=helper.map_or((0.,0.,0.,0.),|(wb,we,got,cpu)|
                       (us(prepared,wb),us(wb,we),us(we,got),cpu*1e6));
                    slow.push((block,work,us(begin,prepared),us(prepared,own),us(own,finish),lag,ww,after,wcpu,(cpu_time()-c0)*1e6));
                }
                times.push''')
change('        drop(send);','''        if let Ok(dest)=std::env::var("CONTOUR_STAGE") {
            use std::io::Write;
            let mut f=std::io::BufWriter::new(std::fs::File::create(dest).unwrap());
            writeln!(f,"block,work_us,history_input_peq_us,send_and_main_fir_us,after_main_fir_us,helper_dispatch_us,helper_wall_us,helper_finish_to_receive_us,helper_cpu_us,main_cpu_us").unwrap();
            for (i,w,p,m,a,l,ww,post,wc,mc) in slow{
                writeln!(f,"{i},{w:.3},{p:.3},{m:.3},{a:.3},{l:.3},{ww:.3},{post:.3},{wc:.3},{mc:.3}").unwrap();
            }
        }
        drop(send);''')
(src/'main.rs').write_text(s)
(src/'bin').mkdir(exist_ok=True)
shutil.copy(prepare.ROOT/'review-follow-up/history.rs',src/'bin/history.rs')

# Stream driver uses the same review code with the validated packed triple.
stream=(prepare.ROOT/'independent-review/kernels/src/main.rs').read_text()
stream=stream.replace('mod kernel;','#[path="../kernel.rs"] mod kernel;').replace('mod sd;','#[path="../sd.rs"] mod sd;')
stream=stream.replace('K::Sd(sd::SdBank::new(&h))','{ let mut sd=sd::SdBank::new(&h); let bytes=std::fs::read(std::env::var("CONTOUR_PQ").unwrap()).unwrap(); assert_eq!(bytes.len(),sd.packed.len()*8); for (item,chunk) in sd.packed.iter_mut().zip(bytes.chunks_exact(8)) {*item=f64::from_le_bytes(chunk.try_into().unwrap());} K::Sd(sd) }')
(src/'bin/packed-stream.rs').write_text(stream)
