#include "kernel.cpp"
#include <chrono>
#include <fstream>
#include <iostream>
#include <thread>
#include <vector>
#include <time.h>
#include <unistd.h>
#ifdef __APPLE__
#include <libproc.h>
#else
#include <sched.h>
#include <unistd.h>
#endif
using Clock=std::chrono::steady_clock;
static double cpu(){timespec t;clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec+1e-9*t.tv_nsec;}
struct Counters {uint64_t cycles=0,ins=0;};
static Counters counters(){
#ifdef __APPLE__
    rusage_info_v4 u{};if(proc_pid_rusage(getpid(),RUSAGE_INFO_V4,(rusage_info_t*)&u)==0)return {u.ri_cycles,u.ri_instructions};
#endif
    return {};
}
int main(int argc,char**argv){
 if(argc!=9)return 2;
 int fs=atoi(argv[1]),bits=atoi(argv[2]),mode=atoi(argv[3]),block=atoi(argv[4]),reps=atoi(argv[5]),paced=atoi(argv[6]);
 std::ifstream in(argv[7]);std::vector<double> h;double a;while(in>>a)h.push_back(a);
 if(!in.eof()||h.size()%4)return 3;
 auto* v=create(h.data(),h.size()/4,bits,mode,40,37,1);
 if(!v||block<1||reps<1)return 4;
#ifndef __APPLE__
 if(const char*s=getenv("IX_PIN")){cpu_set_t cp;CPU_ZERO(&cp);CPU_SET(atoi(s),&cp);if(sched_setaffinity(0,sizeof cp,&cp))return 5;}
#endif
 std::vector<double>x(block*2),work(reps),finish(reps);std::vector<int32_t>y(2*block);
 for(int i=0;i<2*block;i++)x[i]=.65*sin(i*.031)+.1*cos(i*.063);
 for(int j=0;j<64;j++)run(v,x.data(),y.data(),block,nullptr);
 std::ofstream outfile(argv[8]);auto start=Clock::now();double usage=cpu();auto c=counters();
 double us=1e6*block/fs;uint64_t hash=0;
 for(int i=0;i<reps;i++){
    auto release=start+std::chrono::nanoseconds((long long)(i*us*1000));
    if(paced)std::this_thread::sleep_until(release);
    auto t=Clock::now();run(v,x.data(),y.data(),block,nullptr);auto end=Clock::now();
    work[i]=std::chrono::duration<double,std::micro>(end-t).count();
    finish[i]=paced?std::chrono::duration<double,std::micro>(end-release).count():work[i];
    hash+=uint32_t(y[(i*17)%(2*block)]);
 }
 auto u=counters();usage=cpu()-usage;double elapsed=std::chrono::duration<double>(Clock::now()-start).count();
 std::cout.precision(12);std::cout<<usage<<","<<elapsed<<","<<u.cycles-c.cycles<<","<<u.ins-c.ins<<","<<hash<<"\n";
 outfile.precision(12);for(int i=0;i<reps;i++)outfile<<work[i]<<","<<finish[i]<<"\n";
 destroy(v);
}
