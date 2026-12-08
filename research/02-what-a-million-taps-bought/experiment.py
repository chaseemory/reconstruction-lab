"""Run common-band factorial trials, dense shifts, and separate exact-edge bursts."""
import csv,gzip,sys,itertools
from lab import *
from scipy import fft

class Table:
    def __init__(self,name,keys):
        path = D / name
        self.f = gzip.open(path, 'wt', newline='') if path.suffix == '.gz' else path.open('w', buffering=1, newline='')
        self.w = csv.DictWriter(self.f, fieldnames=keys, lineterminator='\n', restval='')
        self.w.writeheader()
    def row(self,d):self.w.writerow(d)
ID='shape band_hz period_source_frames shift_256 k taps kernel eligible margin_hz'.split()
MET='max_abs rms relative_rms integrated_energy local_max pre_energy post_energy base_rms image_rms derivative_grid_max_per_s derivative_bound_per_s sampled_peak_amplitude_error peak_amplitude_error max_rising_slope_error_per_s'.split()
TIMES=[v+'_s' for v in ['peak','peak2','slope','rise0','fall0','rise10','fall10','rise50','fall50','rise90','fall90','fwhm','rise_time','decay_time','pair_separation','peak_linear','peak_bound','rise0_linear','rise0_bound']]
def detail(s,feat,kernel,k,off,hi,lo,y):
    L=s.L;e=(y-hi)-lo; res=Residual(e,L)
    ctr=float(feat['peak'][0])+off/256
    dt=(np.arange(L*16)/16-ctr+L/2)%L-L/2
    local=abs(dt)<=1.5*SR/s.band
    spec=np.fft.rfft(e)/len(e);power=abs(spec)**2;power[1:-1]*=2
    de=fft.irfft(spec*(1j*res.w),len(e))*len(e)*SR
    energy=e**2/(16*SR)
    top=np.flatnonzero(hi==hi.max()); ref_peak=int(top[np.argmax(lo[top])])
    return dict(shape=s.name,band_hz=s.band,period_source_frames=L,shift_256=off,k=k,taps=16*k+1,kernel=kernel,
        eligible=int(s.band<=24000-12.5*SR/k),margin_hz=24000-11.5*SR/k-s.band,
        max_abs=max(abs(e)),rms=np.sqrt(np.mean(e*e)),relative_rms=np.linalg.norm(e)/np.linalg.norm(hi),
        integrated_energy=sum_fast(energy),local_max=max(abs(e[local])),pre_energy=sum_fast(energy[dt<0]),
        post_energy=sum_fast(energy[dt>=0]),base_rms=np.sqrt(sum_fast(power[:L//2+1])),image_rms=np.sqrt(sum_fast(power[L//2+1:])),
        derivative_grid_max_per_s=np.max(abs(de)),derivative_bound_per_s=res.norm[1]*SR,
        sampled_peak_amplitude_error=float((y.max()-hi[ref_peak])-lo[ref_peak]),**temporal(s,feat,off,res))
def sum_fast(a):return float(np.sum(a))
def savepoint(s,k,off,hi,lo,y,name):
    mask=abs(np.arange(len(hi))/16-s.L/2)<5*SR/s.band
    e=(y-hi)-lo
    np.savez_compressed(D/f'{name}.npz',t=(np.arange(len(hi))/16-s.L/2)[mask]/SR,reference=hi[mask],reference_low=lo[mask],output=y[mask],error=e[mask],
                        frequency=np.fft.rfftfreq(len(e),1/(16*SR))[::max(1,len(e)//8192)],spectrum=(abs(np.fft.rfft(e))/len(e))[::max(1,len(e)//8192)])
def main():
    tab=Table('common.csv.gz',ID+MET+TIMES)
    stab=Table('stimuli.csv',['shape','band_hz','period_source_frames','bins','coefficient_real_hi_lo_imag_hi_lo','peak_anchor_source_frames'])
    for B in BANDS:
      for shape in SHAPES:
        s=Signal(shape,B);feat=s.features();H,Q=s.grid(s.L*256,0)
        stab.row(dict(shape=shape,band_hz=B,period_source_frames=s.L,bins=' '.join(map(str,s.bins)),coefficient_real_hi_lo_imag_hi_lo=' '.join(map(repr,map(float,s.parts.flatten()))),peak_anchor_source_frames=mp.nstr(feat['peak'][0],48)))
        for k in KS:
          offs=[0,8,16,44,96,128,179,240]
          if B==23500 and shape in ['pulse','asymmetric','pair','edge-rich'] and k in [4096,65536]:
              offs=sorted(set(offs)|set(range(0,256,2)))
          for off in offs:
            ix=(np.arange(s.L*16)*16-off)%len(H);h,l=H[ix],Q[ix]
            for kernel in ['wings','neon']:
              y=render(k,h[::16],kernel);tab.row(detail(s,feat,kernel,k,off,h,l,y))
              if B==23500 and shape=='asymmetric' and k in (4096,65536) and off==44 and kernel=='wings':
                  savepoint(s,k,off,h,l,y,f'wave-common-{k}')
        print(B,shape,flush=True)
def stress():
    tab=Table('stress.csv',ID+MET+TIMES)
    for B in [23500,23800,23900,23950,23990,23999]:
        s=Signal('edge-burst',B);feat=s.features()
        for off in ([0,8,44,128] if B!=23999 else [44,128]):
            h,l=s.grid(s.L*16,off)
            for k in KS:
              for kernel in (['wings','neon'] if k in (4096,65536) and off==44 else ['wings']):
                y=render(k,h[::16],kernel);tab.row(detail(s,feat,kernel,k,off,h,l,y))
                if B==23990 and off==44 and k in (4096,65536) and kernel=='wings':
                    savepoint(s,k,off,h,l,y,f'wave-stress-{k}')
        print(B,flush=True)
if __name__=='__main__':(main if sys.argv[1]=='common' else stress)()
