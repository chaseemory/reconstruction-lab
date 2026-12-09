from runtime3 import *
from pathlib import Path
import hashlib,shutil
def main(out,inputs):
    init_large();out.mkdir(parents=True,exist_ok=True);cases=[];bench=[]
    for name,fs,b,s in candidates():
        if name=='shelf36':
            np.savetxt(out/f'{name}-{fs}-{b}.txt',s.reshape(-1),fmt='%.17g')
            continue
        if name not in ('deep','lowgain','shelf18','bounded18n32','bounded18n48','free18n32','free18n48') or not len(s):continue
        bank=f'{name}-{fs}-{b}';np.savetxt(out/(bank+'.txt'),s.reshape(-1),fmt='%.17g')
        bench.append(dict(bank=bank,fs=fs,bits=b,order=int(sum(1+(r[1]!=0 or r[3]!=0) for r in s))))
        for f in ['dyadic',f'{fs}-multitone',f'{fs}-near-rail',f'{fs}-silence']+(['music-0' if fs==705600 else 'music-6'] if fs>=700000 else []):
            src=inputs/(f+'.f64');x=np.fromfile(src,'<f8').reshape(-1,2)
            y=Quant(s,b,4,40,12391).process(x)[0]
            cases.append(dict(bank=bank,fs=fs,bits=b,input=f,input_sha=hashlib.sha256(x.tobytes()).hexdigest(),
                        mac_sha=hashlib.sha256(y.astype('<i4').tobytes()).hexdigest()))
    (out/'cases.json').write_text(json.dumps(cases,indent=2));(out/'bench-plan.json').write_text(json.dumps(bench,indent=2))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
