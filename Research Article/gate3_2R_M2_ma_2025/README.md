# Ma et al. (2025) — Nutrient-driven histone code determines exhausted CD8⁺ T cell fates

**Gate 3 · second round · M2** · [Science paper](https://doi.org/10.1126/science.adj3020) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
CD8 T-cell exhaustion · nutrient source → nuclear acetyl-CoA → histone acetylation
  ├─ Effector cells · greater acetate contribution | ACSS2 associated with p300
  ├─ Exhausted cells · greater glucose contribution via citrate | ACLY with KAT2A
  │    ACLY loss → acetylation ↑ at Tcf7 (progenitor), ↓ at Il10 (terminal)
  └─ Tumor control across two mouse models
       ├─ B16 · nuclear ACSS2 → larger progenitor fraction, more IFNγ⁺TNF⁺ cells,
       │        slower tumor growth
       └─ MC38 · ACLY inhibition + PD-L1 blockade vs. blockade alone
                 → higher CD8 density, similar progenitor fraction, smaller tumors

Implication → Nutrient use can bias the gene programs available during exhaustion.
              Better tumor control accompanied shifts in subset frequency or density.
```

As ACSS2 declined during exhaustion, tracing showed a shift in the carbon contributing to histone acetyl groups. Tracing, nuclear protein-association assays and chromatin maps support different links in the model. The tracer measured bulk histones and leaves the carbon source at any single locus unresolved. [Ma et al., Figs. 3F–J, 4B–E and 5–7](https://doi.org/10.1126/science.adj3020)

## Ravel analyses and results

In twelve deposited B16-GP33 tracks, *Tcf7* had higher relative signal with nuclear ACSS2 than with vector control for H3K27ac, H3K9ac and H4 acetylation. *Bach2* and *Havcr2* varied by mark. In a separate culture experiment, *Tcf7* signal rose and *Il10* fell with sgAcly across the three marks. Four pooled bulk RNA columns also showed higher *Tcf7*, *Id3* and *Slamf6*, with lower *Ccr7*. [Stage results](RESULTS.md)

## Data and methods

Ravel measured relative whole-gene signal in author-processed chromatin tracks and compared expression across four pooled bulk RNA columns. Each chromatin point represents a track from pooled cells. Independence of the two tracks per arm and mark is uncertain. Track calibration and the original differential-region coordinates were unavailable. The separate MC38 single-cell deposit supplies context. [Public sources](PUBLIC_SOURCES.md) · [Reproducibility](REPRODUCIBILITY.md) · [Frozen source-table registrations](EVIDENCE.md#local-integration-check)

## Interpretation and open questions

Higher pooled *Tcf7* RNA and acetylation could reflect changes within cells, selective survival or expansion of progenitors, or a combination. Following descendants from a known starting state would distinguish terminal-cell conversion from changes in the mixture of recovered cells. The MC38 density and fraction measurements show why this distinction matters for tumor control. [Treatment comparisons](RESULTS.md) · [Literature context](LITERATURE.md)

## Figures and supporting documentation

[Figure gallery](FIGURES.md) · [Source tables, scripts and run receipts](EVIDENCE.md) · [Analysis plan](ANALYSIS_PLAN.md)

![Relative H3K27ac signal at selected gene bodies in B16-GP33 CD8 TIL pools](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/H3K27ac.png)

Each point represents one deposited track from pooled B16-GP33 CD8 T cells. The gallery identifies six deposited-data figures and one readback of the published Figure 7 group means. [Track values](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/interval_signal.tsv) · [Generating script](replay_v1.py) · [Run receipt](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/receipt.json)
