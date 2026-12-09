"""Freeze exact incoming FP64 words, including optional private post-PEQ music excerpts."""
import argparse,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from measure import stimulus,Quant,residual,psd,bands
from native import np,hashlib,getchoices
def digest(a):return hashlib.sha256(a.tobytes()).hexdigest()
def fixtures(dest,music):
    dest.mkdir(exist_ok=True,parents=True);out=[]
    def add(name,x,fs,b,mode,seeds,save):
        path=dest/(name+'.f64')
        if not path.exists():x.astype('<f8').tofile(path)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest(x)
        p=next(p for p in getchoices() if (fs,b)==(p['fs'],p['bits']))
        for seed in seeds:
            q=Quant(p['sos'],b,mode,q=40,seed=seed);y,_=q.process(x)
            out.append(dict(name=name,fs=fs,bits=b,mode=mode,seed=seed,n=len(x),input_sha=digest(x),mac_sha=digest(y),return_pcm=save))
    t=np.arange(8192,dtype=np.int64);ref=np.stack([((t*31337)%65537-32768)*2.**-16,((t*19973)%65539-32769)*2.**-16],axis=1)
    for fs in (352800,384000,705600,768000):
        for b in (24,32):
            for mode in (0,2,4):add('dyadic',ref,fs,b,mode,[104729],False)
            for name in ('multitone','silence','near-rail'):
                x=stimulus(name,262144,fs,b)
                add(f'{fs}-{name}',x,fs,b,4,[11,23,47] if name=='multitone' else [47],True)
            if fs>=705600 and music:
                i=0 if fs==705600 else 6
                x=np.load(music/f'music-{i}.npy')[:262144].copy()
                add(f'music-{i}',x,fs,b,4,[47],True)
    (dest/'plan.json').write_text(json.dumps(out))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('dest',type=Path);parser.add_argument('--music',type=Path);a=parser.parse_args()
    fixtures(a.dest,a.music)
