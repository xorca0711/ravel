# Ma et al. (2025) — Nutrient-driven histone code determines exhausted CD8⁺ T cell fates

**Gate 3 · second round · M2** · [Science paper](https://doi.org/10.1126/science.adj3020) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
Can the carbon source for histone acetylation help determine which CD8 T-cell
states persist when antigen stimulation continues?

  ├─ Nutrient use changed with cell state. Tracer experiments showed a greater
  │  acetate contribution to histone acetyl groups in effector cells and a
  │  greater glucose contribution in exhausted cells. ACSS2, which uses acetate,
  │  declined during exhaustion. ACLY supplies acetyl-CoA from citrate.
  ├─ Chromatin linked nutrient use to gene choice. Nuclear ACSS2 associated
  │  with p300, and ACLY with KAT2A. After loss of ACLY, acetylation increased
  │  at progenitor-associated genes such as Tcf7 and fell at terminal-state
  │  genes such as Il10.
  ├─ In B16 tumors, T cells with nuclear ACSS2 contained a larger progenitor-like
  │  fraction, more cells made both IFNγ and TNF, and tumor growth slowed.
  └─ In a separate MC38 model, systemic ACLY inhibition plus PD-L1 blockade
     increased CD8 T-cell density and improved tumor control relative to blockade
     alone. The progenitor fraction was similar in those two treatment groups.

Where a T cell obtains acetyl-CoA can bias the gene programs available during
exhaustion. Better tumor control can accompany either a larger progenitor
fraction or greater CD8 accumulation. Whether individual terminal cells regained
progenitor identity remains an open lineage question.
```

The isotope measurements, protein-association assays and chromatin maps address different links. Together they support a model of nutrient-dependent acetylation at particular genes. The maps do not identify which nutrient supplied an acetyl group at an individual locus. [Ma et al., Figs. 3F–J, 4B–E and 5–7](https://doi.org/10.1126/science.adj3020) · [Treatment cohorts and endpoints](RESULTS.md)

## Ravel analyses and results

In twelve deposited B16-GP33 tracks, *Tcf7* had higher relative signal with nuclear ACSS2 than with vector control for H3K27ac, H3K9ac and H4 acetylation. *Bach2* and *Havcr2* varied by mark. In a separate culture experiment, *Tcf7* signal rose and *Il10* fell with sgAcly across the three marks. Four pooled bulk RNA columns also showed higher *Tcf7*, *Id3* and *Slamf6*, with lower *Ccr7*. These measurements leave within-state regulation and changes in subset abundance unresolved. [Stage results](RESULTS.md)

![Relative H3K27ac signal at selected gene bodies in B16-GP33 CD8 TIL pools](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/H3K27ac.png)

**Figure.** Each point represents a deposited track from pooled cells. The gallery includes six deposited-data figures and one separately labeled readback of the published Figure 7 group means. [All seven panels, source tables, scripts, and receipts](FIGURES.md)

## Data, methods, and open questions

The chromatin comparison uses relative whole-gene signal. Unknown track calibration and missing differential-region coordinates preclude reproduction of the paper’s original differential-region analysis. The two tracks per arm and mark have uncertain pool independence. The separate MC38 single-cell deposit supplies context. Following cells from a known starting state would discriminate changes within descendants from preferential expansion or survival. [Reproducibility and sources](REPRODUCIBILITY.md) · [Original plan](ANALYSIS_PLAN.md) · [Evidence index](EVIDENCE.md)

The [integration check](EVIDENCE.md#local-integration-check) links the three registered source tables to the executions that used them.
