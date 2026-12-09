"""Extract the four common-population timing views from the published Part II evidence."""
import argparse
import csv
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIEWS = {"full": "Full band", "lp40": "LP40", "protected-source": "Protected source",
         "protected-audio": "Protected audio"}
FEATURES = {"rise0": "Rising crossing", "fall0": "Falling crossing",
            "peak": "Crest", "slope": "Maximum slope"}
COLORS = {"Standard": "#827d77", "TPDF": "#202831", "Gentle": "#16765e",
          "Deep": "#385eb0", "Rontist": "#ba5327"}
CASES = {"historical": 141, "all": 1647}
SEEDS = (11, 97, 541)
STAGES = ("total", "quant")
STATS = ("rms_s", "median_s", "worst_s")
KEY = ("fs", "bits", "cohort", "view", "profile", "feature")


def read(name):
    with (HERE / name).open(newline="") as f:
        yield from csv.DictReader(f)


def extract():
    attribution = {tuple(r[k] for k in KEY): r for r in read("attribution.csv")}
    roots = {tuple(r[k] for k in KEY): r for r in read("correspondence.csv")}
    comparison = {(r["fs"], r["bits"], r["profile"]): r for r in read("comparison.csv")}
    rows = {}
    for r in read("timing.csv"):
        if (r["population"] != "common" or r["view"] not in VIEWS
                or r["feature"] not in FEATURES or r["cohort"] not in CASES):
            continue
        key = tuple(r[k] for k in KEY)
        fs, bits, cohort, view, profile, feature = key
        stage = r["stage"]
        reference = attribution[key]
        assert reference["n"] == r["n"] and reference[stage + "_s"] == r["rms_s"]
        if stage == "total":
            summary = comparison[fs, bits, profile]
            assert summary[f"{cohort}_{view}_{feature}_s"] == r["rms_s"]
        requested = int(roots[key]["requested"])
        assert requested == CASES[cohort] * len(SEEDS)
        assert int(r["n"]) <= int(roots[key]["matched"])
        assert key + (stage,) not in rows
        rows[key + (stage,)] = dict(source_hz=int(fs) // 16, interpolator="Standard outside-in FP64",
                                    eq="unity", cases=CASES[cohort], seeds="11 97 541",
                                    requested=requested, **r)
    expected = product(("705600", "768000"), ("24", "32"), CASES, VIEWS, COLORS, FEATURES, STAGES)
    assert rows.keys() == set(expected)
    return rows


def check_records(rows):
    """Recompute the three statistics from the saved signed feature shifts, one rate at a time."""
    import json
    import sys
    import numpy as np
    from analysis import materialize
    from gauntlet import ALL, VIEWS as archived_views, is_history
    from observe import LABELS

    tasks = json.loads((HERE / "schedule.json").read_text())
    for fs in (705600, 768000):
        coords, wave, timing, _ = materialize(fs, tasks)
        del wave
        for cohort, view, bits, feature in product(CASES, VIEWS, (24, 32), FEATURES):
            selected = [seed in SEEDS and (cohort == "all" or is_history(shape, band, offset))
                        for shape, band, offset, seed in coords]
            observations = timing[selected, (bits - 24) // 8, archived_views.index(view),
                                  :, LABELS.index(feature), :]
            matched = (observations[:, :, 5] == 0).all(axis=1)
            shifts = observations[matched, :, 0]
            for profile, stage in product(COLORS, STAGES):
                values = shifts[:, ALL.index(profile)]
                if stage == "quant":
                    values = values - shifts[:, ALL.index("Standard")]
                key = str(fs), str(bits), cohort, view, profile, feature, stage
                r = rows[key]
                assert values.size == int(r["n"]) and np.isfinite(values).all(), key
                stats = np.sqrt(np.mean(values ** 2)), np.median(abs(values)), max(abs(values))
                np.testing.assert_allclose(stats, [float(r[k]) for k in STATS], rtol=2e-14, atol=0)
        if fs == 768000:
            # Isolate the effect of changing bandwidth from loss of the projected anchor.
            historic = [seed in SEEDS and is_history(shape, band, offset)
                        for shape, band, offset, seed in coords]
            crest = timing[historic, 1, :, :, LABELS.index("peak"), :]
            crest = crest[:, [archived_views.index(view) for view in VIEWS]]
            common = (crest[..., 5] == 0).all(axis=(1, 2))
            standard = crest[common, :, ALL.index("Standard"), 0]
            print(f"Standard, same {len(standard)} historical crests in all four views (s RMS):",
                  dict(zip(VIEWS, np.sqrt(np.mean(standard ** 2, axis=0)).tolist())),
                  file=sys.stderr)
        del timing


def seconds_label(value, digits=4):
    for scale, unit in ((1, "s"), (1e-3, "ms"), (1e-6, "µs"), (1e-9, "ns"),
                        (1e-12, "ps"), (1e-15, "fs"), (1e-18, "as"),
                        (1e-21, "zs"), (1e-24, "ys")):
        if value >= scale:
            return f"{value / scale:.{digits}g} {unit}"
    return f"{value:.{digits}g} s"


def primary(rows, view, profile, feature):
    return rows["768000", "32", "historical", view, profile, feature, "total"]


def tables(rows):
    for view, label in VIEWS.items():
        print(f"**{label}**\n")
        headings = []
        for feature, title in FEATURES.items():
            counts = {primary(rows, view, p, feature)["n"] for p in COLORS}
            assert len(counts) == 1
            headings.append(f"{title} (n = {counts.pop()})")
        print("| Waveform | " + " | ".join(headings) + " |")
        print("|---|---:|---:|---:|---:|")
        for profile in COLORS:
            cells = []
            for feature in FEATURES:
                r = primary(rows, view, profile, feature)
                cells.append(" / ".join(seconds_label(float(r[k])) for k in STATS))
            print("| " + " | ".join([profile, *cells]) + " |")
        print()


def figure(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

    fig, panels = plt.subplots(2, 2, figsize=(11, 8.6), sharey=True)
    for ax, (feature, title) in zip(panels.flat, FEATURES.items()):
        ax.set_title(title, loc="left", weight="bold")
        ax.set_yscale("log")
        for i, view in enumerate(VIEWS):
            for j, (profile, color) in enumerate(COLORS.items()):
                x = i + 0.14 * (j - 2)
                r = primary(rows, view, profile, feature)
                rms, median, maximum = (float(r[k]) for k in STATS)
                ax.vlines(x, median, maximum, color=color, lw=1.3)
                for value, marker, fill in ((median, "o", "white"), (rms, "D", color),
                                            (maximum, "_", color)):
                    ax.plot(x, value, marker=marker, color=color, markerfacecolor=fill,
                            markersize=4.8 if marker != "_" else 8)
        ax.set_xticks(range(4), ["Full band", "LP40", "Protected\nsource", "Protected\naudio"])
        ax.set_xlim(-0.5, 3.5)
        ax.set_ylim(1e-22, 8e-9)
        ax.yaxis.set_major_locator(FixedLocator([1e-21, 1e-18, 1e-15, 1e-12, 1e-9]))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: seconds_label(x, 1)))
        ax.yaxis.set_minor_locator(NullLocator())
        ax.grid(axis="y", alpha=0.25)
        ax.spines[["right", "top"]].set_visible(False)
    fig.suptitle("How far is each feature from its analytical reference?",
                 fontsize=16, weight="bold", y=0.975)
    fig.text(0.5, 0.926, "Historical 141 cases  ·  48 → 768 kHz  ·  32-bit PCM  ·  total displacement from the common analytical reference",
             ha="center", fontsize=10)
    profiles = [Line2D([], [], color=c, lw=3, label=p) for p, c in COLORS.items()]
    symbols = [Line2D([], [], color="#303030", lw=0, marker=m, markerfacecolor=fill, label=lab)
               for m, fill, lab in (("o", "white", "Median absolute"), ("D", "#303030", "RMS"),
                                    ("_", "#303030", "Maximum absolute"))]
    fig.legend(handles=profiles, loc="lower center", ncol=5, bbox_to_anchor=(0.5, 0.042), frameon=False)
    fig.legend(handles=symbols, loc="lower center", ncol=3, bbox_to_anchor=(0.5, 0.004), frameon=False)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.16, top=0.87, wspace=0.13, hspace=0.33)
    fig.savefig(HERE / "figures/temporal-boundaries.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-records", action="store_true", help=check_records.__doc__)
    args = parser.parse_args()
    result = extract()
    if args.check_records:
        check_records(result)
    with (HERE / "temporal-boundaries.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, next(iter(result.values())).keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(result.values())
    figure(result)
    tables(result)
