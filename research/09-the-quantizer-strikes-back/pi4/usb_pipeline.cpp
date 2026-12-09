// Three pinned DSP workers feed a fourth, blocking ALSA writer through one bounded ring.
#include "kernel.cpp"
#include <alsa/asoundlib.h>
#include <sched.h>
#include <unistd.h>
#include <time.h>
#include <chrono>
#include <condition_variable>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <string>
#include <thread>
#include <vector>
extern "C" void fir_run(int,int,const double*,const double*,double*,int);
extern "C" void* eq_new(unsigned);
extern "C" void eq_block(void*,double*,size_t);
extern "C" void eq_free(void*);
static double wall(){timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static double cpu(){timespec t;clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static void pin(int core){cpu_set_t s;CPU_ZERO(&s);CPU_SET(core,&s);if(sched_setaffinity(0,sizeof s,&s)){perror("affinity");std::exit(2);}}
static void check(int rc,const char* op){if(rc<0){std::cerr<<op<<": "<<snd_strerror(rc)<<"\n";std::exit(3);}}
struct Slot{
    std::vector<double> samples;
    std::vector<int32_t> codes;
    explicit Slot(int frames):samples(2*frames),codes(2*frames){}
};
struct Timing {double us[3]{},ready=0,submitted=0;int available=0;long delay=0;};
struct Ring{
    std::mutex m;std::condition_variable cv;int done[4]{};
    void wait(int stage,int count){std::unique_lock<std::mutex> lock(m);cv.wait(lock,[&]{return done[stage]>=count;});}
    void advance(int stage){{std::lock_guard<std::mutex> lock(m);++done[stage];}cv.notify_all();}
    int prepared(){std::lock_guard<std::mutex> lock(m);return done[2]-done[3];}
};
static std::vector<double> taps_for(int fs,int bits){
    const char* bank=std::getenv("IX_TAPS");
    std::ifstream in(bank?std::string(bank):std::to_string(fs)+"-"+std::to_string(bits)+".txt");
    std::vector<double> h;double x;while(in>>x)h.push_back(x);
    if(!in.eof()||h.empty()||h.size()%4)std::exit(4);
    return h;
}
int main(int argc,char**argv){
    if(argc!=8)return 1;
    int fs=std::stoi(argv[1]),bits=std::stoi(argv[2]),n=std::stoi(argv[3]),depth=std::stoi(argv[4]);
    int source=std::stoi(argv[5]),frames=16*source;const char* device=argv[6];const char* trace=argv[7];
    if((fs!=705600&&fs!=768000)||(bits!=24&&bits!=32)||depth<2||n<=depth||source<=0)return 1;
    pin(0);snd_pcm_t* pcm=nullptr;check(snd_pcm_open(&pcm,device,SND_PCM_STREAM_PLAYBACK,0),"open");
    snd_pcm_hw_params_t* hw;snd_pcm_hw_params_alloca(&hw);
    check(snd_pcm_hw_params_any(pcm,hw),"any");
    check(snd_pcm_hw_params_set_access(pcm,hw,SND_PCM_ACCESS_RW_INTERLEAVED),"interleaved");
    check(snd_pcm_hw_params_set_format(pcm,hw,SND_PCM_FORMAT_S32_LE),"S32_LE");
    check(snd_pcm_hw_params_set_channels(pcm,hw,2),"channels");
    check(snd_pcm_hw_params_set_rate(pcm,hw,fs,0),"exact rate");
    snd_pcm_uframes_t period=frames,buf=8*frames;
    check(snd_pcm_hw_params_set_period_size_near(pcm,hw,&period,nullptr),"period");
    check(snd_pcm_hw_params_set_buffer_size_near(pcm,hw,&buf),"buffer");
    check(snd_pcm_hw_params(pcm,hw),"hw setup");int sbits=snd_pcm_hw_params_get_sbits(hw);
    snd_pcm_sw_params_t* sw;snd_pcm_sw_params_alloca(&sw);check(snd_pcm_sw_params_current(pcm,sw),"sw");
    check(snd_pcm_sw_params_set_start_threshold(pcm,sw,buf-period),"start");
    check(snd_pcm_sw_params_set_avail_min(pcm,sw,period),"avail");check(snd_pcm_sw_params(pcm,sw),"sw apply");
    std::vector<double> lanes(618*16);std::ifstream fi("standard.lanes",std::ios::binary);
    if(!fi.read(reinterpret_cast<char*>(lanes.data()),lanes.size()*8)||fi.peek()!=EOF)return 4;
    auto h=taps_for(fs,bits);auto* q=create(h.data(),h.size()/4,bits,4,40,73,1);
    if(!q)return 4;
    void* eq=eq_new(fs);
    Ring ring;std::vector<Slot> slots;for(int i=0;i<depth;i++)slots.emplace_back(frames);
    std::vector<Timing> log(n);double cpu_s[4]{},peak=0;uint64_t signed_word_or=0;
    std::vector<double> wave(2*65536);
    for(int i=0;i<65536;i++){double a=2*3.141592653589793*i/65536.;
        wave[2*i]=1e-5*(sin(773*a)+.2*cos(9217*a));wave[2*i+1]=1e-5*(sin(2137*a)+.2*cos(911*a));}
    std::thread fir([&]{pin(1);double c0=cpu();std::vector<double> hist(2*(1236+source));
        for(int i=0;i<n;i++){
            ring.wait(3,i-depth+1);auto& z=slots[i%depth];double start=wall();
            for(int j=0;j<source;j++)for(int c=0;c<2;c++)hist[2*(1236+j)+c]=wave[2*((uint64_t(i)*source+j)%65536)+c];
            fir_run(16,1236,hist.data(),lanes.data(),z.samples.data(),source);
            if(z.samples[0]!=hist[1236]||z.samples[1]!=hist[1237])std::abort();
            std::memmove(hist.data(),hist.data()+source*2,1236*2*sizeof(double));
            log[i].us[0]=(wall()-start)*1e6;ring.advance(0);
        }cpu_s[0]=cpu()-c0;});
    std::thread peq([&]{pin(2);double c0=cpu();
        for(int i=0;i<n;i++){ring.wait(0,i+1);auto& z=slots[i%depth];double start=wall();
            eq_block(eq,z.samples.data(),frames);log[i].us[1]=(wall()-start)*1e6;ring.advance(1);
        }cpu_s[1]=cpu()-c0;});
    const char* stall_env=std::getenv("IX_STALL_MS");
    int stall_ms=stall_env?std::stoi(stall_env):0;
    std::thread quant([&]{pin(3);double c0=cpu();
        for(int i=0;i<n;i++){ring.wait(1,i+1);auto& z=slots[i%depth];double start=wall();
            if(stall_ms>0 && i==1500)std::this_thread::sleep_for(std::chrono::milliseconds(stall_ms));
            run(q,z.samples.data(),z.codes.data(),frames,nullptr);
            for(auto& code:z.codes){if(bits==24)code=int32_t(int64_t(code)*256);
                peak=std::max(peak,std::abs(double(code))*0x1p-31);signed_word_or|=uint32_t(code);}
            log[i].ready=wall();log[i].us[2]=(log[i].ready-start)*1e6;ring.advance(2);
        }cpu_s[2]=cpu()-c0;});
    const char* capture=std::getenv("IX_CAPTURE");
    size_t limit=capture?std::min<size_t>(size_t(n)*frames,262144):0;
    std::vector<double> incoming(2*limit);std::vector<int32_t> written(2*limit);
    ring.wait(2,depth);double start=wall(),c0=cpu();long xruns=0,partial=0,recovered=0,underruns_observed=0;int64_t accepted=0;
    for(int i=0;i<n;i++){
        if(ring.prepared()==0)++underruns_observed; // Empty software queue on arrival, independent of hardware XRUNs.
        ring.wait(2,i+1);log[i].available=ring.prepared();auto& codes=slots[i%depth].codes;int pos=0;
        while(pos<frames){auto got=snd_pcm_writei(pcm,codes.data()+2*pos,frames-pos);
            if(got==-EINTR)continue;
            if(got<0){if(got==-EPIPE)++xruns;
                if(++recovered>100){std::cerr<<"excessive recoveries\n";std::exit(5);}
                check(snd_pcm_recover(pcm,int(got),1),"recover");continue;}
            if(!got){std::cerr<<"empty write\n";std::exit(5);}
            if(got<frames-pos)++partial;
            pos+=got;accepted+=got;
        }
        if(size_t(i)*frames<limit){
            size_t offset=size_t(i)*frames*2;size_t words=std::min<size_t>(frames*2,limit*2-offset);
            std::copy_n(slots[i%depth].samples.data(),words,incoming.data()+offset);
            std::copy_n(codes.data(),words,written.data()+offset);
        }
        check(snd_pcm_delay(pcm,&log[i].delay),"delay");log[i].submitted=wall();ring.advance(3);
    }
    cpu_s[3]=cpu()-c0;check(snd_pcm_drain(pcm),"drain");double elapsed=wall()-start;
    snd_pcm_close(pcm);fir.join();peq.join();quant.join();
    double s[4];stats(q,s);destroy(q);eq_free(eq);
    if(capture){
        std::ofstream a(std::string(capture)+".f64",std::ios::binary),b(std::string(capture)+".s32",std::ios::binary);
        a.write(reinterpret_cast<const char*>(incoming.data()),incoming.size()*8);b.write(reinterpret_cast<const char*>(written.data()),written.size()*4);
        if(!a||!b)return 6;
    }
    std::ofstream out(trace);out<<"fir_us,peq_us,quant_us,ready_s,submitted_s,ready_blocks,device_delay_frames\n"<<std::setprecision(12);
    for(auto& t:log)out<<t.us[0]<<','<<t.us[1]<<','<<t.us[2]<<','<<t.ready-start<<','<<t.submitted-start<<','<<t.available<<','<<t.delay<<'\n';
    std::cout<<std::setprecision(12)<<accepted<<','<<elapsed<<','<<xruns<<','<<recovered<<','<<partial<<','<<underruns_observed<<','<<sbits<<','<<period<<','<<buf<<','<<peak<<','<<signed_word_or<<','<<s[0]<<','<<s[1];
    for(double c:cpu_s)std::cout<<','<<c;std::cout<<'\n';
}
