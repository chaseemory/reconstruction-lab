"""Per-family comparison with Standard and the first derivative cumulative spectrum."""
from figures import *
def main():
    rows=read('stimulus-summary');spec=np.load(D/'density.npz');f=spec['f768000']
    fig,axes=plt.subplots(1,3,figsize=(13,4.8),layout='constrained')
    cases=(('asymmetric',20000),('pair',5000),('background',5000),('edge-rich',21500),('edge-rich',23500),('edge-burst',21500),('edge-burst',23500),('exact-edge',0),('hold3',1000))
    for axis,view in zip(axes,('full','interior-audio')):
        rr={(r['shape'],int(r['nominal']),r['design']):float(r['crest_rms_s']) for r in match(rows,fs=768000,bits=32,view=view)}
        for n in ('flat','retune360','deep','reach400R','free18n48'):
            yy=[db(rr.get((sh,b,n),np.nan)/rr.get((sh,b,'standard'),np.nan)) for sh,b in cases]
            axis.plot(np.arange(len(cases)),yy,'.-',label=short[N.index(n)],color=styles[n])
        axis.axhline(0,color='k',lw=.8);axis.set_xticks(np.arange(len(cases)),[f'{s} {b/1000:g}' if b else s for s,b in cases],rotation=65,ha='right',fontsize=8);axis.set_title(view);axis.set_ylabel('crest RMS relative to Standard (dB)')
    axes[0].legend(fontsize=7)
    for n in ('flat','retune360','compact','deep','reach400R','free18n48'):
        p=spec['predicted_768000_32_'+n];m=cumulative_trapezoid(p*(2*np.pi*f/48000)**2,f)
        axes[2].plot(f[1:]/1000,10*np.log10(np.maximum(m,1e-65)),color=styles[n],label=short[N.index(n)])
    axes[2].set(xlabel='frequency (kHz)',ylabel='cumulative normalized M2 (dB)',title='First-derivative power');axes[2].legend(fontsize=7)
    output(fig,'relative-to-standard')
if __name__=='__main__':main()
