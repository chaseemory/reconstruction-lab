// Hot-memory coefficient setup only. Each timed iteration allocates its destination.
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <vector>
int main(int argc,char** argv){
    if(argc!=4)return 2;
    int factor=std::stoi(argv[1]);
    std::vector<double> master(65537),stored(2048*(factor-1));
    if(!std::ifstream(argv[2],std::ios::binary).read((char*)master.data(),master.size()*8) ||
       !std::ifstream(argv[3],std::ios::binary).read((char*)stored.data(),stored.size()*8))return 2;
    for(int mode=0;mode<2;mode++){
        std::vector<double> timings;
        for(int iter=0;iter<401;iter++){
            auto start=std::chrono::steady_clock::now();
            std::vector<double> output(stored.size());
            if(mode==0)std::copy(stored.begin(),stored.end(),output.begin());
            else for(int j=0;j<2048;j++){
                int stride=16/factor;double* dst=output.data()+j*(factor-1);
                for(int p=1;p<factor/2;p++){
                    double a=master[16*j+(factor-p)*stride],b=master[16*j+p*stride];
                    dst[2*p-2]=a+b;dst[2*p-1]=a-b;
                }
                dst[factor-2]=master[16*j+8];
            }
            asm volatile("" : : "r"(output.data()) : "memory");
            auto stop=std::chrono::steady_clock::now();
            if(!iter && memcmp(stored.data(),output.data(),stored.size()*8))return 3;
            if(iter)timings.push_back(std::chrono::duration<double,std::micro>(stop-start).count());
        }
        std::sort(timings.begin(),timings.end());
        std::printf("%d,%s,%zu,%.5f,%.5f\n",factor,mode?"derive-plus-pack":"copy-packed",stored.size()*8,timings[200],timings[380]);
    }
}
