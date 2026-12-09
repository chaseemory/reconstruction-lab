#include "kernel.cpp"
#include <vector>
struct Fir {
    int n,pos=0;
    double scale;
    uint64_t rng[2];
    std::vector<float64x2_t> states;
    std::vector<double> taps;
    uint64_t clips=0;
    Fir(const double* h,int n,int b,uint64_t seed):
        n(n),scale(std::ldexp(1.,b-1)),rng{seed,seed^0xd1b54a32d192ed03ULL},states(2*n,vdupq_n_f64(0)),taps(h+1,h+n+1){}
};
extern "C" Fir* fir_create(const double* h,int n,int b,uint64_t seed){return new Fir(h,n,b,seed);}
extern "C" void fir_destroy(Fir* s){delete s;}
extern "C" void fir_run(Fir* s,const double* x,int32_t* out,int n){
 for(int j=0;j<n;j++){
    auto *state=s->states.data()+s->pos;
    float64x2_t p{},q{},r{},t{};
    int k=0;
    for(;k+4<=s->n;k+=4){
        p=vfmaq_n_f64(p,state[k],s->taps[k]);q=vfmaq_n_f64(q,state[k+1],s->taps[k+1]);
        r=vfmaq_n_f64(r,state[k+2],s->taps[k+2]);t=vfmaq_n_f64(t,state[k+3],s->taps[k+3]);
    }
    auto fb=(p+q)+(r+t);for(;k<s->n;k++)fb=vfmaq_n_f64(fb,state[k],s->taps[k]);
    float64x2_t innov{};
    for(int c=0;c<2;c++){
        auto a=random32(s->rng[c]);auto b=random32(s->rng[c]);
        double d=(int64_t(a)-int64_t(b))*0x1p-32;
        double x0=x[2*j+c],full=x0*s->scale,base=std::nearbyint(full),u=(full-base)+fb[c];
        double offset=std::floor((u+d)+.5),y=base+offset;
        if(!(std::abs(x0)<=1&&y>=-s->scale&&y<s->scale)){
            for(auto &v:s->states)v[c]=0;
            y=std::isfinite(x0)?std::clamp(std::abs(x0)>1?full:y,-s->scale,s->scale-1):0;
            s->clips++;
        }else innov[c]=offset-u;
        out[2*j+c]=int32_t(y);
    }
    if(--s->pos<0)s->pos=s->n-1;
    s->states[s->pos]=s->states[s->pos+s->n]=innov;
 }
}
