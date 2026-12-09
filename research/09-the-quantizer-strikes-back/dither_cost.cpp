// Isolated dither throughput. A matched store loop supplies the traffic baseline.
#include "kernel.cpp"
#include <chrono>
#include <cstdio>
#include <vector>
#include <time.h>
int main() {
    constexpr int frames=4096, blocks=2048;
    std::vector<double> samples(2*frames);
    for(int trial=0;trial<8;trial++){
        bool random=trial%2; Quant v{};v.rng[0]=123;v.rng[1]=456;v.amplitude=1;
        timespec a,b;double check=0;
        clock_gettime(CLOCK_THREAD_CPUTIME_ID,&a);
        for(int j=0;j<blocks;j++){
            for(int i=0;i<frames;i++)for(int c=0;c<2;c++)
                samples[2*i+c]=random?dither(v,c):.125;
            // Make the entire block observable to the compiler.
            asm volatile(""::"r"(samples.data()):"memory");
            check+=samples[(31*j)%(2*frames)];
        }
        clock_gettime(CLOCK_THREAD_CPUTIME_ID,&b);
        double ns=((b.tv_sec-a.tv_sec)*1e9+b.tv_nsec-a.tv_nsec)/(frames*blocks);
        std::printf("%d,%s,%.8f,%.8f\n",trial,random?"TPDF":"stores",ns,check);
    }
}
