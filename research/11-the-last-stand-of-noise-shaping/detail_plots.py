"""Native spectra, pre/post evidence and the suppression cost of restricting order."""
from plots_xi import *
def main():
    ff,aa=fig(2,2,11,8);s=np.load(D/'actual-psd.npz');fs=768000;f=s[str(fs)]
    for name in ('flat','one_relaxed','moderate','hump2','hump4','deep125'):
        so=next(z for k,z,*_ in imported(fs,32) if k==name);P=abs(response(so,f,fs))**2
        aa[0,0].plot(f/1000,db(s[f'{fs}_{name}']),c=C[name],lw=.55,label=name)
        aa[0,1].plot(f/1000,db(s[f'{fs}_{name}'])-db(P*2**-64/(fs/2)),c=C[name],lw=.55)
    aa[0,0].set(xlim=(0,100),ylim=(-390,-220),xlabel='frequency (kHz)',ylabel='measured noise (dBFS/Hz)');aa[0,1].set(xlim=(0,100),ylim=(-10,10),xlabel='frequency (kHz)',ylabel='measured minus predicted density (dB)')
    r=rows('waveform.csv');names=('flat','one_relaxed','moderate','hump2','hump4','deep125')
    for ix,name in enumerate(names):
        for view,ls in [('full','-'),('protected-source','--')]:
            v=match(r,fs=fs,bits=32,name=name,view=view,cohort='historical',stage='total')[0]
            aa[1,0].plot([ix-.12,ix+.12],db([float(v['pre_energy']),float(v['post_energy'])]),ls,c=C[name],marker='o',ms=3)
    aa[1,0].set_xticks(range(len(names)),names,rotation=30);aa[1,0].set_ylabel('pre / post residual energy (dB re FS² s)')
    order=rows('order-cost.csv')
    for cap in (.25,1,2,6):
        t=match(order,fs=fs,policy='source',envelope='strict',cap_db=cap)
        aa[1,1].plot(arr(t,'max_order'),arr(t,'achieved'),'.-',label=f'+{cap:g} dB')
    aa[1,1].set(xlabel='maximum allowed order',ylabel='source suppression (dB)');aa[1,1].legend();aa[0,0].legend(fontsize=8);aa[1,0].set_title('Full (solid) and protected source (dashed)')
    save(ff,'native-spectra-echo-order')
if __name__=='__main__':main()
