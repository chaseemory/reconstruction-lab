from summary import *
from scipy import fft
from sweep import spectrum as zero_phase
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
colors=['#185783','#bb5a21','#158272','#73559e']
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'axes.grid':True,'grid.alpha':.17,'font.size':10,'legend.frameon':False})
def finish(fig,name):
    fig.savefig(D/(name+'.png'),dpi=160,bbox_inches='tight');plt.close(fig)
def main():
    rows=read('deployment-sweep');choice=candidates()[4]['deploy']
    fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
    for f,c in zip(F,colors):
        v=[r for r in rows if int(r['factor'])==f and 35.5<=float(r['beta'])<=36.25]
        ax[0].semilogy([float(r['beta']) for r in v],[float(r['pass_bound']) for r in v],'o-',ms=3,color=c,label=f'{f}×')
    ax[0].axvline(choice,ls=':',color='0.3');ax[0].set(xlabel='Kaiser β',ylabel='Absolute passband deviation bound',title='Effective packed coefficients');ax[0].legend(ncol=2)
    for b,c in [(35,colors[0]),(36,colors[1]),(choice,colors[2])]:
        key=name(4,b);e=np.fromfile(T/(key+'-rounded.temporal'),'<f8')
        n=65536;idx=np.arange(n//2-360,n//2+361);freq=idx*48/n
        ax[1].semilogy(freq,abs(e[idx]),lw=1,color=c,label=f'β={b:.10g}')
    ax[1].axvspan(23.865234375,24.134765625,color='0.85',alpha=.45)
    ax[1].set(xlabel='Frequency at 48 kHz input (kHz)',ylabel='Magnitude error relative to ideal',title='4× baseband and first image');ax[1].legend()
    finish(fig,'frequency')
    fig,axs=plt.subplots(1,2,figsize=(11,4.2),layout='constrained');f=4;n=65536*f;ny=65536//2
    for b,c,m in [(35,colors[0],'rounded'),(36,colors[1],'direct'),(choice,colors[2],'rounded')]:
        e=np.fromfile(T/(name(f,b)+'-'+m+'.temporal'),'<f8')
        z=zero_phase(signal.windows.chebwin(53,140),1,n);z[ny-184+1:]=0;z/=max(abs(fft.irfft(z)))
        ix=np.arange(len(z));fold=abs((ix+ny)%(2*ny)-ny)
        t=fft.fftshift(fft.irfft(z[fold]*e));lag=(np.arange(n)-n//2)/192
        use=abs(lag)<2
        axs[0].plot(lag[use],t[use]*1e17,color=c,lw=.8,label=f'β={b:.10g}, {m}')
    axs[0].set(xlabel='Time from pulse center (ms)',ylabel='Signed residual (10⁻¹⁷ full scale)',title='4× projected broadband pulse, all images');axs[0].legend(fontsize=8)
    for f,c in zip(F,colors):
        mode='direct' if f==2 else 'rounded'
        rows=[r for r in read('transients') if float(r['beta'])==choice and int(r['factor'])==f and r['mode']==mode and r['shape']=='asymmetric']
        xs=[int(r['shift'])/256 for r in rows]
        axs[1].plot(xs,[float(r['peak_s'])*1e18 for r in rows],'.-',lw=1,ms=3,color=c,label=f'{f}×')
    axs[1].set(xlabel='Fractional position (input samples)',ylabel='Signed crest displacement (as)',title='23.5 kHz asymmetric transient');axs[1].legend(ncol=2)
    finish(fig,'time')
if __name__=='__main__':main()
