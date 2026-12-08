// The causal symmetric prototype is shifted to zero phase before evaluation.
// Clenshaw recurrence for h[mid] + 2 sum h[mid+j] cos(j*omega).
#include <mpfr.h>
#include <stddef.h>
#define R MPFR_RNDN
double error_at(const double *h, size_t n, int factor, double freq, int target) {
    mpfr_t x, a, b, c;
    mpfr_inits2(192, x, a, b, c, (mpfr_ptr)0);
    mpfr_set_d(x, 2*freq,R);
    mpfr_cospi(x,x,R);
    mpfr_mul_2ui(x,x,1,R);
    mpfr_set_zero(a,0);
    mpfr_set_zero(b,0);
    for(size_t j=n-1;j>n/2;--j){
        mpfr_mul(c,x,a,R);
        mpfr_sub(c,c,b,R);
        mpfr_add_d(c,c,h[j],R);
        mpfr_swap(b,a);
        mpfr_swap(a,c);
    }
    mpfr_mul(c,x,a,R);
    mpfr_mul_2ui(b,b,1,R);
    mpfr_sub(c,c,b,R);
    mpfr_add_d(c,c,h[n/2],R);
    mpfr_div_ui(c,c,factor,R);
    mpfr_sub_ui(c,c,target,R);
    double result=mpfr_get_d(c,R);
    mpfr_clears(x,a,b,c,(mpfr_ptr)0);
    return result;
}

#include <stdlib.h>
// Offline radix-two transform with 160-bit twiddles and butterflies. Subtract
// the ideal response before conversion to binary64 to retain deep nulls.
int error_grid(const double *h,size_t n,size_t size,int factor,double *out) {
    if(size<n || (size & (size-1)) || n%2==0)return 0;
    typedef struct {mpfr_t re,im;} point;
    point *a=malloc(size*sizeof(*a));
    if(!a)return 0;
    for(size_t i=0;i<size;i++){
        mpfr_inits2(160,a[i].re,a[i].im,(mpfr_ptr)0);
        mpfr_set_zero(a[i].re,0);mpfr_set_zero(a[i].im,0);
    }
    for(size_t j=0;j<n;j++){
        size_t t=(j+size-n/2)%size,k=0;
        for(size_t m=size;m>1;m>>=1){k=(k<<1)|(t&1);t>>=1;}
        mpfr_set_d(a[k].re,h[j],R);
    }
    mpfr_t wr,wi,cr,ci,tr,ti,tmp,u,v;
    mpfr_inits2(160,wr,wi,cr,ci,tr,ti,tmp,u,v,(mpfr_ptr)0);
    for(size_t len=2;len<=size;len*=2){
        mpfr_set_si(tmp,-2,R);mpfr_div_ui(tmp,tmp,len,R);
        mpfr_sinpi(ci,tmp,R);mpfr_cospi(cr,tmp,R);
        mpfr_set_ui(wr,1,R);mpfr_set_zero(wi,0);
        for(size_t j=0;j<len/2;j++){
            for(size_t i=j;i<size;i+=len){
                point *left=&a[i], *right=&a[i+len/2];
                mpfr_mul(tmp,right->im,wi,R);mpfr_fms(tr,right->re,wr,tmp,R);
                mpfr_mul(tmp,right->re,wi,R);mpfr_fma(ti,right->im,wr,tmp,R);
                mpfr_sub(right->re,left->re,tr,R);mpfr_sub(right->im,left->im,ti,R);
                mpfr_add(left->re,left->re,tr,R);mpfr_add(left->im,left->im,ti,R);
            }
            mpfr_mul(tmp,wi,ci,R);mpfr_fms(u,wr,cr,tmp,R);
            mpfr_mul(tmp,wr,ci,R);mpfr_fma(v,wi,cr,tmp,R);
            mpfr_swap(wr,u);mpfr_swap(wi,v);
        }
    }
    for(size_t i=0;i<=size/2;i++){
        mpfr_div_ui(tmp,a[i].re,factor,R);
        if(2*factor*i<=size)mpfr_sub_ui(tmp,tmp,1,R);
        out[i]=mpfr_get_d(tmp,R);
    }
    for(size_t i=0;i<size;i++)mpfr_clears(a[i].re,a[i].im,(mpfr_ptr)0);
    free(a);mpfr_clears(wr,wi,cr,ci,tr,ti,tmp,u,v,(mpfr_ptr)0);return 1;
}

// Independent causal zero-insertion convolution. Round only after subtraction.
double sample_residual(const double *h,size_t n,const double *x,size_t frames,
                       size_t factor,size_t i,size_t ch,double actual) {
    mpfr_t sum,t; mpfr_inits2(192,sum,t,(mpfr_ptr)0);
    mpfr_set_zero(sum,0);
    for(size_t j=i%factor;j<n && j<=i;j+=factor) {
        size_t a=(i-j)/factor;
        if(a>=frames)continue;
        mpfr_set_d(t,h[j],R);mpfr_mul_d(t,t,x[2*a+ch],R);
        mpfr_add(sum,sum,t,R);
    }
    mpfr_d_sub(sum,actual,sum,R);
    double error=mpfr_get_d(sum,R);
    mpfr_clears(sum,t,(mpfr_ptr)0);
    return error;
}
