#include <cstdio>
#include <cstdlib>
#include <cstdint>
using I=int64_t;using U=uint64_t;
static U next(U&s){U z=(s+=UINT64_C(0x9e3779b97f4a7c15));z=(z^(z>>30))*UINT64_C(0xbf58476d1ce4e5b9);z=(z^(z>>27))*UINT64_C(0x94d049bb133111eb);return z^(z>>31);}
extern "C" void compare(int n,int m,int reps,U seed,const I*threshold,U*counts,const char*path,int bits,int cohort){
    FILE*file=fopen(path,"a");if(!file)std::abort();U state=seed;
    for(int r=0;r<reps;r++)for(int j=0;j<n;j++){
        I u=next(state)>>12,v=next(state)>>12,d=u-v,baseline=0;
        for(int a=0;a<m;a++){
            const I*t=threshold+3*(j*m+a);
            I val=t[0]-(d<t[1])+(d>=t[2]);
            if(!a){baseline=val;continue;}
            I delta=val-baseline;if(delta){
                if(delta<-1 || delta>1)std::abort();
                counts[2*a+(delta>0)]++;
                fprintf(file,"%d,%llu,%d,%d,%d,%d,%lld,%lld,%lld\n",cohort,(unsigned long long)seed,bits,a,r,j,(long long)d,(long long)baseline,(long long)val);
            }
        }
    }
    fclose(file);
}
