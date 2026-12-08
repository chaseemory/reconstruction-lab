"""Extend the archived MPFR recipe before any coefficient is converted to binary64."""
from common7 import *
import subprocess
@lru_cache(1)
def build():
    source=(R/'01-from-pre-echo-to-a-pi-filter/apple-silicon/precise.c').read_text().replace('bits = 224, order = 100','bits = 320, order = 170')
    source=source.replace('argc != 4','argc != 5').replace('mpfr_set_ui(z, 324, R);','mpfr_set_d(z,atof(argv[4]),R); mpfr_sqr(z,z,R); mpfr_div_ui(z,z,4,R);').replace('mpfr_set_ui(scale, 324, R);','mpfr_set(scale,z,R);')
    source=source.replace('    for (int p = 1; p < 8; ++p)', '''    for(int p=1;p<16;++p) { mpfr_mul_2ui(value,phase[p],224,R);mpfr_fprintf(raw,"%.0Rf\\n",value); }
    for (int p = 1; p < 8; ++p)''')
    source=source.replace('  if (fwrite(h, sizeof(double), length, raw) != length)','  if (ferror(raw))')
    (T/'taps.c').write_text('#include <stdio.h>\n'+source)
    subprocess.run(['cc','-O3','-I/opt/homebrew/include',T/'taps.c','-L/opt/homebrew/lib','-lmpfr','-o',T/'taps'],check=True)
@lru_cache(16)
def taps(k,beta):
    path=T/f'taps-{k}-{beta}.txt'
    if not path.exists():
        build();subprocess.run([T/'taps',str(k),path,os.devnull,str(beta)],check=True)
    v=np.loadtxt(path,dtype=str).reshape(-1,15)
    a=np.zeros(16*k+1,object)
    for j,line in enumerate(v):a[16*j+1:16*j+16]=list(map(int,line))
    a[8*k]=1<<S;a[8*k+1:]=a[:8*k][::-1]
    return a
def coeff(k,beta,f,fmt='ideal',bits=0,mode='direct',center=0):
    h=taps(k,beta)[::16//f].copy()
    if fmt=='ideal':return h
    orig=h.copy()
    # Each phase has k taps; canonical half-sums share the same position at all factors.
    z=1<<(bits-1) if fmt=='fixed' else 0
    if mode=='raw':
        for i in range(len(h)):
            if i!=len(h)//2:h[i]=quant(h[i],fmt,bits)
        return h
    for j in range(k//2):
        for p in range(1,f//2+1):
            l=j*f+p;r=(j+1)*f-p
            b=53 if center and j<k//2-center else bits
            form='float' if center and j<k//2-center else fmt
            u=quant(rn(orig[l]+orig[r],1),form,b);w=quant(rn(orig[r]-orig[l],1),form,b)
            h[l]=h[-1-l]=u-w;h[r]=h[-1-r]=u+w
    return h
@lru_cache(400)
def folded(k,beta,f,fmt,bits,mode,period,center=0):
    h=coeff(k,beta,f,fmt,bits,mode,center);rows=[]
    for p in range(f):
        row=[0]*period
        for j,v in enumerate(h[p::f]):row[(j-k//2)%period]+=v
        rows.append(row)
    return rows
def conv(x,k,b,f,fmt,bits,mode='direct',center=0):
    rows=folded(k,b,f,fmt,bits,mode,len(x),center);out=np.empty(len(x)*f,object)
    for p,row in enumerate(rows):out[p::f]=cycle(list(x),row)
    return out   # scale = S + scale of x
