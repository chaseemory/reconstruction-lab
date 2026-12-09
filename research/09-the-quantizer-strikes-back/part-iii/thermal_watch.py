"""Optional native telemetry during physical trials, reading only sysfs."""
from pathlib import Path
import csv,time
def main():
    d=Path('part-iii')
    with (d/'thermal-history.csv').open('a') as f:
        w=csv.writer(f)
        if f.tell()==0:w.writerow(['epoch','temperature_mC','core3_khz','undervoltage_alarm'])
        while len(list(d.glob('deep-*.json')))<4:
            files=['/sys/class/thermal/thermal_zone0/temp','/sys/devices/system/cpu/cpu3/cpufreq/scaling_cur_freq','/sys/class/hwmon/hwmon0/in0_lcrit_alarm']
            w.writerow([time.time()]+[Path(p).read_text().strip() if Path(p).exists() else '' for p in files]);f.flush();time.sleep(10)
if __name__=='__main__':main()
