"""Matched minimum-band controls and optional replay through the actual 24-bit renderer."""
from exact_edge import *
def run():
    front=read('frontier');choices=[]
    for t in (320,325,330):
        r=next(r for r in front if float(r['band'])==BANDS[0] and int(r['target'])==t)
        choices.append((str(t),int(r['k']),float(r['beta']),float(r['shape'])))
    choices.append(('reference',4096,36.,0.))
    quant=None
    if len(sys.argv)>1:
        quant=ct.CDLL(str(Path(sys.argv[1]).resolve())).quant24
        quant.argtypes=[A,np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS'),ct.c_size_t,ct.c_size_t,ct.c_size_t];quant.restype=None
    def codes(x,skip):
        z=np.empty(len(x),np.int32);quant(np.ascontiguousarray(x),z,len(x),0,skip);return z
    rows=[];dith=[]
    for key,s in [('edge',stimulus(BANDS[0])),('edge-rich',lab.Signal('edge-rich',21500)),('asymmetric',lab.Signal('asymmetric',20000)),('stress',lab.Signal('edge-burst',23500))]:
        for off in (0,44,128):
            h,l=s.grid(16*s.L,off);x=h[::16].copy()
            for f in (4,16):
                ref=render(x,4096,36.,0.,f);refh=h[::16//f];refl=l[::16//f]
                for label,k,b,a in choices:
                    y=render(x,k,b,a,f);parts=attribution(y,h,l,k,b,a,f,s.L)
                    row=dict(target=label,k=k,beta=b,shape=a,stimulus=key,factor=f,shift=off)
                    rows.append(dict(**row,**{stage+'_rms':np.sqrt(np.mean(v*v)) for stage,v in parts.items()}))
                    if quant:
                        for skip in (0,31,733):
                            cy=codes(y,skip)
                            dith.append(dict(**row,skip=skip,samples=len(y),different_vs_reference=np.count_nonzero(cy!=codes(ref,skip)),different_vs_ideal=np.count_nonzero(cy!=codes(refh,skip)),quant_rms=np.sqrt(np.mean(((cy/2**23-refh)-refl)**2))))
    table('margin-control',rows)
    if dith:table('device-dither',dith)
if __name__=='__main__':run()
