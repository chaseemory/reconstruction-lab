#[path="../kernel.rs"]
mod kernel;
use kernel::Bank;
use std::{hint::black_box,time::Instant};
fn main() {
    let a:Vec<_>=std::env::args().collect();
    let data=std::fs::read(&a[1]).unwrap();
    let h:Vec<_>=data.chunks_exact(8).map(|v|f64::from_le_bytes(v.try_into().unwrap())).collect();
    let bank=Bank::new(&h,4);
    let mut reference=None;
    for r in [1,16,16,1,1,16] {
        let b=32;
        let mut x=vec![[0.;2];bank.k+r*b];
        let mut pos=bank.k;
        let mut y=[[0.;2];128];
        let mut checksum=0.;
        let mut start=Instant::now();
        for n in 0..1800 {
            if n==300 {start=Instant::now();}
            if pos==x.len() {x.copy_within(pos-bank.k..pos,0);pos=bank.k;}
            for (j,v) in x[pos..pos+b].iter_mut().enumerate() {
                let s=((n*b+j)%147) as f64/147.;*v=[s,1.-s];
            }
            bank.run("s4",&x[pos-bank.k..pos+b],&mut y,0..4,0..2);
            checksum+=black_box(&y)[n%128][n%2];pos+=b;
        }
        let elapsed=start.elapsed().as_secs_f64()*1e6/1500.;
        assert_eq!(*reference.get_or_insert(checksum),checksum);
        println!("{r},{elapsed:.4},{checksum:.12}");
    }
}
