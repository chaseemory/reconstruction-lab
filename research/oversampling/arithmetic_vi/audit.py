"""Check the principal published results and data links without native builds."""
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import numpy as np

D = Path(__file__).resolve().parent


def rows(name):
    with (D / (name + ".csv")).open() as stream:
        return list(csv.DictReader(stream))


def by(rows_, **criteria):
    return [r for r in rows_ if all(r[key] == str(v) for key, v in criteria.items())]


def main():
    for doc in D.glob("*.md"):
        for link in re.findall(r'\[[^\]]*\]\(([^)#]+)(?:#[^)]+)?\)', doc.read_text()):
            if "://" not in link:
                assert (D/link).exists(), (doc, link)
    for r in rows("baseline-features"):
        assert float(r["replayed_s"]) == float(r["archived_s"])
    for r in rows("baseline-exact"):
        assert float(r["replay_rms"]) == float(r["archive_rms"])
    assert len(rows("baseline-bounds")) == 4
    assert all(max(float(r["pass_db"]), float(r["stop_db"])) < -330 for r in rows("baseline-bounds"))
    assert max(abs(float(r["difference_s"])) for r in rows("independent-roots")) < 2e-28
    cross = rows("crossbuild")
    assert len(cross) == 3*4*19 and all(r["m1"] == r["a72_schedule_on_m1"] for r in cross)
    prior = [r for r in cross if r["archived_physical_pi4"]]
    assert len(prior) == 1 and prior[0]["m1"] == prior[0]["archived_physical_pi4"]
    assert len({r["method"] for r in rows("cost")}) == 22
    assert len(rows("pareto")) == 22*8*2
    summaries = rows("summary")
    for r in rows("comparison"):
        subset = by(summaries, cohort="historical", profile="Standard", inband=1, f=16, method=r["method"])
        for metric in ("wave_rms", "wave_peak", "peak_s", "zero_s", "slope_s", "pair_separation_s"):
            entry, = by(subset, metric=metric)
            assert float(entry["worst"]) == float(r[metric])
        assert int(r["cases"]) == 141
    all_cases = by(rows("paired"), cohort="corpus", profile="Standard", inband=1, f=16, method="tail4")
    assert by(all_cases, metric="wave_rms")[0]["improved"] == "1494"
    assert by(all_cases, metric="rt_wave_rms")[0]["improved"] == "1527"
    weights = by(rows("conditioning"), profile="Standard", f=16, shape="background", feature="peak")
    predicted = sum(float(r["linear_s"]) for r in by(weights, kind="signed-stage"))
    total, = by(weights, name="outside")
    assert abs(predicted-float(total["root_s"])) < 1e-28
    codes = rows("dither")
    locs = rows("dither-locations")
    for c in rows("codes-summary"):
        cases = by(codes, method=c["method"], bits=c["bits"])
        assert sum(int(r["samples"]) for r in cases) == int(c["paired"]) == 209190912
        pos = sum(int(r["positive"]) for r in cases)
        neg = sum(int(r["negative"]) for r in cases)
        hits = by(locs, bits=c["bits"], method_index=cases[0]["method_index"])
        assert pos+neg == len(hits) == int(c["different"])
        assert all(abs(int(h["candidate_code"])-int(h["baseline_code"]))==1 for h in hits)
    for r in rows("paced"):
        assert int(r["blocks"]) == 11250 and float(r["seconds"]) == 60
    for r in rows("target-coverage"):
        assert 0 <= int(r["within_minus330"]) <= int(r["valid"])
    meta = json.loads((D/"provenance.json").read_text())
    for path, expected in meta["input_sha256"].items():
        assert hashlib.sha256((D/path).read_bytes()).hexdigest() == expected, path
    print("Verified matched cohorts, stage replay, timing, fingerprints, costs, code differences, input hashes and report links.")


if __name__ == "__main__":
    main()
