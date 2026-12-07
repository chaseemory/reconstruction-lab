# Research provenance

The oversampling collection came from the working research directory in Contour. It contains the reports, independent experiment code, coefficient banks, timing and numerical measurements, plots, reviewer’s run log, and eight compressed five-minute Pi block traces. The transient timing study includes its analytical references, estimator validation, raw measurements and figures. [Transient study](../research/oversampling/TRANSIENT_RECONSTRUCTION.md) · [Research index](../research/README.md)

The initial application benchmark ran against Contour revision `4fbdee3f47909a27c6fa2483ff5b2731603118e6`. The lab publishes research harnesses and results. The Contour DSP crate, daemon modules and deployment files belong in the application repository. Two historical Pi executable bundles linked application code and are excluded. The Pi traces, cohort patches, research-kernel disassembly and the recorded digest of the verified executable bundle remain available for comparison. [Benchmark revisions](../research/oversampling/phase3_pi4_benchmarks/revisions/README.md) · [Reproduction requirements](../REPRODUCE.md)

To verify the published research snapshot, run the following command from the repository root. The manifest covers regular files under `research/oversampling/`. The canonical study separately records the digests of both its research sources and its external application controls. [Study provenance](../research/oversampling/canonical_reuse/provenance.json)

```sh
shasum -a 256 -c references/oversampling-import.sha256
```
