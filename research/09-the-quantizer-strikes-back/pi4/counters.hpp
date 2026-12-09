// Per-thread user-space events; two counters fit the A72 hardware simultaneously.
#include <linux/perf_event.h>
#include <sys/syscall.h>
#include <stdexcept>
static int event_fd(unsigned int event) {
    perf_event_attr attr{}; attr.type=PERF_TYPE_HARDWARE; attr.size=sizeof(attr);
    attr.config=event; attr.exclude_kernel=1; attr.exclude_hv=1; attr.pinned=1;
    int fd=syscall(SYS_perf_event_open,&attr,0,-1,-1,0);
    if(fd<0)throw std::runtime_error("perf_event_open");
    return fd;
}
static uint64_t count(int fd) {
    uint64_t result;
    if(read(fd,&result,sizeof result)!=sizeof result)throw std::runtime_error("hardware counter read");
    return result;
}
