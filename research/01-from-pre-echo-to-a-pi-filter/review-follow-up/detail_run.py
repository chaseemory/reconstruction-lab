import csv,json,os,subprocess
from pi_run import D,ROOT,COEFF,run,header
from coissue import measure
def main():
    exe=ROOT/'review-detail-scratch/target/release/interp-lab'
    h=COEFF/'L4-N16385-B36.f64'
    measure()
    out,_,_=run(['taskset','-c','2',exe.with_name('history'),h])
    (D/'pi-history.csv').write_text('blocks_between_compactions,us_per_block,checksum\n'+out+'\n')
    with (D/'pi-detail.csv').open('w',buffering=1)as f,(D/'pi-detail-environment.jsonl').open('w',buffering=1) as g:
        w=csv.writer(f);w.writerow(['case',*header,'period','late4','late20','min4_us','queue_us'])
        for case,kind,mode,pace,blocks in [
                ('direct-packed','sd4','single','gestures',450000),
                ('full-profile-sd','sd4','single','profiles',45000),
                ('full-profile-s4','s4','single','profiles',45000),
                ('dual-stages','s4','time','gestures',180000)]:
            env=dict(os.environ,CONTOUR_LAB_ABSOLUTE='1',CONTOUR_STAGE=str(D/(case+'-stages.csv')),
                     CONTOUR_LAB_TRACE=str(D/(case+'-blocks.tmp')))
            if kind=='sd4':env['CONTOUR_PQ']=str(D/'coefficients/L4-N16385-B36.pq2')
            # Reproduce the historical helper workload at the original beta.
            coef=COEFF/'L4-N16385-B35.f64' if case=='dual-stages' else h
            out,err,samples=run([exe,coef,4,48000,32,kind,mode,blocks,128,pace],env)
            w.writerow([case,*out.split(','),*err.split(',')[1:]])
            for sample in samples:g.write(json.dumps([case,*sample])+'\n')
            subprocess.run(['gzip','-f',D/(case+'-blocks.tmp')],check=True)
    with (D/'pi-low-rates.csv').open('w',buffering=1)as f:
        w=csv.writer(f);w.writerow([*header,'period','late4','late20','min4_us','queue_us'])
        for rate,n in [(44100,8193),(48000,16385),(48000,8193),(44100,16385)]:
            out,err,_=run([exe,D/f'coefficients/L2-N{n}-B36.f64',2,rate,64,'s4','single',6000,128,'device'],
                dict(os.environ,CONTOUR_LAB_ABSOLUTE='1'))
            w.writerow([*out.split(','),*err.split(',')[1:]])
    import hashlib
    with (D/'pi-cross.sha256').open('w')as log:
        for kind in ('s4','sd4'):
            dest=D/(kind+'.raw')
            run([exe.with_name('packed-stream'),'stream',h,4,kind,D/'cross-input.f64','7,1,32,13,2,31,5',dest],
                dict(os.environ,CONTOUR_PQ=str(D/'coefficients/L4-N16385-B36.pq2')))
            log.write(kind+' '+hashlib.sha256(dest.read_bytes()).hexdigest()+'\n')
if __name__=='__main__':main()
