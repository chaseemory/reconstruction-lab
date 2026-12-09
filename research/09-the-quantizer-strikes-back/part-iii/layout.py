"""Generate scratch A/B fixture from the preserved Part II harness, stage into an empty directory."""
from pathlib import Path
import shutil,sys,os
def change(txt,a,b):
    assert txt.count(a)==1,a
    return txt.replace(a,b)
def main(dest,prev):
    dest.mkdir(exist_ok=True,parents=True);chapter=Path(__file__).resolve().parents[1]
    src=(chapter/'pi4/usb_pipeline.cpp').read_text()
    src=change(src,'double us[3]{},ready','double released=0,eqdone=0;double us[3]{},ready')
    src=change(src,'log[i].us[0]=(wall()-start)*1e6;ring.advance(0);','log[i].released=wall();log[i].us[0]=(log[i].released-start)*1e6;ring.advance(0);')
    a=src.index('    std::thread peq(');b=src.index('    const char* capture=',a)
    src=src[:a]+'''    bool together=std::getenv("IX_TOGETHER")!=nullptr;
    auto equalize=[&](int i){
        auto& z=slots[i%depth];double start=wall();eq_block(eq,z.samples.data(),frames);
        log[i].eqdone=wall();log[i].us[1]=(log[i].eqdone-start)*1e6;
    };
    auto quantize=[&](int i){
        auto& z=slots[i%depth];double start=wall();run(q,z.samples.data(),z.codes.data(),frames,nullptr);
        for(auto& code:z.codes){if(bits==24)code=int32_t(int64_t(code)*256);
            peak=std::max(peak,std::abs(double(code))*0x1p-31);signed_word_or|=uint32_t(code);}
        log[i].ready=wall();log[i].us[2]=(log[i].ready-start)*1e6;
    };
    std::thread peq([&]{pin(2);double c0=cpu();
        for(int i=0;i<n;i++){ring.wait(0,i+1);equalize(i);
            if(together){quantize(i);ring.advance(2);}else ring.advance(1);}
        cpu_s[1]=cpu()-c0;
    });
    std::thread quant;
    if(!together)quant=std::thread([&]{pin(3);double c0=cpu();
        for(int i=0;i<n;i++){ring.wait(1,i+1);quantize(i);ring.advance(2);}
        cpu_s[2]=cpu()-c0;
    });
'''+src[b:]
    src=change(src,'peq.join();quant.join();','peq.join();if(quant.joinable())quant.join();')
    src=change(src,'device_delay_frames\\n','device_delay_frames,fir_release_to_ready_us,peq_release_to_ready_us\\n')
    src=change(src,"<<t.delay<<'\\n'","<<t.delay<<','<<(t.ready-t.released)*1e6<<','<<(t.ready-t.eqdone)*1e6<<'\\n'")
    src=change(src,'#include "kernel.cpp"','#include "kernel.cpp"\n#include "cache.hpp"')
    src=change(src,'    std::thread fir(', '    CacheCounts cache[3];\n    std::thread fir(')
    for core,stage in [(1,0),(2,1),(3,2)]:
        src=change(src,f'pin({core});double c0=cpu();',f'pin({core});cache[{stage}].start();double c0=cpu();')
        src=change(src,f'cpu_s[{stage}]=cpu()-c0;',f'cpu_s[{stage}]=cpu()-c0;cache[{stage}].finish();')
    src=change(src,'    double s[4];stats', '''    if(const char* path=std::getenv("IX_CACHE")){
        std::ofstream perf(path);
        for(int j=0;j<3;j++)for(int k=0;k<4;k++)perf<<cache[j].values[k]<<" ";
    }
    double s[4];stats''')
    shutil.copy(Path(__file__).resolve().parent/'cache.hpp',dest/'cache.hpp')
    (dest/'layout.cpp').write_text(src)
    (dest/'kernel.cpp').write_text((chapter/'kernel.cpp').read_text().replace('max_sections = 16','max_sections = 96'))
    eq=dest/'eq';(eq/'src').mkdir(exist_ok=True,parents=True)
    source=(prev/'eq/src/lib.rs').read_text()
    source=change(source,'blocks:usize','blocks:usize, analyzer:Analyzer')
    source=change(source,'let bands=(0..12)','let count=std::env::var("IX_BANDS").unwrap().parse::<i32>().unwrap();\n let bands=(0..count)')
    source=change(source,'60.0*1.6_f64.powi(i)','freq(i,count)')
    source=change(source,'bands,fs,blocks:0','bands,fs,blocks:0,analyzer:Analyzer::new()')
    source=change(source,'if i==6 && state.blocks%8==0','if i%10==6 && state.blocks%8==0')
    source=change(source,'for (i,b) in','let count=state.bands.len() as i32;\n  for (i,b) in')
    source=change(source,'60.0*1.6_f64.powi(6)','freq(i as i32,count)')
    source=change(source,'state.blocks+=1;','state.analyzer.push(blk);state.blocks+=1;')
    source+='''
fn freq(i:i32,n:i32)->f64 {60.0*300_f64.powf(i as f64/(n-1) as f64)}
// Diagnostic spectrum workload. Decimate by selection, then apply a Hann window
// and compute a 1024-point radix-two FFT. Its bins do not enter the audio path.
struct Analyzer {samples:[f64;1024],win:[f64;1024],pos:usize,rot:[(f64,f64);512]}
impl Analyzer {
 fn new()->Self {Self{samples:[0.;1024],pos:0,
 win:std::array::from_fn(|i|0.5-0.5*(std::f64::consts::TAU*i as f64/1024.).cos()),
 rot:std::array::from_fn(|i|{let (s,c)=(-std::f64::consts::TAU*i as f64/1024.).sin_cos();(c,s)})}}
 fn push(&mut self,x:&[[f64;2]]){for s in x.iter().step_by(16){
  self.samples[self.pos]=0.5*(s[0]+s[1]);self.pos+=1;
  if self.pos==1024 {self.pos=0;let mut z=[(0.,0.);1024];
   for i in 0..1024usize{z[i.reverse_bits()>>(usize::BITS-10)]=(self.samples[i]*self.win[i],0.);}
   let mut h=1;while h<1024{for i in (0..1024).step_by(2*h){for j in 0..h{
    let (c,s)=self.rot[j*512/h];let (u,v)=z[i+j+h];let (a,b)=z[i+j];
    let (r,t)=(u*c-v*s,u*s+v*c);z[i+j]=(a+r,b+t);z[i+j+h]=(a-r,b-t);
   }}h*=2;}std::hint::black_box(z.iter().map(|(a,b)|a*a+b*b).fold(0.,f64::max));}
 }}
}
'''
    (eq/'src/lib.rs').write_text(source)
    (eq/'Cargo.toml').write_text((prev/'eq/Cargo.toml').read_text().replace('../crates/','../../crates/'))
    shutil.copy(prev/'eq/Cargo.lock',eq/'Cargo.lock')
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
