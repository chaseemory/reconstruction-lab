// Whole-band verification with an explicit radix-two roundoff allowance.
#include <mpfr.h>
#include <cmath>
#include <complex>
#include <vector>
#include <fstream>
#include <cstdio>
#include <algorithm>
using Z=std::complex<double>;
int main(int argc,char**argv){
 if(argc!=3)return 2;
 size_t k=std::stoul(argv[1]), n=16*k+1,m=1;int stages=0;
 while(m<16*(n-1)){m*=2;++stages;}
 std::vector<double> h(n);std::ifstream f(argv[2],std::ios::binary);
 if(!f.read((char*)h.data(),8*n))return 2;
 std::vector<Z> a(m),w(m/2);
 long double norm=0;for(size_t i=0;i<n;++i){a[(m+i-n/2)%m]=h[i]/16;norm+=std::abs(h[i])/16;}
 mpfr_t t,c,s,x,y,u,v;mpfr_inits2(256,t,c,s,x,y,u,v,(mpfr_ptr)0);
 mpfr_set_si(t,-2,MPFR_RNDN);mpfr_div_ui(t,t,m,MPFR_RNDN);
 mpfr_cospi(c,t,MPFR_RNDN);mpfr_sinpi(s,t,MPFR_RNDN);mpfr_set_ui(x,1,MPFR_RNDN);mpfr_set_zero(y,1);
 for(size_t i=0;i<m/2;i++){
  w[i]={mpfr_get_d(x,MPFR_RNDN),mpfr_get_d(y,MPFR_RNDN)};
  mpfr_mul(t,y,s,MPFR_RNDN);mpfr_fms(u,x,c,t,MPFR_RNDN);
  mpfr_mul(t,y,c,MPFR_RNDN);mpfr_fma(v,x,s,t,MPFR_RNDN);
  mpfr_swap(x,u);mpfr_swap(y,v);
 }
 for(size_t i=1,j=0;i<m;i++){
  size_t b=m>>1;while(j&b){j^=b;b>>=1;}j^=b;
  if(i<j)std::swap(a[i],a[j]);
 }
 for(size_t len=2;len<=m;len*=2)for(size_t i=0;i<m;i+=len){
  for(size_t j=0;j<len/2;j++){Z t=a[i+j+len/2]*w[j*(m/len)],s=a[i+j];a[i+j]=s+t;a[i+j+len/2]=s-t;}
 }
 double pass=24000.-552000./k,stop=48000-pass,ap=0,as=0;
 size_t last=std::ceil(pass*m/768000)+8,first=std::floor(stop*m/768000)-8;
 for(size_t i=0;i<=last;++i)ap=std::max(ap,std::abs(a[i].real()-1));
 for(size_t i=first;i<=m/2;++i)as=std::max(as,std::abs(a[i].real()));
 // Periodic even extension across DC and output Nyquist supplies the other
 // stencil samples. Bound magnitudes of basis polynomials over u in [0,1].
 double leb=0,prod=1;
 for(int j=-7;j<=8;j++){
   double term=1;prod*=std::max(abs(j),abs(1-j));
   for(int l=-7;l<=8;l++)if(l!=j)term*=double(std::max(abs(l),abs(1-l)))/abs(l-j);
   leb+=term;
 }
 double e=std::expm1(stages*std::log1p(16*std::ldexp(1.,-52)))*double(norm)+2e-16;
 double rem=double(norm)*std::pow(M_PI*(n-1)/m,16)*prod/std::tgamma(17.);
 std::printf("%zu,%zu,%zu,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g\n",k,n,m,pass,stop,ap,as,leb,e,rem,leb*(ap+e)+rem,leb*(as+e)+rem);
}
