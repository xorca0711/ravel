# Nuñez et al. (2021) — Genome-wide programmable transcriptional memory by CRISPR-based epigenome editing

**Gate 3 · second round · N1** · [Cell paper](https://doi.org/10.1016/j.cell.2021.03.025) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
Transient CRISPRoff → promoter DNA methylation → gene silencing
  ├─ Cell division · CLTA initially off → 38/39 clones still off at 15 months
  ├─ Promoters without annotated CpG islands
  │    ├─ DYNC2LI1, LAMP2 → silencing through day 30
  │    └─ MYL6 → early silencing and methylation → reporter recovery by day 30
  ├─ Differentiation · CD81-off stem cells → persistent repression in neurons
  └─ Reversibility · targeted demethylation → restored expression

Implication → A transient signal can outlast cell division and differentiation.
              The locus helps determine whether the silent state persists.
```

The CLTA follow-up spans roughly 450 divisions of clones selected for initial silencing. The genome-wide growth screen measures the fitness consequences of repression across targets. Only the longitudinal reporters distinguish persistence from an initially successful response. [Nuñez et al., Figs. 1L, 3, 4, 5E–I and 7A–E](https://doi.org/10.1016/j.cell.2021.03.025)

## Ravel analyses and results

All six targeted genes showed lower RNA abundance in the corresponding comparisons across the 26 deposited HEK293T libraries. The chromatin replay found day-30 H3K9me3 enrichment at HIST2H2BE and higher promoter methylation at CLTA and DYNC2LI1. None of the five Figure 5 reporters crossed the released growth screen’s depletion threshold. These observations narrow the molecular explanation at specific loci while leaving individual reporter-cell histories unresolved. [Stage results](RESULTS.md) · [Literature context](LITERATURE.md)

## Data and methods

Ravel compared target RNA across 26 HEK293T libraries in the two GSE168012 count matrices. The RNA unit is one library. Histone tracks and CpG calls summarize cell populations. For the reporter time course, the available source was the published percentage of gated cells off in Fig. 5F–H. [Library key](rna_libraries.tsv) · [Source inventory](../../analysis/research/runs/nu21_validation_v1/sources.tsv) · [Reproducibility](REPRODUCIBILITY.md)

## Interpretation and open questions

MYL6 expression recovered in the population. Reactivation within silent cells and preferential expansion of cells that expressed MYL6 could both produce that trajectory. Original flow events and gates would test the reported fractions. Distinguishing the two histories requires following the same cells or descendants over time. [Literature context](LITERATURE.md) · [Stage ledger](../../analysis/research/runs/nu21_validation_v1/STAGE_STATUS.tsv)

## Figures and supporting documentation

[Figure gallery](FIGURES.md) · [Source tables, scripts and run receipts](EVIDENCE.md) · [Analysis plan](ANALYSIS_PLAN.md)

![Target RNA abundance recalculated from the deposited count matrices](../../analysis/research/runs/nu21_rna_v1/rna.png)

Each panel shows a comparison recalculated from deposited RNA counts. The gallery also identifies the flow trajectories and clone counts read from published panels. [Counts and CPM by library](../../analysis/research/runs/nu21_rna_v1/target_libraries.tsv) · [Generating script](rna_v1.py) · [Run receipt](../../analysis/research/runs/nu21_rna_v1/receipt.json)
