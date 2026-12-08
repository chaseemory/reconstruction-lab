"""Steady cookbook bell, evaluated as a bilinear-transform analog response."""
import csv
from pathlib import Path
import numpy as np
def bell(rate,freq,center,q,gain):
    ratio=np.tan(np.pi*freq/rate)/np.tan(np.pi*center/rate)
    A=10**(gain/40)
    return 20*np.log10(abs((1-ratio**2+1j*ratio*A/q)/(1-ratio**2+1j*ratio/(A*q))))
with Path(__file__).with_name('peq-placement.csv').open('w') as f:
    w=csv.writer(f);w.writerow(['center_hz','q','gain_db','probe_hz','48k_db','192k_db','difference_db'])
    for fc in (100,1000,12000,18000):
        for probe in [100,1000,8000,12000,16000,18000,20000,22000]:
            old=bell(48000,probe,fc,1,6);new=bell(192000,probe,fc,1,6)
            w.writerow([fc,1,6,probe,old,new,new-old])
