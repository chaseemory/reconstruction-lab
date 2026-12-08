// Native kernels from the M1 investigation, with persistent bank storage.
#define main contour_amx_cli
#include "../01-from-pre-echo-to-a-pi-filter/apple-silicon/amx/probe.cpp"
#undef main
#include <mpfr.h>
#include <complex>
#define RN MPFR_RNDN
struct Real {
  mpfr_t v;
  Real(){mpfr_init2(v,256);mpfr_set_zero(v,1);}
  ~Real(){mpfr_clear(v);}
};
static void put(mpfr_ptr v,double hi,double lo){mpfr_set_d(v,hi,RN);mpfr_add_d(v,v,lo,RN);}
static void split(mpfr_srcptr v,double* h,double* l,mpfr_ptr tmp){*h=mpfr_get_d(v,RN);mpfr_sub_d(tmp,v,*h,RN);*l=mpfr_get_d(tmp,RN);}
struct Loaded {
  Bank b; Scratch scratch;
  Loaded(const char* path,const double*h):b(path),scratch(b.group){
    for(size_t r=0;r<b.group;++r)for(size_t e=r;e<b.k/2;e+=b.group){
      b.residues.push_back(0);
      for(int p=1;p<16;p++)b.residues.push_back(h[16*e+p]);
    }
  }
};
extern "C" void* load_bank(const char* path,const double* h){configure();return new Loaded(path,h);}
extern "C" void render_bank(void* handle,int use_neon,const double* x,double* y,int count){
 auto& a=*static_cast<Loaded*>(handle);
 if(use_neon)neon(a.b,x,y,count);else wings(a.b,x,y,count,a.scratch);
}
// One period sampled on an exact rational lattice. Each term is Re(c exp(i wt)).
// offset in units of 1/256 source frame; grid size may be the output or master period.
extern "C" void synth(int period,int size,int off,int terms,const int* bins,const double* c,double* hi,double* lo){
 std::vector<Real> sum(size);Real angle,step,co,si,re,im,amp,prev,now,next,tmp;
 for(int j=0;j<terms;j++){
   put(re.v,c[4*j],c[4*j+1]);put(im.v,c[4*j+2],c[4*j+3]);
   mpfr_set_si(angle.v,-2L*bins[j]*off,RN);mpfr_div_si(angle.v,angle.v,256L*period,RN);
   mpfr_set_si(step.v,2L*bins[j],RN);mpfr_div_si(step.v,step.v,size,RN);
   auto eval=[&](mpfr_ptr y){mpfr_sinpi(si.v,angle.v,RN);mpfr_cospi(co.v,angle.v,RN);mpfr_mul(y,co.v,re.v,RN);mpfr_fms(y,im.v,si.v,y,RN);mpfr_neg(y,y,RN);};
   eval(now.v);mpfr_sub(angle.v,angle.v,step.v,RN);eval(prev.v);
   mpfr_cospi(amp.v,step.v,RN);mpfr_mul_2ui(amp.v,amp.v,1,RN);
   if(!bins[j]){for(auto& a:sum)mpfr_add(a.v,a.v,now.v,RN);continue;}
   for(auto& a:sum){mpfr_add(a.v,a.v,now.v,RN);mpfr_fms(next.v,amp.v,now.v,prev.v,RN);mpfr_swap(prev.v,now.v);mpfr_swap(now.v,next.v);}
 }
 for(int i=0;i<size;++i)split(sum[i].v,hi+i,lo+i,tmp.v);
}
// Fold each phase over the exact signal period. Preserve hi+tail of the
// mathematical coefficients, even when folded coefficient cancellation is severe.
extern "C" void folded(int k,int L,const double*h,const double*t,double*out){
 std::vector<Real> a(16*L),b(16*L);Real tmp;
 for(int j=0;j<=16*k;j++){
  int i=(j%16)*L+(j/16)%L;
  mpfr_add_d(a[i].v,a[i].v,h[j],RN);mpfr_add_d(b[i].v,b[i].v,t[j],RN);
 }
 for(int i=0;i<16*L;i++){split(a[i].v,out+4*i,out+4*i+1,tmp.v);split(b[i].v,out+4*i+2,out+4*i+3,tmp.v);}
}
extern "C" void attribute(int k,int L,const double* fold,const double* x,const double* xl,const double* ref,const double* low,const double* y,int cnt,const int* indices,double* out){
 Real h,t,X,s,math,coef,input,run,tmp,ideal;
 for(int n=0;n<cnt;n++){
   const int i=indices[n],p=i%16;
   for(auto z:{s.v,coef.v,input.v})mpfr_set_zero(z,1);
   for(int j=0;j<L;j++){
    const double*c=fold+4*(L*p+j);put(h.v,c[0],c[1]);put(t.v,c[2],c[3]);
    int ix=(i/16+k/2-j)%L;if(ix<0)ix+=L;
    put(X.v,x[ix],xl[ix]);mpfr_fma(coef.v,t.v,X.v,coef.v,RN);
    mpfr_set_d(tmp.v,xl[ix],RN);mpfr_fma(input.v,h.v,tmp.v,input.v,RN);
    mpfr_set_d(tmp.v,x[ix],RN);mpfr_fma(s.v,h.v,tmp.v,s.v,RN);
   }
   put(ideal.v,ref[i],low[i]);mpfr_sub(math.v,s.v,ideal.v,RN);
   mpfr_add(math.v,math.v,input.v,RN);mpfr_add(math.v,math.v,coef.v,RN);
   mpfr_d_sub(run.v,y[i],s.v,RN);
   out[4*n]=mpfr_get_d(math.v,RN);out[4*n+1]=-mpfr_get_d(coef.v,RN);
   out[4*n+2]=-mpfr_get_d(input.v,RN);out[4*n+3]=mpfr_get_d(run.v,RN);
 }
}
// Actual canonical response at the occupied 500 Hz lines and their images.
// Direct high-precision DFT of folded zero-phase taps; subtract ideal before rounding.
extern "C" void lines(int k,int L,const double* fold,double* out){
 int N=16*L;std::vector<Real> c(N);Real theta,tmp,sum,v;
 for(int i=0;i<N;i++){mpfr_set_si(theta.v,2*i,RN);mpfr_div_si(theta.v,theta.v,N,RN);mpfr_cospi(c[i].v,theta.v,RN);}
 for(int b=0;b<=N/2;b++){
  mpfr_set_zero(sum.v,1);
  for(int p=0;p<16;p++)for(int j=0;j<L;j++){
    const double* f=fold+4*(L*p+j);put(v.v,f[0],f[1]);
    int phase=int((int64_t(b)*(16LL*j+p-8LL*k))%N);if(phase<0)phase+=N;
    mpfr_fma(sum.v,v.v,c[phase].v,sum.v,RN);
  }
  mpfr_div_ui(sum.v,sum.v,16,RN);if(2*b<L)mpfr_sub_ui(sum.v,sum.v,1,RN);
  out[b]=mpfr_get_d(sum.v,RN);
 }
}
// Nonperiodic pulse on arbitrary integer master ticks. B and W are dyadic Hz.
extern "C" void isolated(double W,double carrier,int start,int stride,int count,double*h,double*l){
 Real u,t,s,pi,angle,env,cosine,tmp;mpfr_const_pi(pi.v,RN);
 for(int i=0;i<count;i++){
   mpfr_set_si(t.v,start+int64_t(i)*stride,RN);mpfr_div_ui(t.v,t.v,12288000,RN);
   mpfr_mul_d(u.v,t.v,W,RN);
   if(mpfr_zero_p(u.v))mpfr_set_ui(env.v,1,RN);
   else{mpfr_sinpi(s.v,u.v,RN);mpfr_mul(u.v,u.v,pi.v,RN);mpfr_div(env.v,s.v,u.v,RN);mpfr_sqr(env.v,env.v,RN);}
   mpfr_mul_d(angle.v,t.v,2*carrier,RN);mpfr_cospi(cosine.v,angle.v,RN);
   mpfr_mul(env.v,env.v,cosine.v,RN);mpfr_mul_ui(env.v,env.v,4,RN);mpfr_div_ui(env.v,env.v,5,RN);
   split(env.v,h+i,l+i,tmp.v);
 }
}
extern "C" void rawattr(int k,int L,const double*h,const double*tail,const double*x,const double*xl,const double*ref,const double*rl,const double*y,int cnt,const int*indices,double*out){
 Real s,coef,input,math,ideal,X,run,tmp;
 for(int n=0;n<cnt;n++){int i=indices[n];
  for(auto z:{s.v,coef.v,input.v})mpfr_set_zero(z,1);
  for(int j=i%16;j<=16*k;j+=16){
   int ix=(i/16+k/2-j/16)%L;if(ix<0)ix+=L;
   put(X.v,x[ix],xl[ix]);mpfr_set_d(tmp.v,tail[j],RN);mpfr_fma(coef.v,tmp.v,X.v,coef.v,RN);
   mpfr_set_d(tmp.v,h[j],RN);mpfr_set_d(X.v,xl[ix],RN);mpfr_fma(input.v,tmp.v,X.v,input.v,RN);
   mpfr_set_d(X.v,x[ix],RN);mpfr_fma(s.v,tmp.v,X.v,s.v,RN);
  }
  put(ideal.v,ref[i],rl[i]);mpfr_sub(math.v,s.v,ideal.v,RN);mpfr_add(math.v,math.v,coef.v,RN);mpfr_add(math.v,math.v,input.v,RN);
  mpfr_d_sub(run.v,y[i],s.v,RN);
  out[4*n]=mpfr_get_d(math.v,RN);out[4*n+1]=-mpfr_get_d(coef.v,RN);out[4*n+2]=-mpfr_get_d(input.v,RN);out[4*n+3]=mpfr_get_d(run.v,RN);
 }
}
