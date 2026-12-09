"""Portable scalar reference. Python 3.13+, binary64, round-to-nearest-even, explicit FMA."""
import json, math, struct, hashlib
from pathlib import Path
MASK=(1<<64)-1
STEP=0x9e3779b97f4a7c15
class Quantizer:
    def __init__(self, profile, source_hz, fs, bits, seed=11, frame=0):
        if fs!=16*source_hz or source_hz not in (44100,48000) or bits not in (24,32):
            raise ValueError("this package supports only 44.1/48 kHz input at 16× and signed 24/32-bit output")
        rows=json.loads(Path(__file__).with_name('banks.json').read_text())['configurations']
        row,=[r for r in rows if (r['profile'],r['output_hz'],r['bits'])==(profile,fs,bits)]
        self.h=[tuple(map(float.fromhex,h)) for h in row['packed_hex']]
        assert hashlib.sha256(b''.join(struct.pack('<4d',*h) for h in self.h)).hexdigest()==row['packed_sha256']
        self.scale=1<<(bits-1)
        self.rng=[(v+2*frame*STEP)&MASK for v in (seed,seed^0xd1b54a32d192ed03)]
        self.state=[[[0.,0.] for _ in self.h] for _ in range(2)]
    def draw(self,ch):
        z=self.rng[ch]=(self.rng[ch]+STEP)&MASK
        z=((z^(z>>30))*0xbf58476d1ce4e5b9)&MASK
        z=((z^(z>>27))*0x94d049bb133111eb)&MASK
        return (z^(z>>31))>>32
    def clear(self,ch):
        for s in self.state[ch]:s[:]=[0.,0.]
    def sample(self,x,ch):
        d=(self.draw(ch)-self.draw(ch))*2.**-32
        if not math.isfinite(x):
            self.clear(ch);return 0
        base=round(x*self.scale) if abs(x)<=1 else 0
        frac=x*self.scale-base if abs(x)<=1 else 0.
        # sum() can use extended partials in modern Python. Match ordered FP64 additions.
        fb=0.
        for s in self.state[ch]:fb+=s[0]
        u=frac+fb;offset=math.floor((u+d)+.5);code=base+offset
        if abs(x)>1 or not -self.scale<=code<self.scale:
            self.clear(ch);return -self.scale if (x if abs(x)>1 else code)<0 else self.scale-1
        w=offset-u
        for (b,c,a,e),s in zip(self.h,self.state[ch]):
            before=s[0]
            s[0]=math.fma(b,w,math.fma(-a,before,s[1]))
            s[1]=math.fma(c,w,-e*before)
            w+=before
        return code
