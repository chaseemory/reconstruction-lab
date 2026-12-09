"""Continuous stored responses on common axes; measured PSD overlays retain their native bins."""
from shared import *
from finalist import banks_for
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
from scipy.integrate import cumulative_trapezoid

NAMES={'deep':'Historical 18/19','free18n48':'Part III direct 48','reach14':'Reach 14',
       'reach400R':'Reach 400R','ensemble420':'Ensemble 420','ensemble31':'Ensemble 31','matchedReach':'Reach, matched audio'}
COLORS=dict(zip(NAMES,['#121212','#8666a5','#bd7007','#087b66','#225faa','#a83960','#648322']))

def make(fs):
    curves=banks_for(fs,32)
    rate=f'{fs/1000:g}'
    f=np.linspace(0,fs/2,65537)
    offset=-20*32*np.log10(2)-10*np.log10(fs/2)
    power={k:effective(curves[k],f,fs) for k in NAMES}
    fig,axes=plt.subplots(3,2,figsize=(12,10),layout='constrained')
    panels=[('Full spectrum',(0,fs/2000),(-280,25)),('Transition and plateau',(15,100),(-165,23)),
            ('Near ultrasound',(20,60),(-135,23)),('Distributed audible zeros',(0,20),(-305,-108)),
            ('Gaussian RMS envelope, σ = 2 kHz',(15,100),(-105,23)),('Cumulative RMS error',(20,fs/2000),(-310,-165))]
    for ax,(title,xlim,ylim) in zip(axes.flat,panels):
        for k,label in NAMES.items():
            p=power[k]
            if title.startswith('Gaussian'):
                p=gaussian_filter1d(p,2000/f[1],mode='nearest')
            elif title.startswith('Cumulative'):
                p=cumulative_trapezoid(p,f,initial=0)/(fs/2)*2.**-64
            ax.plot(f/1000,db(np.maximum(p,1e-80)),color=COLORS[k],lw=1.35,ls='--' if k in ('free18n48','matchedReach') else '-',label=label)
        ax.set(xlim=xlim,ylim=ylim,title=title,xlabel='Frequency (kHz)',
               ylabel='Cumulative dBFS' if title.startswith('Cumulative') else 'NTF gain (dB)')
        ax.grid(alpha=.22)
    handles,labels=axes[0,0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='outside lower center',ncol=4,fontsize=9)
    fig.suptitle(f'{rate} kHz · actual stored NTFs and integrated error')
    fig.savefig(HERE/f'responses-{fs}.png',dpi=160);plt.close(fig)
    measured=np.load(HERE/'measured-psd.npz')
    fig,axes=plt.subplots(1,3,figsize=(14,4.4),layout='constrained')
    for k in ('deep','free18n48','reach14','reach400R','ensemble420'):
        col=COLORS[k];label=NAMES[k];p=power[k];density=db(np.maximum(p,1e-80))+offset
        axes[0].plot(f/1000,density,c=col,label=label)
        ff=measured[f'{fs}_f'];pp=measured[f'{fs}_{k}']
        axes[0].scatter(ff[::12]/1000,db(pp[::12]),s=2,c=col,alpha=.32)
        axes[1].plot(f/1000,density+db(lowpass(f,55000,3)),c=col)
        axes[2].plot(f/1000,density+db(lowpass(f,110000,2)),c=col)
    for i,ax in enumerate(axes):
        ax.set(title=['Unfiltered · lines and measured bins','Held out · 55 kHz, 3rd order','Held out · 110 kHz, 2nd order'][i],
               xlim=(15,125 if i==0 else fs/2000),ylim=(-355,-225),xlabel='Frequency (kHz)',ylabel='32-bit PSD (dBFS/Hz)')
        ax.grid(alpha=.2)
    fig.legend(*axes[0].get_legend_handles_labels(),loc='outside lower center',ncol=5,fontsize=8)
    fig.suptitle(f'{rate} kHz · absolute noise density and downstream spectra')
    fig.savefig(HERE/f'density-{fs}.png',dpi=160);plt.close(fig)
    # Independent zoom emphasizes the stored aggressive and stronger-guard references.
    fig,ax=plt.subplots(figsize=(8,4.5),layout='constrained')
    for k in ['compact','lowgain','deep','free18n32','free18n48','free18n48_guard-12','reach400','reach400R']:
        ax.plot(f/1000,db(np.maximum(effective(curves[k],f,fs),1e-80)),label=k,lw=1.4)
    ax.set(xlim=(18,75),ylim=(-145,22),xlabel='Frequency (kHz)',ylabel='NTF gain (dB)',title=rate+' kHz · prior coefficient controls and Reach 400')
    ax.grid(alpha=.2);ax.legend(ncol=2);fig.savefig(HERE/f'controls-{fs}.png',dpi=150);plt.close(fig)
if __name__=='__main__':
    for fs in RATES:make(fs)
