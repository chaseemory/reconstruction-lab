"""Instrument the prior harness outside its timed FIR loop and export lanes for the Pi."""
from shared import *
from common import T,design,subsets
import hashlib,json,shutil
from kernel import lanes

def prepare():
    dest=T/'bandwidth-hardware'
    dest.mkdir(exist_ok=True)
    src=(PREVIOUS/'bench.cpp').read_text()
    src=src.replace('#include <cmath>','#include <cmath>\n#include <cstdint>')
    src=src.replace('    auto start=Clock::now();', '''    if(threads!=1 || !stream_history || !paced || f!=16 || rate!=48000)return 4;
    struct Timing { int64_t wake_ns, finish_ns; };
    std::vector<Timing> trace(reps);
    auto start=Clock::now();''')
    src=src.replace('        us.push_back(','''        auto origin=start+std::chrono::duration_cast<Clock::duration>(std::chrono::duration<double>(double(i)*block/rate));
        trace[i]={std::chrono::duration_cast<std::chrono::nanoseconds>(t-origin).count(),
                  std::chrono::duration_cast<std::chrono::nanoseconds>(end-origin).count()};
        us.push_back(''')
    src=src.replace('    std::sort(us.begin()', '''    std::ofstream log(std::getenv("BLOCK_TRACE"),std::ios::binary);
    log.write(reinterpret_cast<const char*>(trace.data()),trace.size()*sizeof(Timing));
    if(!log)return 5;
    std::sort(us.begin()''')
    assert 'trace[i]=' in src and 'if(!log)' in src
    (dest/'bench.cpp').write_text(src)
    shutil.copyfile(T/'kernel.cpp',dest/'kernel.cpp')
    shutil.copyfile(HERE/'pi.py',dest/'pi.py')
    configs={}
    for path in sorted((HERE/'designs').glob('*/cert.csv')):
        label=path.parent.name
        cert=load(path)
        r=next(z for z in cert if z['factor']=='16')
        k=int(r['k']);beta=float(r['beta'])
        c=subsets(design(k,beta),16)[4]
        lane=dest/f'{label}.lanes'
        lanes(c,16).tofile(lane)
        assert hashlib.sha256(lane.read_bytes()).hexdigest()==r['lanes_sha256']
        configs[label]=dict(k=k,sha256=r['lanes_sha256'])
    (dest/'profiles.json').write_text(json.dumps(configs,indent=2)+'\n')
if __name__=='__main__':prepare()
