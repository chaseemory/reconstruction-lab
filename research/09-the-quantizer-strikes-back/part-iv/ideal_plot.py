"""The unlimited-order normalized spectrum and the nearby finite-order engineering solution."""
from shared import *
from bounds import relaxed
from optimize import objective_weight
from finalist import banks_for
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def main():
    fs=768000;f,mu=grid(fs,[1024]*8);banks=banks_for(fs,32)
    cap=np.full_like(f,10**1.8)
    fig,axes=plt.subplots(1,2,figsize=(10.4,4.1),layout='constrained')
    for ax,(family,label,target) in zip(axes,[('ensemble','ensemble420',-420),('reach','reach400R',-400)]):
        w=objective_weight(family,f,mu,fs)
        p=relaxed(f,mu,w,protection(f,family),10**((target+20*32*np.log10(2))/10),cap)
        ax.plot(f/1000,db(p),color='#835d98',label='Log-integral relaxation')
        ax.plot(f/1000,db(np.maximum(effective(banks[label],f,fs),1e-80)),color='#006c65',label='Realized stored SOS')
        ax.set(xlim=(10,120),ylim=(-245,25),title=f'{label} · 768 kHz',xlabel='Frequency (kHz)',ylabel='NTF gain (dB)')
        ax.grid(alpha=.2);ax.legend(fontsize=8)
    fig.savefig(HERE/'ideal.png',dpi=160);plt.close(fig)
if __name__=='__main__':main()
