"""Check conventional 200 dB order estimates against physically fixed band edges."""
import csv,math
import numpy as np
from scipy import fft
from sweep import ROOT,prototype,spectrum,DB
from validate import ev
def check(n,beta,fp,strict):
    out=192000;l=4
    fs=24000 if strict else 48000-fp
    fc=(fp+fs)/2
    h=prototype(np.kaiser(n,beta),l,None if not strict else fc/out)
    size=1<<max(16,(16*n).bit_length());r=spectrum(h,l,size)
    p=int(fp*size/out);s=math.ceil(fs*size/out)
    ep=max(abs(r[:p+1]-1).max(),abs(ev(h,n,l,fp/out,1)))
    es=max(abs(r[s:]).max(),abs(ev(h,n,l,fs/out,0)))
    return ep,es,h
def main():
    with (ROOT/'orders_200db.csv').open('w')as f:
        w=csv.writer(f);w.writerow(['mode','pass_hz','stop_hz','brief_strict_estimate','tested_taps','beta','max_pass_db','stop_db'])
        for fp,estimate in ((20000,650),(22000,1300),(23500,5100),(23800,12800),(23900,25700)):
            for strict in (False,True):
                width=(24000-fp)*(1 if strict else 2)
                # Narrow search around the measured Kaiser bin-width constant.
                center=2*6.81*192000/width
                best=None
                for mult in np.arange(.985,1.045,.004):
                    n=8*int(np.ceil(center*mult/8))+1
                    for beta in (21.25,21.375,21.5):
                        ep,es,_=check(n,beta,fp,strict)
                        if max(ep,es)<=.995e-10:
                            best=(n,beta,ep,es);break
                    if best:break
                if best is None:raise ValueError((fp,strict))
                n,beta,ep,es=best
                w.writerow(['strict'if strict else'centered',fp,24000 if strict else 48000-fp,estimate,n,beta,DB*ep,20*np.log10(es)])
if __name__=='__main__':main()
