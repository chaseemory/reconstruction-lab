# Research provenance

The oversampling collection came from the working research directory in Contour. It contains the reports, independent experiment code, coefficient banks, timing and numerical measurements, plots, reviewer’s run log, and eight compressed five-minute Pi block traces. The transient timing study includes its analytical references, estimator validation, raw measurements and figures. [Transient study](../research/02-what-a-million-taps-bought/README.md) · [Research index](../research/README.md)

The initial application benchmark ran against Contour revision `4fbdee3f47909a27c6fa2483ff5b2731603118e6`. The lab publishes research harnesses and results. The Contour DSP crate, daemon modules and deployment files belong in the application repository. Two historical Pi executable bundles linked application code and are excluded. The Pi traces, cohort patches, research-kernel disassembly and the recorded digest of the verified executable bundle remain available for comparison. [Benchmark revisions](../research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/revisions/README.md) · [Reproduction requirements](../REPRODUCE.md)

## Verifying the original import

The import manifest records the paths and SHA-256 digests in the first published commit. From the repository root, extract that revision to a temporary directory and verify the original bytes there.

```sh
snapshot=$(mktemp -d)
git archive 8b94d1e | tar -x -C "$snapshot"
(cd "$snapshot" && shasum -a 256 -c references/oversampling-import.sha256)
```

The numbered study folders follow the chapters in the main README. Commit `abf70d1` preserves the complete pre-reorganization tree, including the original machine provenance and source digests for Labs I–VIII. In the current tree, study manifests use the relocated paths and hash the scripts with their updated imports and includes. Recorded coefficient bytes, measurement tables, timing traces, and historical command logs retain their original contents. [Chapter guide](../research/README.md) · [Current source and coefficient check](../tools/check_banks.py)
