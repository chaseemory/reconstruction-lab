"""Run from the Part II Pi fixture directory. One hour per rate and depth."""
import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import time

dest = Path("part-iii")
pcm = Path("/proc/asound/AUDIO/pcm0p/sub0")
def playing():
    return "[playing]" in subprocess.check_output(["mpc", "status"], text=True)
def record(path, data):
    with path.open("a") as stream:
        print(json.dumps(data), file=stream, flush=True)
def main(rate_filter,depth_filter,seconds):
    dest.mkdir(exist_ok=True)
    for rate, bits in [(768000, 32), (705600, 32), (768000, 24), (705600, 24)]:
        if rate_filter and rate!=rate_filter or depth_filter and bits!=depth_filter:
            continue
        name = f"deep-{rate}-{bits}"
        result = dest / (name + ".json")
        if result.exists():
            continue
        if playing() or (pcm / "hw_params").read_text().strip() != "closed":
            raise RuntimeError("Playback device in use")
        blocks = math.ceil(seconds * rate / 2048)
        trace = dest / (name + ".csv")
        cmd = ["./capture-pipeline", str(rate), str(bits), str(blocks), "32", "128",
               "hw:CARD=AUDIO,DEV=0", str(trace)]
        with subprocess.Popen(cmd, env={**os.environ, "IX_TAPS": f"banks/{name}.txt"},
                              stdout=subprocess.PIPE, text=True) as proc:
            seen = False
            start = time.monotonic()
            while proc.poll() is None:
                if playing():
                    proc.terminate()
                    raise RuntimeError("Released device for music")
                hw = (pcm / "hw_params").read_text()
                status = (pcm / "status").read_text()
                seen |= f"rate: {rate} (" in hw and "RUNNING" in status
                record(dest / "telemetry.jsonl", dict(name=name, seconds=time.monotonic()-start,
                    epoch=time.time(), hw=hw, status=status,
                    temp_mC=int(Path("/sys/class/thermal/thermal_zone0/temp").read_text()),
                    core3_khz=int(Path("/sys/devices/system/cpu/cpu3/cpufreq/scaling_cur_freq").read_text())))
                time.sleep(5)
            out = proc.stdout.read().strip()
            if proc.returncode or not seen:
                raise RuntimeError((proc.returncode, seen, out))
        keys = "frames elapsed xruns recoveries partial empty sbits period buffer peak word_or clips faults fir_cpu peq_cpu quant_cpu writer_cpu".split()
        data = dict(zip(keys, map(float,out.split(",")), strict=True))
        assert data["frames"] == blocks * 2048
        result.write_text(json.dumps(dict(rate=rate, bits=bits, blocks=blocks, **data), indent=2)+"\n")
        subprocess.run(["gzip", "-1", str(trace)],check=True)
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rate",type=int,choices=(705600,768000))
    parser.add_argument("--bits",type=int,choices=(24,32))
    parser.add_argument("--seconds",type=int,default=3600)
    args=parser.parse_args()
    if args.seconds<=0:parser.error("--seconds must be positive")
    main(args.rate,args.bits,args.seconds)
