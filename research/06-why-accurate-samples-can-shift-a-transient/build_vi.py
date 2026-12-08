from common_vi import *
import subprocess,shutil
def main():
    shutil.copyfile(tr.T/'kernel.cpp',TMP/'outside.cpp')
    shutil.copyfile(D/'hardware.py',TMP/'hardware.py')
    from tail_kernel import make
    (TMP/'tail.inc').write_text(make((TMP/'outside.cpp').read_text()))
    shutil.copyfile(D/'variants.cpp',TMP/'variants.cpp')
    flags=['clang++','-O3','-ffp-contract=off','-std=c++17','-mcpu=apple-m1']
    subprocess.run(flags+['-dynamiclib','variants.cpp','-o','variants.so'],cwd=TMP,check=True)
    # Add the earlier release-relative trace instrumentation, also permitting unpaced throughput runs.
    old=(R/'04-shortest-fp64-limited-filter/bench.cpp').read_text()
    old=old.replace('#include <chrono>', """#include <chrono>
#ifdef __APPLE__
#include <libproc.h>
#include <unistd.h>
static rusage_info_v4 usage(){
    rusage_info_v4 u{};proc_pid_rusage(getpid(),RUSAGE_INFO_V4,reinterpret_cast<rusage_info_t*>(&u));return u;
}
#endif""")
    old=old.replace('    auto start=Clock::now();', '#ifdef __APPLE__\n    auto u0=usage();\n#endif\n    auto start=Clock::now();')
    old=old.replace('    double used=', '#ifdef __APPLE__\n    auto u1=usage(); std::ofstream ctr("counters.txt"); ctr<<u1.ri_instructions-u0.ri_instructions<<" "<<u1.ri_cycles-u0.ri_cycles;\n#endif\n    double used=')
    subprocess.run(['cc','-O3','-dynamiclib','-I/opt/homebrew/include','-L/opt/homebrew/lib',D/'wide.c','-lgmp','-o',TMP/'wide.so'],check=True)
    old=old.replace('std::vector<double> us;','std::vector<double> us; us.reserve(reps); std::vector<double> finish; finish.reserve(reps);')
    old=old.replace('        us.push_back','        finish.push_back(std::chrono::duration<double,std::micro>(end-release).count());\n        us.push_back')
    old=old.replace('    std::sort(us.begin()', '    std::ofstream trace("finish.bin",std::ios::binary); trace.write((char*)finish.data(),8*reps);\n    std::sort(us.begin()')
    (TMP/'bench.cpp').write_text(old)
    subprocess.run(flags+['variants.cpp','bench.cpp','-o','bench'],cwd=TMP,check=True)
    bank('Standard',16)[4].tofile(TMP/'standard.lanes')
if __name__=='__main__':main()
