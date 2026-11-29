# Source tables, scripts and verification

[GSE235005 chromatin tracks, GSE235006 pooled RNA and GSE235195 single-cell counts](REPRODUCIBILITY.md). The [figure gallery](FIGURES.md) connects each panel to its measurements, generating code and interpretation.

| Evidence | Local record |
|---|---|
| Results, exclusions and assay limits | [Paper report](RESULTS.md) |
| Main deposited-data comparison | [Derived tables and figure](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/) · [Frozen receipt](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/receipt.json) |
| Source and replay instructions | [Methods](REPRODUCIBILITY.md) · [Original analysis plan](ANALYSIS_PLAN.md) |
| Original numerical checks | [Cloud verification record](audit/numerical-checks.log) |

The [original cloud diagnostic](audit/research-final.log) records a missing historical Choi output and the three Ma input tables flagged by the changed-asset check. The [source inventory](PUBLIC_SOURCES.md) records per-file URLs and checksums.

## Local integration check

All seven Ma receipts and their 18 outputs verified. Restoring the historical Choi outputs from their published checksum lock cleared that diagnostic. The [research registry](../../analysis/research/registry.json) binds the marker list and gene intervals to the [S1 track receipt](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/receipt.json) and the Figure 7 pixel measurements to the [S4 readback receipt](../../analysis/research/runs/m2_ma_2025_s4_fig7_v1/receipt.json). Each table matches its frozen input digest and the original Git blob at the recorded execution revision.

| Frozen input | Role | SHA-256 |
|---|---|---|
| [intervals_v1.tsv](source/intervals_v1.tsv) | mm10 gene-body spans used to summarize chromatin signal | `5d0be8d31ab5b75e5985ff4ca0dbeb7b6fa2bed1c2fbc97fd5b09d5bee9ff0a1` |
| [marker_sets_v1.tsv](source/marker_sets_v1.tsv) | Gene lists used for the chromatin and RNA comparisons | `36c494a4cfd77808b900f15462911b2f06ef6cd9cf0164fb45b97e60e4f00823` |
| [fig7_pixel_readback_v1.tsv](source/fig7_pixel_readback_v1.tsv) | Calibrated pixel measurements for the published Figure 7 readback | `ff6eb6ef61b1770169443025f5554ef50649dab8f11878c2ca5a9864e54a424c` |
