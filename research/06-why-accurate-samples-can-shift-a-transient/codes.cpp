#include <cmath>
#include <cstdint>
#include <algorithm>
#include <cstdio>
#include <vector>
static uint64_t next(uint64_t&s){
    uint64_t z=(s+=UINT64_C(0x9e3779b97f4a7c15));
    z=(z^(z>>30))*UINT64_C(0xbf58476d1ce4e5b9);
    z=(z^(z>>27))*UINT64_C(0x94d049bb133111eb);
    return z^(z>>31);
}
static int64_t quant(int64_t n,double residue,double d,int bits){
    int64_t limit=INT64_C(1)<<(bits-1);
    return std::clamp(n+(residue>=.5-d)-(residue<-.5-d),-limit,limit-1);
}
extern "C" void compare(int n,int methods,int reps,const double* outputs,uint64_t seed,const char* filename,uint64_t* results){
    FILE* file=std::fopen(filename,"a");if(!file)std::abort();
    for(int bits:{24,32}){
        std::vector<int64_t> integer(n*methods);std::vector<double> residue(n*methods);
        for(int i=0;i<n*methods;++i){
            double value=std::ldexp(outputs[i],bits-1);
            integer[i]=std::llrint(value);residue[i]=value-integer[i];
        }
        uint64_t rng=seed;
        for(int rep=0;rep<reps;++rep)for(int j=0;j<n;++j){
            int64_t u=next(rng)>>12,v=next(rng)>>12;
            double d=std::ldexp(double(u-v),-52);
            auto a=quant(integer[j],residue[j],d,bits);
            for(int m=1;m<methods;++m){
                auto b=quant(integer[n*m+j],residue[n*m+j],d,bits);
                int64_t delta=b-a;
                if(delta){
                    if(std::abs(delta)>1)std::abort();
                    results[((bits==32)*methods+m)*2+(delta>0)]++;
                    std::fprintf(file,"%llu,%d,%d,%d,%d,%lld,%lld,%lld\n",(unsigned long long)seed,bits,m,rep,j,(long long)(u-v),(long long)a,(long long)b);
                }
            }
        }
    }
    std::fclose(file);
}
