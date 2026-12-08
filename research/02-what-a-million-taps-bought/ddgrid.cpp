// Compensated radix-two FFT for the rounded canonical FIR only. Full grids
// are temporary. Keep the stop residual and subtract unity in double-double.
#include <mpfr.h>
#include <cmath>
#include <vector>
#include <fstream>
#include <cstdio>
#include <algorithm>
struct DD{double a=0,b=0;};
struct Z{DD r,i;};
static inline DD sum(double a,double b){
 double s=a+b,v=s-a;return {s,(a-(s-v))+(b-v)};
}
static inline DD add(DD x,DD y){
 DD t=sum(x.a,y.a);return sum(t.a,t.b+(x.b+y.b));
}
static inline DD neg(DD x){return {-x.a,-x.b};}
static inline DD mul(DD x,DD y){
 double p=x.a*y.a,e=std::fma(x.a,y.a,-p);
 return sum(p,e+(x.a*y.b+x.b*y.a));
}
static inline Z product(Z x,Z y){return {add(mul(x.r,y.r),neg(mul(x.i,y.i))),add(mul(x.r,y.i),mul(x.i,y.r))};}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 size_t k=std::stoul(argv[1]), n=16*k+1,m=1;
 while(m<16*(n-1))m*=2;
 std::vector<double> h(n);std::ifstream f(argv[2],std::ios::binary);
 if(!f.read((char*)h.data(),n*8))return 2;
 std::vector<Z>a(m),w(m/2);
 for(size_t i=0;i<n;i++)a[(m+i-n/2)%m].r.a=h[i]/16;
 mpfr_t t,c,s,x,y,u,v;mpfr_inits2(256,t,c,s,x,y,u,v,(mpfr_ptr)0);
 mpfr_set_si(t,-2,MPFR_RNDN);mpfr_div_ui(t,t,m,MPFR_RNDN);
 mpfr_cospi(c,t,MPFR_RNDN);mpfr_sinpi(s,t,MPFR_RNDN);mpfr_set_ui(x,1,MPFR_RNDN);mpfr_set_zero(y,1);
 auto take=[&](mpfr_srcptr a){double hi=mpfr_get_d(a,MPFR_RNDN);mpfr_sub_d(t,a,hi,MPFR_RNDN);return DD{hi,mpfr_get_d(t,MPFR_RNDN)};};
 for(size_t i=0;i<m/2;i++){
  w[i]={take(x),take(y)};
  mpfr_mul(t,y,s,MPFR_RNDN);mpfr_fms(u,x,c,t,MPFR_RNDN);
  mpfr_mul(t,y,c,MPFR_RNDN);mpfr_fma(v,x,s,t,MPFR_RNDN);
  mpfr_swap(x,u);mpfr_swap(y,v);
 }
 for(size_t i=1,j=0;i<m;i++){
  size_t b=m>>1;while(j&b){j^=b;b>>=1;}j^=b;
  if(i<j)std::swap(a[i],a[j]);
 }
 for(size_t len=2;len<=m;len*=2)for(size_t i=0;i<m;i+=len)
  for(size_t j=0;j<len/2;j++){Z t=product(a[i+j+len/2],w[j*(m/len)]),s=a[i+j];
   a[i+j]={add(s.r,t.r),add(s.i,t.i)};a[i+j+len/2]={add(s.r,neg(t.r)),add(s.i,neg(t.i))};}
 FILE *out=fopen(argv[3],"wb");if(!out)return 1;
 for(size_t i=0;i<=m/2;i++){
  DD v=a[i].r;if(i<=m/32)v=add(v,{-1.,0.});double z=v.a+v.b;fwrite(&z,8,1,out);}
 return fclose(out);
}
