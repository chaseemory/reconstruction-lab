import csv,subprocess,tempfile
from pathlib import Path
import numpy as np
from scipy import fft
R=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as scratch,(R/'output_format.csv').open('w')as out:
    wr=csv.writer(out);wr.writerow(['bits','tone_peak','fft_n','rms_dbfs_peak_ref','max_bin_amplitude_dbfs','max_bin','mean_error','lag1_correlation'])
    for bits in (24,32):
        for amp in (.5,1e-5,1e-9):
            file=Path(scratch)/'error.f64'
            subprocess.run([R/'target/release/quantize',str(bits),str(amp),file],check=True)
            e=np.fromfile(file,'<f8');s=abs(fft.rfft(e))/len(e);s[1:-1]*=2
            wr.writerow([bits,amp,len(e),20*np.log10(np.sqrt(np.mean(e*e))),
                         20*np.log10(max(s)),np.argmax(s),np.mean(e),np.corrcoef(e[1:],e[:-1])[0,1]])
