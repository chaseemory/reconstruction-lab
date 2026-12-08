"""Paths and CSV I/O for the single-core follow-up."""
import csv
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "04-shortest-fp64-limited-filter"
sys.path.insert(0, str(PREVIOUS))
REQUIRED = (9500,9700,9800,9825,9850,9875,9900)  # units of 0.01 percentage point

def write(name, rows):
    path = HERE / name
    keys = list(dict.fromkeys(key for row in rows for key in row))
    with path.open("w") as stream:
        writer = csv.DictWriter(stream, keys, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def load(name):
    with (HERE / name).open() as stream:
        return list(csv.DictReader(stream))
