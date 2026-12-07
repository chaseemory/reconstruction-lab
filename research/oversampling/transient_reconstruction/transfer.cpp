// Phase transfer at an exact rational frequency; recover all 16 image gains
// without subtracting unity in binary64. Same coefficient bank, independent
// of every input waveform and of the runtime convolution path.
#include <mpfr.h>
#include <array>
#include <vector>
#define R MPFR_RNDN
struct V{mpfr_t x;V(){mpfr_init2(x,224);mpfr_set_zero(x,1);}~V(){mpfr_clear(x);}};
extern "C" void transfer(int k,int bin,int L,const double*h,double* gains){
 V arg,step,cs,sn,c,s,tmp,cr,sr,v,a,b;
 auto angle=[&](mpfr_ptr out,long num,long den){mpfr_set_si(out,num,R);mpfr_div_si(out,out,den,R);};
 angle(step.x,-2L*bin,L);mpfr_cospi(cs.x,step.x,R);mpfr_sinpi(sn.x,step.x,R);
 angle(arg.x,long(bin)*k,L);mpfr_cospi(c.x,arg.x,R);mpfr_sinpi(s.x,arg.x,R);
 std::array<V,16> re,im;
 for(int j=0;j<=k;j++){
  for(int p=0;p<16 && 16*j+p<=16*k;p++){
   double tap=h[16*j+p];mpfr_mul_d(tmp.x,c.x,tap,R);mpfr_add(re[p].x,re[p].x,tmp.x,R);
   mpfr_mul_d(tmp.x,s.x,tap,R);mpfr_add(im[p].x,im[p].x,tmp.x,R);
  }
  mpfr_mul(tmp.x,s.x,sn.x,R);mpfr_fms(cr.x,c.x,cs.x,tmp.x,R);
  mpfr_mul(tmp.x,s.x,cs.x,R);mpfr_fma(sr.x,c.x,sn.x,tmp.x,R);mpfr_swap(cr.x,c.x);mpfr_swap(sr.x,s.x);
 }
 for(int p=0;p<16;p++){
  angle(arg.x,-2L*bin*p,16L*L);mpfr_cospi(c.x,arg.x,R);mpfr_sinpi(s.x,arg.x,R);
  mpfr_mul(tmp.x,im[p].x,s.x,R);mpfr_fms(a.x,re[p].x,c.x,tmp.x,R);
  mpfr_mul(tmp.x,im[p].x,c.x,R);mpfr_fma(b.x,re[p].x,s.x,tmp.x,R);
  mpfr_sub_ui(re[p].x,a.x,1,R);mpfr_set(im[p].x,b.x,R);
 }
 for(int q=0;q<16;q++){
  mpfr_set_zero(v.x,1);
  for(int p=0;p<16;p++){
   angle(arg.x,-2L*q*p,16);mpfr_cospi(c.x,arg.x,R);mpfr_sinpi(s.x,arg.x,R);
   mpfr_mul(tmp.x,im[p].x,s.x,R);mpfr_fms(a.x,re[p].x,c.x,tmp.x,R);mpfr_add(v.x,v.x,a.x,R);
  }
  mpfr_div_ui(v.x,v.x,16,R);gains[q]=mpfr_get_d(v.x,R);
 }
}
