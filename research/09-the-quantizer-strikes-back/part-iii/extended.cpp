// Research control. hi/lo coefficients are exact conversions of the same stored binary64 deltas.
#include <cmath>
#include <cstdint>
#include <algorithm>
#include <vector>
struct DD {double h=0,l=0;};
static DD two(double x,double y){
    double s=x+y,v=s-x;
    return {s,(x-(s-v))+(y-v)};
}
static DD add(DD a,DD b){
    DD s=two(a.h,b.h),r=two(a.l,b.l),t=two(s.l,r.h),v=two(s.h,t.h);
    return two(v.h,(v.l+t.l)+r.l);
}
static DD neg(DD x){return {-x.h,-x.l};}
static DD mul(DD a,double b){
    double p=a.h*b;
    return two(p,std::fma(a.h,b,-p)+a.l*b);
}
static uint32_t rng(uint64_t &s){
    uint64_t z=(s+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return (z^(z>>31))>>32;
}
// base is a nearby integer PCM code. frac+lo is the exact remaining input in LSBs.
struct Stream {
    std::vector<double> taps;
    std::vector<DD> s,t;
    uint64_t g[2];
    int m,bits,mode;
    Stream(const double* h,int sections,int depth,uint64_t seed,int strategy)
        :taps(),s(2*sections),t(2*sections),g{seed,seed^0xd1b54a32d192ed03ULL},
         m(sections),bits(depth),mode(strategy){if(sections)taps.assign(h,h+4*sections);}
};
extern "C" Stream* ext_new(const double* h,int m,int b,uint64_t seed,int mode){
    if(m<0||m>96||(m&&!h)||(b!=24&&b!=32)||mode<0||mode>2)return nullptr;
    return new Stream(h,m,b,seed,mode);
}
extern "C" void ext_destroy(Stream* v){delete v;}
extern "C" int ext_run(Stream* stream,const double* base,const double* frac,
                       const double* lo,int32_t* y,int n){
    auto &s=stream->s,&t=stream->t;auto &g=stream->g;auto taps=stream->taps.data();
    int m=stream->m,mode=stream->mode;
    int64_t scale=int64_t(1)<<(stream->bits-1);int resets=0;
    for(int i=0;i<n;++i)for(int c=0;c<2;++c){
        int k=2*i+c;int start=c*m;
        auto a=rng(g[c]);auto b=rng(g[c]);double d=(int64_t(a)-int64_t(b))*0x1p-32;
        DD fb{};
        for(int j=start;j<start+m;++j)fb=add(fb,s[j]);
        DD u=add({frac[k],lo[k]},fb),decision=add(u,{d+.5,0});
        double off=std::floor(decision.h);
        if(decision.h==off && decision.l<0)--off;
        double code=base[k]+off;
        if(!std::isfinite(code)||code < -scale || code>=scale){
            y[k]=std::isfinite(code)?int32_t(std::clamp(code,-double(scale),double(scale-1))):0;
            std::fill_n(s.begin()+start,m,DD{});std::fill_n(t.begin()+start,m,DD{});++resets;continue;
        }
        y[k]=int32_t(code);
        DD w=add({off,0},neg(u));
        for(int j=0;j<m;++j){
            int p=start+j;DD before=s[p];auto h=taps+4*j;
            double U=h[0]-h[2],V=h[1]-h[3];
            if(mode==1 || (mode==2 && j+2<m)){
                s[p]={std::fma(U,w.h,std::fma(-h[2],before.h,t[p].h)),0};
                t[p]={std::fma(V,w.h,-h[3]*before.h),0};
            }else{
                s[p]=add(mul(w,U),add(mul(before,-h[2]),t[p]));
                t[p]=add(mul(w,V),mul(before,-h[3]));
            }
            w=add(w,before);
        }
    }
    return resets;
}

extern "C" int extended(const double* h,int m,const double* base,const double* frac,
                        const double* lo,int32_t* y,int n,int bits,uint64_t seed,int mode){
    Stream v(h,m,bits,seed,mode);
    return ext_run(&v,base,frac,lo,y,n);
}
