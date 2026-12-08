"""Count instructions and cycles in the same standalone kernel benchmark driver."""
import csv
from pi_run import D, ROOT, run

def main():
    binary=ROOT/'independent-review/kernels/target/release/review-kernels'
    h=ROOT/'filter-design/coefficients/L4-N16385-B36.f64'
    loops=700
    with (D/'pi-kernel-counters.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['kernel','timed_and_warm_blocks','cycles_u','instructions_u','cycles_per_block','instructions_per_block'])
        for kernel in ('s4','sd4','sd4','s4'):
            out,err,_=run(['taskset','-c','2','perf','stat','-x,','-e','cycles:u,instructions:u',
                           binary,'time',h,4,kernel,32,loops])
            counts={a[2]:int(a[0]) for line in err.splitlines() if len(a:=line.split(','))>=3 and a[2] in ('cycles:u','instructions:u')}
            blocks=7*loops
            cycles,ins=counts['cycles:u'],counts['instructions:u']
            w.writerow([kernel,blocks,cycles,ins,cycles/blocks,ins/blocks])
if __name__=='__main__':main()

if __name__=='__main__':
    import hashlib,json,platform,shutil,socket,subprocess
    from pathlib import Path
    with socket.create_connection(('127.0.0.1',6600),2) as conn:
        conn.recv(256); conn.sendall(b'status\nclose\n')
        mpd=[line.strip() for line in conn.makefile().readlines() if line.startswith(('state:', 'playlistlength:'))]
    settings={str(p):p.read_text().strip() for p in Path('/proc/asound').glob('card*/pcm*p/sub*/hw_params')}
    binaries=[ROOT/'review-detail-scratch/target/release/interp-lab',ROOT/'review-timing-scratch/target/release/interp-lab',
              ROOT/'independent-review/kernels/target/release/review-kernels']
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in binaries}
    (D/'pi-run-context.json').write_text(json.dumps(dict(os=platform.platform(),mpd=mpd,pcm=settings,
        firmware_tool=shutil.which('vcgencmd'),rustc=subprocess.check_output(['rustc','-Vv'],text=True),
        flags='-C target-cpu=cortex-a72',native_sha256=hashes),indent=2)+'\n')
