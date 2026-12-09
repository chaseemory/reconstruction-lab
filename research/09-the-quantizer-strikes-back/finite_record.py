"""Power in the literal periodic DFT of finite output records, including endpoints and DC."""
from measure import *
def main():
    rows=[]
    for p in getchoices():
        if p['fs']!=768000:continue
        fs=p['fs'];b=p['bits']
        for kind in ['dc','multitone']:
            x=stimulus(kind,2**21,fs,b)
            for seed in (19,431,1907):
                y,_=Quant(p['sos'],b,seed=seed).process(x);h,l=residual(x,y,b)
                for n in (2**16,2**18,2**20,2**21):
                    z=(fft.rfft(h[:n,0])+fft.rfft(l[:n,0]))/n
                    pw=abs(z)**2;pw[1:-1]*=2
                    energy=pw[:int(20000*n/fs)+1].sum()
                    f,w=psd(h[:n],l[:n],fs)
                    rows.append(dict(fs=fs,bits=b,shape=kind,seed=seed,n=n,literal_dft_dbfs=db(energy),literal_dc_dbfs=db(pw[0]),stationary_psd_dbfs=bands(f,w)['audible']))
    save('finite-record.csv',rows)
if __name__=='__main__':main()
