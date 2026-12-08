"""Periodic cardinal interpolation in double-double using the archived FFT butterflies."""
from filters import *
import ctypes as ct
@functools.lru_cache(1)
def library():
    src=(D.parent/'02-what-a-million-taps-bought/ddgrid.cpp').read_text()
    before=src[:src.index('int main(')]
    roots=src[src.index(' mpfr_t t,'):src.index(' for(size_t i=1,j=0;')]
    butterflies=src[src.index(' for(size_t i=1,j=0;'):src.index(' FILE *out=')]
    cpp=before+'''
static void transform(std::vector<Z>&a){
 size_t m=a.size(); static std::map<size_t,std::vector<Z>> cache;auto&w=cache[m];if(w.empty()){w.resize(m/2);
'''+roots+'''mpfr_clears(t,c,s,x,y,u,v,(mpfr_ptr)0);}
'''+butterflies+'''}
extern "C" void interp(const double*x,int n,int f,double*y,double*tail){
 std::vector<Z>a(n),z(n*f);for(int i=0;i<n;i++)a[i].r.a=x[i];transform(a);
 // Conjugate frequency spectrum for the inverse. Split real Nyquist equally.
 for(int j=0;j<n;j++){int dest=j<=n/2?j:n*f+j-n;
 Z v=a[j];v.i=neg(v.i);if(j==n/2){v.r=mul(v.r,{.5,0});v.i={};z[n*f-j]=v;}z[dest]=v;}
 transform(z);for(int j=0;j<n*f;j++){y[j]=z[j].r.a/n;tail[j]=z[j].r.b/n;}
}
'''
    (W/'music-fft.cpp').write_text('#include <map>\n'+cpp)
    subprocess.run(['clang++','-O3','-std=c++17','-ffp-contract=off','-mcpu=apple-m1','-dynamiclib','-I/opt/homebrew/include','-L/opt/homebrew/lib',W/'music-fft.cpp','-lmpfr','-o',W/'music-fft.so'],check=True)
    fn=ct.CDLL(str(W/'music-fft.so')).interp
    a=np.ctypeslib.ndpointer('f8',flags='C_CONTIGUOUS');fn.argtypes=[a,ct.c_int,ct.c_int,a,a]
    return fn
def reference(x,f=16):
    assert len(x)&(len(x)-1)==0
    hi=np.empty(len(x)*f);lo=np.empty_like(hi);library()(np.ascontiguousarray(x),len(x),f,hi,lo)
    assert max(abs((hi[::f]-x)+lo[::f]))<1e-27
    return hi,lo
