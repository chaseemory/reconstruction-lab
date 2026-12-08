"""Regenerate the measured numerical, bandwidth, storage and hardware frontiers."""
from common import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':140})
colors=['#3c6e71','#3d68a5','#b45532','#815991','#50585a']
def main():
    rows=read('frontier');cmp=[r for r in read('comparison') if int(r['factor'])==16]
    cmp.sort(key=lambda r:int(r['k']))
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    for c,t in zip(colors,TARGETS):
        rr=sorted([r for r in rows if int(r['target'])==t and r['verified']=='1'],key=lambda r:float(r['band']))
        ax.plot([100*float(r['band']) for r in rr],[int(r['N16']) for r in rr],'.-',color=c,label=f'−{t} dB',lw=1.6)
    ax.set(xlabel='Preserved input Nyquist (%)',ylabel='16× prototype length (taps)',yscale='log',title='Shortest certified designs found')
    ax.legend(ncol=2,fontsize=8);ax.grid(alpha=.15)
    for c,frac in zip(colors,(BANDS[0],.95,.98,.994385)):
        rr=[r for r in rows if float(r['band'])==frac and r['verified']=='1']
        kval=np.array([int(r['k']) for r in rr]);bx.plot([int(r['target']) for r in rr],kval/kval[0],'o-',color=c,label=f'{100*frac:.2f}%')
    bx.set(xlabel='Requested rejection / pass-error depth (dB)',ylabel='Cost relative to −300 dB at same bandwidth',title='Cost of deeper error targets')
    bx.legend(fontsize=8);bx.grid(alpha=.15);fig.savefig(D/'frontier.png');plt.close(fig)
    fig,axes=plt.subplots(2,2,figsize=(10,7),layout='constrained')
    cost=np.array([float(r['cost_fraction'])*100 for r in cmp])
    for key,name in [('echo_pre_db','Projected pre/post echo'),('transient_rms_median','FP64 transient RMS'),('arithmetic_rms_median','Arithmetic RMS at oracle samples')]:
        y=np.array([float(r[key]) for r in cmp]);axes[0,0].plot(cost,y if key.endswith('_db') else db(y),'o-',label=name)
    axes[0,0].set(ylabel='Relative amplitude (dB)',title='16× errors on the stated probes');axes[0,0].legend(fontsize=8)
    for host in ('pi4','m1'):
        for w in [1,2]:
            axes[0,1].plot(cost,[100*float(r[f'{host}_48000_{w}w_wall']) for r in cmp],'o-',label=f'{dict(pi4="Pi 4",m1="M1")[host]}, {w} worker'+('s' if w==2 else ''))
    axes[0,1].axhline(100,color='gray',ls=':');axes[0,1].set(ylabel='Compute time / playback time (%)',title='Stereo 48 → 768 kHz, 128-frame blocks');axes[0,1].legend(fontsize=8)
    for key,name in [('compact_bytes','Compact coefficients'),('stream_working_bytes','Active streaming buffers and lanes')]:
        axes[1,0].plot(cost,[float(r[key])/1024 for r in cmp],'o-',label=name)
    axes[1,0].set(ylabel='KiB',title='Working memory');axes[1,0].legend(fontsize=8)
    axes[1,1].plot([100*float(r['band']) for r in cmp],[float(r['delay_ms_48000']) for r in cmp],'o-',c=colors[2])
    axes[1,1].set(xlabel='Preserved input Nyquist (%)',ylabel='Intrinsic delay at 48 kHz (ms)',title='Delay of the selected families')
    for ax in axes.flat:ax.grid(alpha=.15)
    for ax in [axes[0,0],axes[0,1],axes[1,0]]:ax.set_xlabel('Folded product count / reference (%)')
    fig.savefig(D/'tradeoffs.png');plt.close(fig)
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10,4),layout='constrained')
    tr=read('transition');ts=read('transients')
    for c,r in zip(colors,cmp):
        name=r['profile']
        rr=[z for z in tr if z['profile']==name and z['factor']=='16']
        ax.plot([100*float(z['source_fraction']) for z in rr],[float(z['max_image_db']) for z in rr],'.-',color=c,label=name)
        rr=[z for z in ts if z['profile']==name and z['factor']=='16' and z['shape']=='edge-rich' and z['band_hz']=='21500']
        bx.plot([float(z['shift256'])/256 for z in rr],[float(z['rms'])*1e17 for z in rr],'.-',color=c,label=name)
    ax.set(xlabel='Occupied frequency / Nyquist (%)',ylabel='Largest image (dB)',title='Inside the deliberate transition')
    bx.set(xlabel='Transient shift (48 kHz input periods)',ylabel='RMS residual (10⁻¹⁷ FS)',title='Edge-rich 21.5 kHz probe, 16×')
    for ax in (ax,bx):ax.grid(alpha=.15)
    bx.legend(fontsize=8);fig.savefig(D/'edge-and-phase.png');plt.close(fig)
if __name__=='__main__':main()
