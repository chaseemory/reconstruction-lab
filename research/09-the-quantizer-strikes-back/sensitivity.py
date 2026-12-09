"""Off-grid periodic ultrasonic fixture with an exact two-limb in-band injection."""
from measure import *
import mpmath as mp
def main():
    mp.mp.dps=80;rows=[];models=[]
    period=257;N=2**18
    for fs in rates:
        f=np.linspace(0,fs/2,65537)
        for p in [r for r in getchoices() if r['fs']==fs]:
            power=abs(transfer(p['sos'],f,fs))**2
            for corner in (40000,80000,120000):
                for order in (2,4):
                    # Illustrative continuous Butterworth applied only to the digital residual.
                    factor=1/(1+(f/corner)**(2*order))
                    models.append(dict(fs=fs,bits=p['bits'],corner=corner,order=order,before_dbfs=-20*p['bits']*np.log10(2)+db(np.trapezoid(power,f)/(fs/2)),
                        after_dbfs=-20*p['bits']*np.log10(2)+db(np.trapezoid(power*factor,f)/(fs/2))))
        # High-frequency cosines on a prime period, exact phases; none are on the FFT lattice.
        high_bins=np.unique(np.rint((42000+np.array([.08,.36,.69,.89])*(fs/2-42000))*period/fs).astype(int))
        h=np.asarray([float(sum(mp.cos(2*mp.pi*j*int(k)/period) for k in high_bins)) for j in range(period)])
        index=np.arange(N);h=h[index%period]
        l=.5+np.sqrt(1.5)*np.sin(2*np.pi*index*7123.271/fs)
        for high_db in (-90,-130,-180):
            high=h*10**(high_db/20)/np.sqrt(np.mean(h*h))
            for target in (None,-330,-360,-420):
                low=l*(10**(target/20) if target else 0)
                H=np.stack([high,high],axis=1);L=np.stack([low,low],axis=1);fr,P=psd(H,L,fs)
                rows.append(dict(fs=fs,carrier_dbfs=high_db,injected_dbfs=target,audible=bands(fr,P)['audible']))
    save('sensitivity.csv',rows);save('downstream.csv',models)
if __name__=='__main__':main()
