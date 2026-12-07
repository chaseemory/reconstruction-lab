"""Short interleaved same-binary controls and screen for the one-worker ceiling."""
import csv,os
from pi_run import ROOT,D,header,run

def main():
    b=ROOT/'review-tile-scratch/target/release/interp-lab'
    with (D/'pi-tile-controls.csv').open('w',buffering=1) as f:
        w=csv.writer(f);w.writerow(['case',*header,'period','late4','late20','min4_us','queue_us'])
        for case,kind,n,rate,blocks in [
            ('paired-A1','s4',16385,48000,22500),('paired-B1','sd4',16385,48000,22500),
            ('paired-B2','sd4',16385,48000,22500),('paired-A2','s4',16385,48000,22500),
            ('other-4x','sd4',16385,44100,6000),('long-screen','sd4',32769,48000,45000)]:
            env=dict(os.environ,CONTOUR_LAB_ABSOLUTE='1')
            if n==16385:
                env['CONTOUR_PQ']=str(D/'coefficients/L4-N16385-B36.pq2')
                h=ROOT/'phase1_filter_design/coefficients/L4-N16385-B36.f64'
            else:
                # This is a timing screen. Use the already-enclosed ordinary rounded-tap pack.
                h=D/'coefficients/L4-N32769-B36.f64'
            out,err,_=run([b,h,4,rate,32,kind,'single',blocks,128,'gestures'],env)
            w.writerow([case,*out.split(','),*err.split(',')[1:]])
    import hashlib,json,socket
    with socket.create_connection(('127.0.0.1',6600),2) as conn:
        conn.recv(256); conn.sendall(b'status\nclose\n')
        state=[line.strip() for line in conn.makefile().readlines() if line.startswith(('state:', 'playlistlength:'))]
    (D/'pi-tile-context.json').write_text(json.dumps(dict(mpd=state,
        binary_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (b,b.with_name('packed-stream'))}),indent=2)+'\n')
if __name__=='__main__':main()
