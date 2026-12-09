// Research-only stereo streaming quantizer. State is private to a stream.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <limits>
#include <arm_neon.h>

constexpr int max_sections = 16;
struct Stage { double b, c, a, d; };
struct Quant {
    Stage h[max_sections]{};
    int64_t taps[max_sections][4]{};
    double state[2][max_sections][2]{};
    int64_t fixed[2][max_sections][2]{};
    int sections, bits, mode, q;
    double scale, amplitude, state_peak=0, fb_peak=0;
    uint64_t rng[2], clips=0, faults=0;
};
static uint32_t random32(uint64_t& s) {
    uint64_t z=(s+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return (z^(z>>31))>>32;
}
static void clear(Quant& v,int c) {
    std::memset(v.state[c],0,sizeof v.state[c]);
    std::memset(v.fixed[c],0,sizeof v.fixed[c]);
}
extern "C" Quant* create(const double* h,int n,int bits,int mode,int q,uint64_t seed,double amplitude) {
    if(n<0 || n>max_sections || (bits!=24 && bits!=32) || q<12 || q>54 || mode<0 || mode>4) return nullptr;
    if(!std::isfinite(amplitude) || amplitude<0 || amplitude>1 || (n && !h)) return nullptr;
    for(int i=0;i<4*n;i++) if(!std::isfinite(h[i]) || std::abs(h[i])>2.000000001) return nullptr;
    auto* v=new Quant{};
    v->sections=n;v->bits=bits;v->mode=mode;v->q=q;v->scale=std::ldexp(1.,bits-1);v->amplitude=amplitude;
    v->rng[0]=seed; v->rng[1]=seed^0xd1b54a32d192ed03ULL;
    for(int i=0;i<n;i++){
        const double* a=h+4*i;
        // Store delta coefficients directly to avoid cancellation in the loop.
        v->h[i]={a[0]-a[2],a[1]-a[3],a[2],a[3]};
        const double c[4]={v->h[i].b,v->h[i].c,v->h[i].a,v->h[i].d};
        for(int j=0;j<4;j++)v->taps[i][j]=std::llround(std::ldexp(c[j],q));
    }
    return v;
}
extern "C" void destroy(Quant* v){delete v;}
extern "C" void reset(Quant* v){clear(*v,0);clear(*v,1);}
extern "C" size_t state_bytes(){return sizeof(Quant);}
extern "C" void stats(const Quant* v,double* s){s[0]=v->clips;s[1]=v->faults;s[2]=v->state_peak;s[3]=v->fb_peak;}
static int32_t clamp(Quant& v,int c,double code) {
    if(!std::isfinite(code)){clear(v,c);v.faults++;return 0;}
    clear(v,c);v.clips++;
    return code<0?int32_t(-v.scale):int32_t(v.scale-1);
}
static int64_t nearest(__int128 x,int q) {
    // Caller bounds products. Arithmetic right shift is floor on the target compilers.
    return int64_t((x+(__int128(1)<<(q-1)))>>q);
}
static int32_t single(Quant& v,int c,double x,double d,double* trace,bool profile) {
    if(!std::isfinite(x))return clamp(v,c,x);
    if(std::abs(x)>1)return clamp(v,c,x);
    double full=x*v.scale;
    double base=std::nearbyint(full), frac=full-base, feedback=0;
    if(v.mode==2){
        int q=v.q;int64_t unit=int64_t(1)<<q, fi=std::llround(frac*unit), fb=0;
        // State restricted to 2^60 ticks; sum in 128 bits before narrowing.
        __int128 sum=0;
        for(int i=0;i<v.sections;i++)sum+=v.fixed[c][i][0];
        if(sum>=(__int128(1)<<60)||sum<=-(__int128(1)<<60)){clear(v,c);v.faults++;return int32_t(std::clamp(base,-v.scale,v.scale-1));}
        fb=int64_t(sum);
        int64_t offset=nearest(__int128(fi)+fb+std::llround(d*unit),q);
        double y=base+offset;if(y < -v.scale || y>=v.scale)return clamp(v,c,y);
        int64_t e=offset*unit-fi-fb,w=e;
        if(trace){trace[0]=double(e)/unit;trace[1]=double(fb)/unit;trace[2]=d;}
        for(int i=0;i<v.sections;i++){
            auto& z=v.fixed[c][i];auto* t=v.taps[i];
            // With n<=16, |z|<2^60 and |w|<2^65. Check before each 64-bit addition.
            __int128 p=__int128(t[0])*w-__int128(t[2])*z[0]+__int128(z[1])*unit;
            __int128 r=__int128(t[1])*w-__int128(t[3])*z[0];
            __int128 next=__int128(w)+z[0],bound=__int128(1)<<(60+q);
            if(p>=bound||p<=-bound||r>=bound||r<=-bound||next>=(__int128(1)<<62)||next<=-(__int128(1)<<62)){clear(v,c);v.faults++;break;}
            w=int64_t(next);z[0]=nearest(p,q);z[1]=nearest(r,q);
            if(profile)v.state_peak=std::max(v.state_peak,std::max(std::abs(double(z[0])),std::abs(double(z[1])))/unit);
        }
        if(profile)v.fb_peak=std::max(v.fb_peak,std::abs(double(fb)/unit));
        return int32_t(y);
    }
    for(int i=0;i<v.sections;i++)feedback+=v.state[c][i][0];
    // mode 1 deliberately exposes full-scale addition rounding. Mode 3 leaves dither outside feedback.
    double u=v.mode==1 ? full+feedback : frac+feedback;
    double offset=std::floor((u+d)+.5);
    double y=v.mode==1 ? offset : base+offset;
    if(y< -v.scale || y>=v.scale || !std::isfinite(y))return clamp(v,c,y);
    double w=offset-u-(v.mode==3?d:0);
    if(trace){trace[0]=w;trace[1]=feedback;trace[2]=d;}
    for(int i=0;i<v.sections;i++){
        auto& z=v.state[c][i];auto h=v.h[i];double before=z[0];
        z[0]=std::fma(h.b,w,std::fma(-h.a,before,z[1]));
        z[1]=std::fma(h.c,w,-h.d*before); w+=before;
        if(profile)v.state_peak=std::max(v.state_peak,std::max(std::abs(z[0]),std::abs(z[1])));
    }
    if(profile)v.fb_peak=std::max(v.fb_peak,std::abs(feedback));
    return int32_t(y);
}
static double dither(Quant& v,int c){
    auto a=random32(v.rng[c]);auto b=random32(v.rng[c]);
    return (int64_t(a)-int64_t(b))*0x1p-32*v.amplitude;
}
static void simd(Quant& v,const double* src,int32_t* dst){
    auto x=vld1q_f64(src);auto full=vmulq_n_f64(x,v.scale);auto base=vrndnq_f64(full), frac=vsubq_f64(full,base);
    double dr[2]={dither(v,0),dither(v,1)};
    float64x2_t fb=vdupq_n_f64(0);float64x2_t s[max_sections],t[max_sections];
    for(int i=0;i<v.sections;i++){
        s[i]=float64x2_t{v.state[0][i][0],v.state[1][i][0]};t[i]=float64x2_t{v.state[0][i][1],v.state[1][i][1]};fb+=s[i];
    }
    auto u=frac+fb;auto offset=vrndmq_f64(u+vld1q_f64(dr)+vdupq_n_f64(.5));auto y=base+offset;
    if(!(std::abs(src[0])<=1 && std::abs(src[1])<=1 && y[0]>=-v.scale&&y[0]<v.scale&&y[1]>=-v.scale&&y[1]<v.scale)){
        for(int c=0;c<2;c++)dst[c]=single(v,c,src[c],dr[c],nullptr,false);
        return;
    }
    auto w=offset-u;
    for(int i=0;i<v.sections;i++){
        auto h=v.h[i];auto a=vfmaq_n_f64(vfmaq_n_f64(t[i],s[i],-h.a),w,h.b);
        auto b=vfmaq_n_f64(vmulq_n_f64(s[i],-h.d),w,h.c);w+=s[i];
        v.state[0][i][0]=a[0];v.state[1][i][0]=a[1];v.state[0][i][1]=b[0];v.state[1][i][1]=b[1];
    }
    dst[0]=int32_t(y[0]);dst[1]=int32_t(y[1]);
}
extern "C" void run(Quant* v,const double* src,int32_t* dst,int n,double* trace){
    for(int j=0;j<n;j++){
        if(v->mode==4 && !trace){simd(*v,src+2*j,dst+2*j);continue;}
        for(int c=0;c<2;c++)dst[2*j+c]=single(*v,c,src[2*j+c],dither(*v,c),trace?trace+3*(2*j+c):nullptr,trace!=nullptr);
    }
}
