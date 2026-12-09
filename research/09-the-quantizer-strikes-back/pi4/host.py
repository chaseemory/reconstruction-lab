"""Capture operating conditions for reproducing a native run; no playback configuration changes."""
from worker import *
import hashlib
def cmd(args):return subprocess.check_output(args,text=True).strip()
def main():
    files=['kernel.cpp','interpolate.cpp','standard.lanes','eq/src/lib.rs','eq/Cargo.lock','crates/contour-dsp/src/bell.rs']
    obj=dict(board=Path('/proc/device-tree/model').read_bytes().rstrip(b'\0').decode(),kernel=platform.release(),architecture=platform.machine(),
        gcc=cmd(['g++','--version']).splitlines()[0],rust=cmd(['rustc','-V']),alsa=cmd(['aplay','--version']),
        governor=textpath('/sys/devices/system/cpu/cpu3/cpufreq/scaling_governor'),frequency_khz=freq(),thermal_trip_millic=textpath('/sys/class/thermal/thermal_zone0/trip_point_0_temp'),
        perf_paranoid=textpath('/proc/sys/kernel/perf_event_paranoid'),build_flags='-O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off (quantizer); -O3 -mcpu=cortex-a72 (FIR); cargo --release --offline (PEQ)',
        affinity={'FIR':1,'PEQ':2,'quantizer':3,'ALSA writer':0},kernel_scheduler='ordinary SCHED_OTHER',source_sha256={name:hashlib.sha256(Path(name).read_bytes()).hexdigest() for name in files})
    (R/'host.json').write_text(json.dumps(obj,indent=2)+'\n')
if __name__=='__main__':main()
