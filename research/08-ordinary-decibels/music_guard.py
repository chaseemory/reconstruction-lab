"""Test sensitivity of the cardinal music reference to its enclosing history."""
from filters import *
def main(manifest):
    n=262144;rows=[]
    for i,t in enumerate(json.loads(Path(manifest).read_text())):
        fs=int(t['sample_rate']);start=round(t['start']*fs)-n//2
        # Decode from stream start to an integer frame so container seek rounding
        # cannot alter the comparison. Confirm identity with published PCM hash.
        data=subprocess.check_output(['ffmpeg','-v','error','-i',t['path'],'-map','0:a:0','-af',f'atrim=start_sample={start}:end_sample={start+2*n}','-f','f64le','-'])
        x=np.frombuffer(data,'<f8').reshape(-1,2);sm=x[n//2:3*n//2]
        rows0=read('music-sources.csv')
        # Build the smaller reference from the same aligned decoded segment.
        sha=hashlib.sha256(sm.tobytes()).hexdigest()
        archived=next((r['decoded_sha256'] for r in rows0 if int(r['id'])==i),'')
        for ch in (0,1):
            a=signal.resample(sm[:,ch]*signal.windows.tukey(n,.125)*.5,16*n)[2*n:14*n]
            b=signal.resample(x[:,ch]*signal.windows.tukey(2*n,.125)*.5,32*n)[10*n:22*n]
            e=a-b
            rows.append(dict(id=i,rate=fs,channel=ch,same_source_hash=(sha==archived) if archived else 'not-yet-indexed',rms=rms(e),peak=max(abs(e))))
    save('music-boundary.csv',rows)
if __name__=='__main__':main(sys.argv[1])
