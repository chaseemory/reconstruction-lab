from summarize import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
C=['#21699b','#c56722','#2e8767','#714694']
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
    'axes.grid':True,'grid.alpha':.19,'legend.frameon':False,'axes.titlelocation':'left'})
def save(fig,name):
    fig.savefig(D/(name+'.png'),dpi=160,bbox_inches='tight');plt.close(fig)
def length():
    rows=read('common');standard={0,8,16,44,96,128,179,240}
    fig,axs=plt.subplots(2,2,figsize=(10,6.5),layout='constrained')
    for ax,(q,label,scale) in zip(axs.flat,[('max_abs','Peak waveform error (FS)',1),('peak_s','Peak timing error (s)',1),('rise0_s','Rising zero-crossing error (s)',1),('derivative_grid_max_per_s','Peak derivative error (FS/s)',1)]):
        for b,color in zip([5000,20000,23500],C):
            a=[r for r in select(rows,shape='edge-rich',band_hz=b,kernel='wings') if int(r['shift_256']) in standard]
            xs=[];ys=[]
            for k in sorted({int(r['k']) for r in a}):
                v=vals(select(a,k=k),q)
                xs.append(16*k+1);ys.append(max(v)*scale if len(v) else np.nan)
            ax.loglog(xs,ys,'o-',color=color,lw=1.6,ms=4,label=f'{b/1000:g} kHz')
        ax.set_title(label);ax.set_xlabel('Prototype taps');ax.axvline(65537,color='0.5',ls=':',lw=.9)
    axs[0,0].legend();fig.suptitle('Changing filter length at fixed stimulus bandwidth\nWorst of eight matched shifts · edge-rich packet · outside-in Accelerate',fontsize=13)
    save(fig,'length')
def bandwidth():
    r=read('stress')+read('edge-detail')
    fig,ax=plt.subplots(2,1,figsize=(8.7,6.4),sharex=True,layout='constrained')
    for k,c in zip([4096,65536],C):
        a=sorted(select(r,k=k,kernel='wings',shift_256=44),key=lambda z:float(z['band_hz']))
        x=[24000-int(v['band_hz']) for v in a]
        for axis,q in zip(ax,['max_abs','peak_s']):
            axis.loglog(x,[abs(float(v[q])) for v in a],'.-',color=c,label=f'{16*k+1:,} taps')
            axis.axvline(552000/k,color=c,ls=':',lw=1)
    ax[0].set_ylabel('Peak waveform error (FS)');ax[0].legend()
    ax[1].set_ylabel('Absolute peak timing error (s)');ax[1].set_xlabel('Distance of upper spectral line below 24 kHz (Hz)')
    ax[1].invert_xaxis();fig.suptitle('The error rises as the outer spectral line enters each transition\nSeven-tone burst · shift of 44/256 input sample · dotted lines mark pass edges',fontsize=12)
    save(fig,'near-nyquist')
def phase():
    r=read('common');data=read('phase')
    fig,axs=plt.subplots(3,1,figsize=(8.6,8.9),layout='constrained')
    for k,c in zip([4096,65536],C):
        a=sorted([v for v in select(r,k=k,kernel='wings',shape='asymmetric',band_hz=23500) if int(v['shift_256'])%2==0],key=lambda z:int(z['shift_256']))
        axs[0].plot([int(v['shift_256'])/256 for v in a],[1e16*float(v['max_abs']) for v in a],color=c,label=f'{16*k+1:,} taps',lw=1.2)
    axs[0].set_ylabel('Peak error (10⁻¹⁶ FS)');axs[0].legend(ncol=2)
    a=select(data,shape='asymmetric',k=65536,kernel='wings')
    img=np.empty((16,128))
    for v in a:img[int(v['phase']),int(v['shift_256'])//2]=float(v['max_abs'])*1e16
    obj=axs[1].imshow(img,origin='lower',aspect='auto',extent=[-1/256,1-1/256,-.5,15.5],cmap='viridis',interpolation='nearest')
    axs[1].grid(False);axs[1].set_ylabel('Output phase (0 is copy)');fig.colorbar(obj,ax=axs[1],label='Peak error (10⁻¹⁶ FS)')
    axs[1].set_title('Asymmetric pulse at 23.5 kHz · 1,048,577 taps')
    stress=read('edge-shifts')
    for k,c in zip([4096,65536],C):
        rows=sorted(select(stress,k=k),key=lambda v:int(v['shift_256']))
        axs[2].plot([int(v['shift_256'])/256 for v in rows],[float(v['peak_s'])*1e12 for v in rows],color=c)
    axs[2].set_title('Seven-tone burst at 23.9 kHz')
    axs[2].set_ylabel('Signed crest shift (ps)')
    for ax in axs:ax.set_xlabel('Transient shift (48 kHz input samples)')
    fig.suptitle('Fractional position inside the passband and in the transition',fontsize=12)
    save(fig,'fractional-position')
def plots():
    fig,axs=plt.subplots(3,2,figsize=(10.4,7.8),layout='constrained')
    for col,case in enumerate(['common','stress']):
        a,b=[np.load(D/f'wave-{case}-{k}.npz') for k in (4096,65536)]
        t=a['t']*1e6;select=abs(t)<75;x=t[select]
        axs[0,col].plot(x,a['reference'][select],color='black',lw=2,label='Ideal 768 kHz')
        for z,c,lab,style in zip([a,b],C,['65,537 taps','1,048,577 taps'],['--',':']):
            axs[0,col].plot(x,z['output'][select],color=c,lw=1.3,ls=style,label=lab)
        cp=select & (np.abs(t*48000/1e6-np.round(t*48000/1e6))<1e-9)
        axs[0,col].scatter(t[cp],a['reference'][cp],s=19,facecolor='white',edgecolor='black',zorder=5,label='48 kHz input')
        for row,z in enumerate([a,b],1):
            axs[row,col].plot(x,z['error'][select],lw=1.2,color=C[row-1])
            axs[row,col].set_title(['65,537-tap residual','1,048,577-tap residual'][row-1],fontsize=10)
        axs[0,col].set_title(['23.5 kHz asymmetric transient','23.99 kHz edge burst'][col])
        axs[2,col].set_xlabel('Time relative to packet center before shift (µs)')
    for i,label in enumerate(['Amplitude (FS)','Residual (FS)','Residual (FS)']):axs[i,0].set_ylabel(label)
    axs[0,0].legend(fontsize=8,ncol=2);fig.suptitle('Reconstruction and signed waveform error · independent residual scales',fontsize=13)
    save(fig,'waveforms')
def mechanism():
    r=read('attribution');fig,ax=plt.subplots(1,2,figsize=(10.5,4.2),layout='constrained')
    a=select(r,shape='edge-rich',band_hz=23500,shift_256=44,kernel='wings')
    for component,c in zip(['finite','coefficient','input','arithmetic','total'],[*C,'#181818']):
        z=sorted(select(a,component=component),key=lambda v:int(v['k']))
        ax[0].loglog([16*int(x['k'])+1 for x in z],[float(x['max_abs']) for x in z],'o-',color=c,ms=3,label=component)
    ax[0].set(xlabel='Prototype taps',ylabel='Peak component (FS)',title='23.5 kHz edge-rich transient');ax[0].legend(fontsize=8,ncol=2)
    z=read('response-prediction')
    for k,c in zip([4096,65536],C):
        a=sorted(select(z,k=k,shape='edge-burst'),key=lambda u:int(u['band']))
        for key,style,lab in [('passband_rms','o-','baseband'),('image_rms','x--','images')]:
            ax[1].loglog([24000-int(v['band']) for v in a],[float(v[key]) for v in a],style,color=c,label=f'{16*k+1:,} {lab}',ms=4)
    ax[1].invert_xaxis();ax[1].set(xlabel='Upper-line distance below 24 kHz (Hz)',ylabel='Canonical residual RMS (FS)',title='Seven-tone edge burst');ax[1].legend(fontsize=8)
    save(fig,'mechanisms')
if __name__=='__main__':length();bandwidth();phase();plots();mechanism()
