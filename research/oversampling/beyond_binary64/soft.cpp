// Per-operation attribution. MPFR controls are offline; 113-bit operations round at every step.
#include <mpfr.h>
#include <vector>
#include <cmath>
struct D2 {double h,l;};
static D2 two(double a,double b){double p=a+b,v=p-a;return {p,(a-(p-v))+(b-v)};}
static D2 plus(D2 a,D2 b){D2 v=two(a.h,b.h),w=two(a.l,b.l),t=two(v.h,v.l+w.h);return two(t.h,t.l+w.l);}
static D2 times(D2 a,D2 b){double p=a.h*b.h;return two(p,std::fma(a.h,b.h,-p)+((a.h*b.l+a.l*b.h)+a.l*b.l));}
struct M {mpfr_t a;explicit M(int bits=320){mpfr_init2(a,bits);mpfr_set_zero(a,1);}~M(){mpfr_clear(a);}M(const M&b):M(mpfr_get_prec(b.a)){mpfr_set(a,b.a,MPFR_RNDN);}};
#define RN MPFR_RNDN
static void read(M&z,const double*x){mpfr_set_d(z.a,x[0],RN);mpfr_add_d(z.a,z.a,x[1],RN);mpfr_add_d(z.a,z.a,x[2],RN);}
static void set(M&z,D2 x){mpfr_set_d(z.a,x.h,RN);mpfr_add_d(z.a,z.a,x.l,RN);}
static D2 get(M&z,M&t){double h=mpfr_get_d(z.a,RN);mpfr_sub_d(t.a,z.a,h,RN);return {h,mpfr_get_d(t.a,RN)};}
static void emit(M&z,M&t,double*y){mpfr_set(t.a,z.a,RN);for(int i=0;i<3;++i){y[i]=mpfr_get_d(t.a,RN);mpfr_sub_d(t.a,t.a,y[i],RN);}}
extern "C" void stagesoft(int format,int k,int f,int n,const double*x,const double*c,double*y,double*errs){
    std::vector<M> xx(k+n),cc(k/2*f);
    for(int j=0;j<k+n;j++)read(xx[j],x+3*j);
    for(int j=0;j<k/2*f;j++)read(cc[j],c+3*j);
    M t,u,v,exact,pair,prod,old,work,low(113),sums[2],e[2][3],a,b;
    bool dd=format==106;
    for(int i=0;i<n;i++){emit(xx[i+k/2],work,y+3*i*f);
        for(int p=1;p<=f/2;p++){
            for(int l=0;l<2;l++){mpfr_set_zero(sums[l].a,1);for(auto &z:e[l])mpfr_set_zero(z.a,1);}
            for(int j=0;j<k/2;j++)for(int l=0;l<2;l++){
                M &left=xx[i+1+j],&right=xx[i+k-j],&coef=cc[j*f+2*(p-1)+l];
                mpfr_set(a.a,left.a,RN);mpfr_set(b.a,right.a,RN);if(l)mpfr_neg(b.a,b.a,RN);
                mpfr_add(exact.a,a.a,b.a,RN);
                if(dd)set(pair,plus(get(a,work),get(b,work)));else{mpfr_set(low.a,exact.a,RN);mpfr_set(pair.a,low.a,RN);}
                mpfr_sub(t.a,pair.a,exact.a,RN);mpfr_fma(e[l][0].a,t.a,coef.a,e[l][0].a,RN);
                mpfr_mul(exact.a,pair.a,coef.a,RN);
                if(dd)set(prod,times(get(pair,work),get(coef,work)));else{mpfr_set(low.a,exact.a,RN);mpfr_set(prod.a,low.a,RN);}
                mpfr_sub(t.a,prod.a,exact.a,RN);mpfr_add(e[l][1].a,e[l][1].a,t.a,RN);
                mpfr_add(exact.a,sums[l].a,prod.a,RN);
                if(dd)set(old,plus(get(sums[l],work),get(prod,work)));else{mpfr_set(low.a,exact.a,RN);mpfr_set(old.a,low.a,RN);}
                mpfr_sub(t.a,old.a,exact.a,RN);mpfr_add(e[l][2].a,e[l][2].a,t.a,RN);mpfr_set(sums[l].a,old.a,RN);
            }
            for(int sign=0;sign<(p==f/2?1:2);sign++){
                int ix=i*f+(sign?f-p:p);mpfr_set(b.a,sums[1].a,RN);if(sign)mpfr_neg(b.a,b.a,RN);
                mpfr_add(exact.a,sums[0].a,b.a,RN);
                if(dd)set(v,plus(get(sums[0],work),get(b,work)));else{mpfr_set(low.a,exact.a,RN);mpfr_set(v.a,low.a,RN);}
                emit(v,work,y+3*ix);mpfr_sub(t.a,v.a,exact.a,RN);errs[4*ix+3]=mpfr_get_d(t.a,RN);
                for(int l=0;l<3;l++){
                    if(sign)mpfr_sub(t.a,e[0][l].a,e[1][l].a,RN);else mpfr_add(t.a,e[0][l].a,e[1][l].a,RN);
                    errs[4*ix+l]=mpfr_get_d(t.a,RN);
                }
            }
        }
    }
}
// Standalone rounded binary128 normal-range timing control; separate preparation.
struct Prepared113{std::vector<M>x,c;Prepared113(int a,int b):x(a,M(113)),c(b,M(113)){}};
extern "C" void* prepare113(int k,int f,int n,const double*x,const double*c){
    auto*q=new Prepared113(k+n,k/2*f);
    for(int j=0;j<k+n;j++)read(q->x[j],x+3*j);
    for(int j=0;j<k/2*f;j++)read(q->c[j],c+3*j);
    return q;
}
extern "C" void free113(void*p){delete static_cast<Prepared113*>(p);}
extern "C" void run113(void*p,int k,int f,int n,double*y){
    auto&q=*static_cast<Prepared113*>(p);M a(113),b(113),s(113),d(113),t(113),work;
    for(int i=0;i<n;i++){
        emit(q.x[i+k/2],work,y+3*i*f);
        for(int ph=1;ph<=f/2;ph++){
            mpfr_set_zero(s.a,1);mpfr_set_zero(d.a,1);
            for(int j=0;j<k/2;j++){
                auto &x=q.x[i+1+j],&z=q.x[i+k-j];
                mpfr_add(a.a,x.a,z.a,RN);mpfr_sub(b.a,x.a,z.a,RN);
                mpfr_mul(t.a,a.a,q.c[j*f+2*ph-2].a,RN);mpfr_add(s.a,s.a,t.a,RN);
                mpfr_mul(t.a,b.a,q.c[j*f+2*ph-1].a,RN);mpfr_add(d.a,d.a,t.a,RN);
            }
            mpfr_add(a.a,s.a,d.a,RN);emit(a,work,y+3*(i*f+ph));
            if(ph<f/2){mpfr_sub(b.a,s.a,d.a,RN);emit(b,work,y+3*(i*f+f-ph));}
        }
    }
}
