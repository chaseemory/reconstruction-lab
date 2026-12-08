// Benchmark the archived stereo convolution loop, with optional persistent worker.
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cmath>
#include <condition_variable>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cstring>
#include <fstream>
#include <mutex>
#include <thread>
#include <vector>
#ifdef __linux__
#include <pthread.h>
#include <sched.h>
#endif
extern "C" void run(int,int,const double*,const double*,double*,int);
using Clock=std::chrono::steady_clock;
static void pin(int cpu){
#ifdef __linux__
    cpu_set_t set;CPU_ZERO(&set);CPU_SET(cpu,&set);
    if(pthread_setaffinity_np(pthread_self(),sizeof(set),&set))std::abort();
#endif
}
int main(int argc,char**argv){
    if(argc!=9)return 2;
    int f=atoi(argv[1]),k=atoi(argv[2]),block=atoi(argv[3]),threads=atoi(argv[4]);
    int rate=atoi(argv[5]),reps=atoi(argv[6]);bool paced=atoi(argv[7]);
    std::vector<double> c(k/2*(f==2?1:f)),x(2*(k+block+4096)),y(2*f*block);
    std::ifstream in(argv[8],std::ios::binary);
    if(!in.read((char*)c.data(),c.size()*8))return 3;
    for(size_t j=0;j<x.size();++j)x[j]=sin(.1*j)+.2*cos(.871*j);
    pin(2);std::mutex mu;std::condition_variable cv;
    bool quit=false,ready=false,done=false;const double* current=nullptr;
    int split=threads==2?block/2:block;
    std::thread worker;
    if(threads==2)worker=std::thread([&]{
        pin(3);std::unique_lock<std::mutex> lock(mu);
        for(;;){cv.wait(lock,[&]{return ready||quit;});if(quit)break;
            auto data=current;ready=false;lock.unlock();
            run(f,k,data+2*split,c.data(),y.data()+2*f*split,block-split);
            lock.lock();done=true;cv.notify_all();}
    });
    bool stream_history=std::getenv("MINCOST_STREAM")!=nullptr;
    std::vector<double> history(2*(k+block));
    auto work=[&](int i){
        const double* data=x.data()+2*((i*block)%4096);
        if(stream_history){
            std::memmove(history.data(),history.data()+2*block,2*k*sizeof(double));
            std::memcpy(history.data()+2*k,data,2*block*sizeof(double));
            data=history.data();
        }
        if(threads==2){std::lock_guard<std::mutex> lock(mu);current=data;done=false;ready=true;cv.notify_all();}
        run(f,k,data,c.data(),y.data(),split);
        if(threads==2){std::unique_lock<std::mutex> lock(mu);cv.wait(lock,[&]{return done;});}
    };
    for(int i=0;i<16;i++)work(i);
    auto start=Clock::now();auto cpu=std::clock();double checksum=0.;int late=0;
    std::vector<double> us;
    for(int i=0;i<reps;i++){
        auto release=start+std::chrono::duration<double>(double(i)*block/rate);
        if(paced)std::this_thread::sleep_until(release);
        auto t=Clock::now();work(i);auto end=Clock::now();
        us.push_back(std::chrono::duration<double,std::micro>(end-t).count());
        if(paced && end>release+std::chrono::duration<double>(double(block)/rate))++late;
        checksum+=y[2*((i*19)%(f*block))+1];
    }
    double wall=std::chrono::duration<double>(Clock::now()-start).count();
    double used=double(std::clock()-cpu)/CLOCKS_PER_SEC;
    if(threads==2){{std::lock_guard<std::mutex> lock(mu);quit=true;cv.notify_all();}worker.join();}
    std::sort(us.begin(),us.end());double audio=double(reps)*block/rate;
    printf("%d,%d,%d,%d,%d,%d,%d,%.9f,%.9f,%.3f,%.3f,%.3f,%d,%.16g\n",
        k,f,block,threads,rate,reps,paced,wall/audio,used/audio,us[reps/2],
        us[std::min(reps-1,int(std::ceil(.99*reps))-1)],us.back(),late,checksum);
}
