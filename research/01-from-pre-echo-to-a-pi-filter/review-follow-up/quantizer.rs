// Build with QUANTIZE_RS pointing to the production converter at the tested revision.
mod quantize { include!(env!("QUANTIZE_RS")); }
use quantize::Quantizer;
fn main() {
    println!("exact,phase,changed,total,rms_lsb");
    for exact in [true,false] {
        let mut q=Quantizer::new(24,24);
        let mut changed=[0;4];
        let mut squares=[0.;4];
        for _ in 0..100000 {
            for p in 0..4 {
                let word=if p==0 {8192.} else {8192.25};
                let out=q.sample(word/8388608.,0,exact) as f64;
                changed[p]+=usize::from(out!=word.round());
                squares[p]+=(out-word)*(out-word);
            }
        }
        for p in 0..4 {
            println!("{exact},{p},{},100000,{:.6}",changed[p],(squares[p]/100000f64).sqrt());
        }
        assert_eq!(q.sample(0.,0,exact),0);
        assert_eq!(q.sample(1.,0,exact),8388607);
        assert_eq!(q.sample(-1.,0,exact),-8388608);
        assert_eq!(q.sample(1.4,0,exact),8388607);
    }
}
