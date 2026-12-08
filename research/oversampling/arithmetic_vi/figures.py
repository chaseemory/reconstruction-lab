"""Make the published figures and per-case threshold counts from archived data."""
import csv
import gzip
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
COLORS = {"outside": "#375c72", "tail4": "#bf512c", "full": "#328463"}
LABELS = {"outside": "Outside-in", "tail4": "Four rows compensated", "full": "Fully compensated"}
METRICS = [
    ("wave_rms", "Waveform RMS", 1), ("wave_peak", "Waveform peak", 1),
    ("d1_relative", "First derivative", 1), ("d2_relative", "Second derivative", 1),
    ("peak_s", "Crest timing", 48000), ("zero_s", "Zero crossing", 48000),
    ("slope_s", "Maximum-slope timing", 48000), ("rt_wave_rms", "Arithmetic RMS", 1)
]


def rows(name):
    with (ROOT / name).open() as stream:
        return list(csv.DictReader(stream))


def frontier():
    points = rows("pareto.csv")
    stats = rows("summary.csv")
    fig, axes = plt.subplots(2, 4, figsize=(13, 6.0), sharex=True, layout="constrained")
    for ax, (metric, title, scale) in zip(axes.flat, METRICS):
        group = sorted((r for r in points if r["metric"] == metric and r["stat"] == "worst"),
                       key=lambda r: float(r["relative_cost"]))
        efficient = [r for r in group if int(r["pareto"])]
        def coords(items):
            return ([float(r["relative_cost"]) for r in items], [float(r["normalized_db"]) for r in items])
        ax.plot(*coords(efficient), color="#999999", lw=1)
        ax.scatter(*coords(group), s=14, color="#9ca7ac")
        for name in COLORS:
            ax.scatter(*coords([r for r in group if r["method"] == name]), s=37, color=COLORS[name],
                       label=LABELS[name], zorder=3)
        oracle = next(r for r in stats if r["metric"] == metric and r["method"] == "rounded-dot" and
                      r["profile"] == "Standard" and r["cohort"] == "screen" and r["inband"] == "1")
        ax.axhline(20*np.log10(float(oracle["worst"])*scale), ls="--", color="#5d487b", lw=1,
                   label="Correctly rounded dot")
        ax.set(title=title, xscale="log")
        ax.set_xticks([1, 2, 4, 8, 16], ["1", "2", "4", "8", "16"])
        ax.grid(alpha=.18)
    fig.suptitle("Standard at 16×  |  Worst observed error on 133 selection cases", fontsize=15)
    for ax in axes[-1]:
        ax.set_xlabel("Relative M1 CPU cost")
    fig.supylabel("Error (dB, lower is better)")
    fig.legend(*axes.flat[0].get_legend_handles_labels(), loc="outside lower center", ncol=4, frameon=False)
    fig.savefig(ROOT / "accuracy-cost.png", dpi=155)
    plt.close(fig)


def timing():
    with gzip.open(ROOT / "spectra.csv.gz", "rt") as stream:
        spectrum = [r for r in csv.DictReader(stream) if r["shape"] == "background" and r["name"] == "outside"]
    hz = np.array([float(r["hertz"]) for r in spectrum])
    power = np.array([float(r["line_power"]) for r in spectrum])
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6), layout="constrained")
    for order, color in enumerate(("#375c72", "#bf512c", "#328463")):
        weights = power * (2*np.pi*hz)**(2*order)
        a.plot(hz/1000, np.cumsum(weights)/weights.sum(), lw=1.7,
               label=["Waveform", "First derivative", "Second derivative"][order], color=color)
    a.axvline(24, color="#666", ls=":", label="Input Nyquist")
    a.set(xlabel="Residual frequency (kHz)", ylabel="Fraction of residual energy below frequency",
          title="Differentiation gives images more weight", ylim=(-.015, 1.025))
    a.legend(frameon=False, fontsize=9)
    cond = rows("conditioning.csv")
    stages = ["finite", "raw_coeff", "packing", "input", "intermediate", "last_mirror_round"]
    labels = ["Finite FIR", "Raw coefficients", "Direct packing", "Input rounding", "Intermediate arithmetic", "Final mirror addition"]
    for key, color, offset in (("peak", "#375c72", -.17), ("slope", "#bf512c", .17)):
        group = {r["name"]: float(r["linear_s"])*1e18 for r in cond
                 if r["shape"]=="background" and r["profile"]=="Standard" and r["f"]=="16" and r["feature"]==key}
        b.barh(np.arange(len(stages))+offset, [group[name] for name in stages], height=.32, color=color,
               label={"peak":"Crest","slope":"Maximum slope"}[key])
    b.set_yticks(np.arange(len(stages)), labels)
    b.set_xscale("symlog", linthresh=.1)
    b.set(xlabel="Signed first-order displacement (as, symmetric log scale)", title="Timing contributions at the same feature")
    b.axvline(0, color="#444", lw=.6)
    b.legend(frameon=False)
    fig.suptitle("The 5 kHz background transient at 160/256 of an input frame", fontsize=14)
    fig.savefig(ROOT / "timing-mechanism.png", dpi=155)
    plt.close(fig)


def targets():
    paths = sorted((ROOT/"cases/corpus/Standard").glob("*.npz"))
    samples = {}
    for path in paths:
        with np.load(path) as a:
            for method in [*COLORS, "rounded-dot", "ideal-output"]:
                valid = (a["method"] == method) & (a["f"] == 16) & a["eligible"]
                for key, _, scale in [*METRICS, ("relative_rms","RMS relative to signal",1)]:
                    if key.startswith("rt_") and method=="ideal-output": continue
                    x = np.abs(a[key][valid])*scale
                    samples.setdefault((method,key), []).extend(x[np.isfinite(x)])
    with (ROOT/"target-coverage.csv").open("w") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(["method", "metric", "valid", "within_minus330", "median_db", "worst_db"])
        for (method,key),x in samples.items():
            w.writerow([method,key,len(x),np.sum(np.array(x)<=10**(-330/20)),20*np.log10(np.median(x)),20*np.log10(max(x))])


if __name__ == "__main__":
    frontier()
    timing()
    targets()
