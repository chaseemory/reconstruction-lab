// Per-thread Linux cache events for the scratch worker comparison.
#include <linux/perf_event.h>
#include <sys/syscall.h>
#include <unistd.h>
#include <cerrno>
#include <cstdint>
struct CacheCounts {
    int fd[4]{-1,-1,-1,-1};
    long long values[4]{-1,-1,-1,-1};
    void start(){
        for(int i=0;i<4;i++){
            perf_event_attr a{};a.size=sizeof(a);a.type=PERF_TYPE_HW_CACHE;
            a.config=(i<2?PERF_COUNT_HW_CACHE_L1D:PERF_COUNT_HW_CACHE_LL) |
                     (PERF_COUNT_HW_CACHE_OP_READ<<8) |
                     (uint64_t(i%2?PERF_COUNT_HW_CACHE_RESULT_MISS:PERF_COUNT_HW_CACHE_RESULT_ACCESS)<<16);
            a.exclude_kernel=1;a.exclude_hv=1;a.pinned=1;
            fd[i]=syscall(SYS_perf_event_open,&a,0,-1,-1,0);
            if(fd[i]<0)values[i]=-errno;
        }
    }
    void finish(){
        for(int i=0;i<4;i++){
            if(fd[i]<0)continue;
            int64_t v=0;auto n=read(fd[i],&v,sizeof(v));
            values[i]=n==sizeof(v)?v:(n<0?-errno:-1);close(fd[i]);fd[i]=-1;
        }
    }
};
