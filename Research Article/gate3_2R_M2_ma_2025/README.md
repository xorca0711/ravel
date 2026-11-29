# Ma et al. (2025) — Nutrient-driven histone code determines exhausted CD8⁺ T cell fates

**Gate 3 · second round · M2** · [Science paper](https://doi.org/10.1126/science.adj3020) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
Can access to different nutrient sources change which exhausted CD8 T-cell
states persist during a chronic response? The paper connects acetyl-CoA
metabolism to histone acetylation, gene expression and tumor control.
A shift toward a progenitor-like population could arise as existing cells
change state or as particular subsets preferentially expand or survive.
```

The paper tests parts of this chain in distinct cultures, tumor models and treatment cohorts. Its combined systemic treatment reduced tumor burden and increased CD8 T-cell density in the published group summaries. The progenitor fraction remained similar to anti-PD-L1 alone. [Assays and study context](RESULTS.md) · [Literature context](LITERATURE.md)

## Ravel analyses and results

In twelve deposited B16-GP33 tracks, *Tcf7* had higher relative signal with nuclear ACSS2 than with vector control for H3K27ac, H3K9ac and H4 acetylation. *Bach2* and *Havcr2* varied by mark. In a separate culture experiment, *Tcf7* signal rose and *Il10* fell with sgAcly across the three marks. Four pooled bulk RNA columns also showed higher *Tcf7*, *Id3* and *Slamf6*, with lower *Ccr7*. These measurements leave within-state regulation and changes in subset abundance unresolved. [Stage results](RESULTS.md)

![Relative H3K27ac signal at selected gene bodies in B16-GP33 CD8 TIL pools](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/H3K27ac.png)

**Figure.** Each point represents a deposited track from pooled cells. The gallery includes six deposited-data figures and one separately labeled readback of the published Figure 7 group means. [All seven panels, source tables, scripts, and receipts](FIGURES.md)

## Data, methods, and open questions

The chromatin comparison uses relative whole-gene signal. Unknown track calibration and missing differential-region coordinates preclude reproduction of the paper’s original differential-region analysis. The two tracks per arm and mark have uncertain pool independence. The separate MC38 single-cell deposit supplies context. Following cells from a known starting state would discriminate changes within descendants from preferential expansion or survival. [Reproducibility and sources](REPRODUCIBILITY.md) · [Original plan](ANALYSIS_PLAN.md) · [Evidence index](EVIDENCE.md)

The [integration check](EVIDENCE.md#local-integration-check) records the three checksum-verified input tables awaiting repository registration review.
