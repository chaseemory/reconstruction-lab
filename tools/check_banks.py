"""Verify the archived banks and reproduce both canonical derivation paths."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "research/03-one-prototype-for-2x-4x-8x-and-16x"
BANKS = STUDY / "banks"


def check_hash(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch: {path}")


def same_bytes(actual, reference):
    if actual.read_bytes() != reference.read_bytes():
        raise ValueError(f"Byte comparison failed: {actual.name} vs {reference}")


def main():
    provenance = json.loads((STUDY / "provenance.json").read_text())
    manifest = (STUDY / "sha256.txt").read_text().splitlines()
    if len(manifest) != provenance["bank_files"]:
        raise ValueError("Bank count differs from the provenance record")
    for entry in manifest:
        digest, relative = entry.split(maxsplit=1)
        check_hash(STUDY / relative, digest)
    for base, key in [(ROOT, "reused_source_sha256"), (STUDY, "lab_source_sha256")]:
        for relative, digest in provenance[key].items():
            if base == ROOT and Path(relative).parts[0] == "crates":
                continue  # Historical digests of external application sources.
            check_hash(base / relative, digest)

    with tempfile.TemporaryDirectory() as temp:
        for beta, layout in [("36.03125", "rounded"), ("36", "direct")]:
            out = Path(temp) / beta
            args = [sys.executable, STUDY / "derive.py", BANKS / f"L16-B{beta}-derived.f64", out]
            if layout == "direct":
                args.extend(["--packed-master", BANKS / "L16-B36-direct.packed"])
            subprocess.run(args, check=True)
            for factor in (2, 4, 8, 16):
                stem = f"L{factor}-B{beta}"
                raw = out / f"L{factor}.f64"
                same_bytes(raw, BANKS / f"{stem}-derived.f64")
                same_bytes(raw, BANKS / f"{stem}-bespoke.f64")
                same_bytes(out / f"L{factor}.packed", BANKS / f"{stem}-{layout}.packed")
        with (STUDY / "packed-subsets.csv").open(newline="") as rows:
            deployment, = (row for row in csv.DictReader(rows)
                           if (row["factor"], row["beta"], row["mode"]) == ("4", "36", "direct"))
        check_hash(Path(temp) / "36/L4.packed", deployment["production_sha256"])
    print(f"Verified {len(manifest)} bank hashes, research source hashes, both layouts at all four factors, and the recorded 4× deployment digest.")


if __name__ == "__main__":
    main()
