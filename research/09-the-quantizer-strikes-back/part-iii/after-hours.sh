#!/bin/sh
set -eu
while pgrep -f '^python3 part-iii/hours.py$' >/dev/null; do sleep 10; done
for fs in 705600 768000; do
    for bits in 24 32; do test -s "part-iii/deep-$fs-$bits.json"; done
done
sh part-iii/build-host.sh
python3 part-iii/host_trials.py
date -u >part-iii/completed.txt
