from banks import *
import struct
def compile_fft():
    subprocess.run(['clang++','-O3','-std=c++17','-I/opt/homebrew/include',D/'response.cpp','-L/opt/homebrew/lib','-lmpfr','-lgmp','-o',T/'fft'],check=True)
def grid_response(k,b,fmt='ideal',bits=0,pad=4,center=0):
    high=b>=71
    precision=240 if high else 176
    if high and not (T/'fft240').exists():
        from highfft import widen
        (T/'fft240.cpp').write_text(widen((D/'response.cpp').read_text()))
        subprocess.run(['clang++','-O3','-std=c++17','-I/opt/homebrew/include',T/'fft240.cpp','-L/opt/homebrew/lib','-lmpfr','-lgmp','-o',T/'fft240'],check=True)
    p=T/f'grid-{k}-{b}-{fmt}-{bits}-{pad}-{center}';h=coeff(k,b,16,fmt,bits,center=center)
    m=1<<(pad*16*k-1).bit_length()
    if not p.exists():
        inp=p.with_suffix('.input') if '.' not in p.name else T/(p.name+'.input')
        with inp.open('wb') as stream:
            stream.write(struct.pack('<i',len(h)))
            for v in h:stream.write(rn(v,S+4-precision).to_bytes(32 if high else 24,'little',signed=True))
        subprocess.run([T/('fft240' if high else 'fft'),str(m),inp,p],check=True)
    a=np.fromfile(p,'<f8');assert len(a)==m//2+1
    return a,sum(abs(int(v)) for v in h)/2**(S+4)
def aliases(v,f):
    m=2*(len(v)-1);j=np.arange(m*f//32+1);r=np.zeros(len(j))
    for i in range(16//f):
        ix=(j+i*(m*f//16))%m;r+=v[np.minimum(ix,m-ix)]
    return r
def enclose(v,step,norm,allow):
    order=42
    # Archived one-sided Newton enclosure, generalised to 36th order.
    mx=max(abs(v));worst=0.
    for a in (v,v[::-1]):
        half=(len(a)-1)//2+1
        for i in range(0,half,16384):
            n=min(16384,half-i);z=a[i:i+n+order-1];count=min(n,len(z)-order+1)
            if count<=0:continue
            q=np.maximum(abs(z[:count]),abs(z[1:count+1]));diff=np.diff(z)
            for j in range(2,order):
                diff=np.diff(diff);q+=abs(diff[:count])/(4*j)
            worst=max(worst,float(max(q)))
    gain=1+sum(2**r/(4*r) for r in range(2,order))
    return worst+norm*step**order/(4*order)+gain*allow+mx*np.finfo(float).eps*2**order
def bands(k,b,cut,fmt='ideal',bits=0,pad=4,center=0):
    v,norm=grid_response(k,b,fmt,bits,pad,center);m=2*(len(v)-1);rows=[]
    for f in (2,4,8,16):
        z=aliases(v,f);a=math.ceil(cut*m/32);c=math.floor((2-cut)*m/32)
        # Fixed FFT errors: unit-round per component, propagated with complex norm <=1.
        # At stage l, #paths <=2**l; bound below includes input, products, twiddles and aliases.
        allow=(16//f)*64*m*(math.log2(m)+1)*(norm+1)*2**(-240 if b>=71 else -176)
        # Alias values arrive as small binary64 residuals. Bound their representation
        # and summation locally over each enclosed band (the transition is excluded).
        vabs=aliases(np.abs(v),f)
        rounding=4*(16//f)*np.finfo(float).eps
        pass_allow=allow+rounding*max(vabs[:a+1]);stop_allow=allow+rounding*max(vabs[c:])
        pb=enclose(z[:a+1],np.pi*16*k/m,norm*16/f,pass_allow);sb=enclose(z[c:],np.pi*16*k/m,norm*16/f,stop_allow)
        rows.append(dict(k=k,beta=b,fmt=fmt,bits=bits,center=center,cut=cut,f=f,m=m,pass_witness=db(max(abs(z[:math.floor(cut*m/32)+1]))),stop_witness=db(max(abs(z[math.ceil((2-cut)*m/32):]))),pass_bound=db(pb),stop_bound=db(sb),grid_error=allow))
    return rows
if __name__=='__main__':compile_fft()
