"""Additional continuous stereo history and paced scheduling runs."""
from hardware import *
def stream():
    host=sys.argv[1];profiles=json.loads((D/'profiles.json').read_text());env=dict(os.environ,MINCOST_STREAM='1')
    followup=len(sys.argv)>2 and sys.argv[2]=='guarded'
    suffix='-guarded-stream.csv' if followup else '-stream.csv'
    cases=[('minimum',48000,16,60),('general',48000,16,30),('wide',48000,16,30),('minimum',44100,16,15),('minimum',48000,8,15),('minimum',48000,4,15)]
    if followup:cases=[('guarded',48000,16,60)]
    with (D/(host+suffix)).open('w',buffering=1) as out:
        out.write('profile,k,factor,block,workers,rate,blocks,paced,wall_per_audio,cpu_per_audio,p50_us,p99_us,max_us,late,checksum\n')
        for name,rate,f,seconds in cases:
            k=profiles[name];block=128 if f>=8 else 32
            cmd=[D/'bench',f,k,block,1,rate,round(seconds*rate/block),1,D/f'{k}-{f}.lanes']
            out.write(name+','+subprocess.check_output(list(map(str,cmd)),text=True,env=env))
if __name__=='__main__':stream()
