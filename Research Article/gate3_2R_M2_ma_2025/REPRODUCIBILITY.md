# Reproducibility · Ma25-P01

The published Ravel mount at `f0d76f9645892c68428c6370c02868b88b8a7f54` lacked the requested revision. A detached isolated Git checkout fetched the explicitly named branch and resolved `32ed3cfb0f36abbca64e2bd75fc9ac3a714ae36a`. The parallel archive fallback was truncated and was replaced by hash verification against GitHub’s recursive Git tree and all 14 immutable raw blobs, followed by exact native `git ls-tree` verification. The mounted repository and frozen archived evidence were preserved. GitHub CLI login was xorca0711. Local commits used Xorca as author and committer under the CLI-verified public account email. The package was prepared locally.

## Replay

The source manifest in the bundle gives exact URLs, repository-relative destinations and SHA-256 hashes for the public deposits. The full bigWigs are intentionally retrieved from GEO. The bulk FPKM and MC38 count deposits are included in their contract paths. Use Python 3.12 with matplotlib, pyBigWig 0.3.30, NumPy, SciPy and threadpoolctl. Extract the bundle or apply its patches to the pinned repository for the governance runner. Run from the repository root after hydrating the input paths from the manifest. Use new run IDs to preserve the bundled receipts.

```bash
paper='Research Article/gate3_2R_M2_ma_2025'
for stage in s1_relative_track s2_fig5 s3_bulk s3_mc38 s4_fig7; do
  python analysis/scripts/research_gate.py preflight "$paper/${stage}_contract_v1.json" --inputs || exit
  python analysis/scripts/research_gate.py run "$paper/${stage}_contract_v1.json" --run-id "ma25_${stage}_replay" || exit
  python analysis/scripts/research_gate.py verify "analysis/research/runs/ma25_${stage}_replay/receipt.json" || exit
done
```

The standalone generating scripts may also be invoked from the bundle root, with a new output directory. The two script arguments for `replay_v1.py` are `track OUTDIR` and `rna OUTDIR`. The remaining scripts take one output-directory argument. Create that directory first. The S0 inventory works offline with the pinned JSON snapshot. Source file hashes and all run output hashes are bound by the contracts and receipts. Figures were visually inspected for labels, extent and legibility. Independent per-base extraction verified the first and last selected S1 contrasts. Independent width-weighted bin arithmetic checked all 24 S2 locus values. Independent source FPKM arithmetic checked Tcf7 and Traf4. The Fig. 7 group-mean calibration was checked against the last EV + IgG tumor-volume point.

## Evidence and checks

The bundle includes the archived and replayed S0 receipts, test output, independent value checks, repository checks, source recovery evidence and a PNG contact sheet used for visual review. It also includes the scoped Git patch series. The correct predecessor path and required initial amendment reason were supplied after the runner rejected the initial contract forms before execution. Each numerical run has a verified final receipt. Repository-level research validation encountered a missing unrelated `p001_figure1_v1_f001_d56ee41e13cd4327/descriptive-summary.json` at the pinned base. This is recorded in the verification log along with the base-scoped check.

## Source routes

- The GSM SOFT files in [source metadata](source/GSM7493083.soft) capture accession and exact public file paths. The six matched B16-GP33 mark/arm groups have two bigWigs each. The in vitro Fig. 5A cohort has 12 additional bigWigs and its own sgRNA control.
- GSE235006 deposited FPKM is normalized and summarized. ENA PRJNA984165 provides exactly four run/experiment/BioSample/GSM joins. The eight HOMER tags lack a verified join to the displayed pools.
- GSE235195 deposited feature, barcode and integer count matrices were verified for shape, unique barcodes and nonnegative counting semantics. Their relationship to the separate B16 experiment remains context only.
- The NIH manuscript, version 1 XML and published images were recovered. Attempts to acquire Supplemental 1 and 2 through PMC direct and instance routes, Europe PMC and the publisher are recorded with observed response states. The required source values and unit keys remain unresolved. [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11881194/)
