"""Extended-history isolated sinc-squared pulse. Transform residuals separately from the ideal."""
from four import *
from four_controls import module
from fixtures import standard,encode,vi
from observe import fft,series,shifts
from scipy import optimize,special
from types import SimpleNamespace
import inspect,textwrap
def recipe(bw,off):
    original=inspect.getsource(module('programme').isolated)
    src=original[original.index('            def values('):original.index('            x,_=values')]
    env=dict(np=np,vi=vi,bw=bw,off=off)
    exec(textwrap.dedent(src),env)
    return env['values']
def features(bw,fs,view):
    # Integral of the triangle spectrum in cycles per input frame.
    k=bw/48000;source=fs/16;edge=20000 if view.endswith('audio') else fs/32
    breaks=sorted({0.,k,*[v/source for v in (edge-3000,edge-900,edge-600,edge-300,edge,edge+1500) if 0<v<k*source]})
    x,w=special.roots_legendre(80)
    f=np.concatenate([a+(b-a)*(x+1)/2 for a,b in zip(breaks,breaks[1:])]);mass=np.concatenate([w*(b-a)/2 for a,b in zip(breaks,breaks[1:])])
    omega=2*np.pi*f;c=mass*(1-f/k)/k*transfer(view,f*source,fs)
    def value(t,m):return np.real(np.sum(c*(1j*omega)**m*np.exp(1j*omega*t)))
    result=[]
    for j,m,(left,right),direction in [(0,1,(-.4/k,.5/k),-1),(4,2,(-.83/k,-.04/k),-1)]:
        grid=np.linspace(left,right,81);v=[value(u,m) for u in grid]
        roots=[optimize.brentq(lambda z:value(z,m),a,b) for a,b,aa,bb in zip(grid,grid[1:],v,v[1:]) if aa*bb<0 and (bb-aa)*direction>0]
        if not roots and m==1 and abs(value(0,1))<1e-15 and not view.startswith('lp'):roots=[0.]
        if len(roots)!=1:continue
        t=roots[0];ac=c*(1j*omega)**m*np.exp(1j*omega*t);den=value(t,m+1)
        rad=min(.18/k,abs(den)/(2*np.sum(abs(ac)*omega**2)))
        result.append((j,t,m,ac,den,rad))
    return SimpleNamespace(omega=omega),result
def main():
    init_large();out=[];traces={};half=8192;guard=24576;extent=half+guard;ix=np.arange(-extent,extent)
    for bw in (14000,20000,23500):
        for off in (0,44,128,191):
            values=recipe(bw,off);xx,_=values(np.arange(-4096,4096),1);std=standard(xx)
            hi,lo=values(ix,16);center=std[65536+ix];inter=(center-hi)-lo
            for fs in RATES:
                f=fft.rfftfreq(len(ix),1/fs);omega=2*np.pi*f/(fs/16)
                for bits in (24,32):
                    for name in ('Standard',*PROFILES):
                        code='standard' if name=='Standard' else name;s=bank(name,fs,bits)
                        seeds=[0] if code=='standard' else [11,97,541]
                        quant=[]
                        for se in seeds:
                            # Use complete actual FIR signal history beyond the inspected interval.
                            y=std[65536-extent-8192:65536+extent]
                            h,l,_=encode(y,code,s,bits,se);quant.append((h+l)[8192:])
                        for view in ('full','protected-source','protected-audio','lp40','lp55','lp120'):
                            g=transfer(view,f,fs);series_q=series(np.array(quant))*g
                            zi=series(inter[None,:])*g;z=series_q+zi;local=fft.irfft(fft.rfft(np.array(quant)+inter)*g,n=len(ix))
                            profile,anchors=features(bw,fs,view)
                            # Global Fourier jets use coordinates measured from the record start.
                            # Their analytical phases are evaluated in the physical pulse frame.
                            located=[(j,t+extent/16,m,ac,den,rad) for j,t,m,ac,den,rad in anchors]
                            timing=shifts(z,omega,None,profile,located,off,fs)
                            sl=local[:,guard:-guard];split=half+round(off/16)
                            for se,e,t in zip(seeds,sl,timing):
                                out.append(dict(fs=fs,bits=bits,profile=name,bw=bw,off=off,seed=se,view=view,rms=np.sqrt(np.mean(e*e)),pre_peak=max(abs(e[:split])),post_peak=max(abs(e[split:])),pre_energy=e[:split]@e[:split]/fs,post_energy=e[split:]@e[split:]/fs,background=np.sqrt(np.mean(np.r_[e[:2048],e[-2048:]]**2)),crest_s=t[0,0],crest_status=t[0,5],slope_s=t[4,0],slope_status=t[4,5]))
                            if (fs,bits,bw,off)==(768000,32,20000,44):traces[name+'_'+view]=np.sqrt(np.mean(sl.reshape(len(sl),-1,32)**2,axis=(0,2)))
    save('isolated-views.csv',out);np.savez_compressed(HERE/'isolated-views.npz',**traces)
if __name__=='__main__':main()
