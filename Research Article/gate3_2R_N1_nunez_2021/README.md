# Nuñez et al. (2021) — Genome-wide programmable transcriptional memory by CRISPR-based epigenome editing

**Gate 3 · second round · N1** · [Cell paper](https://doi.org/10.1016/j.cell.2021.03.025) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
When the same transient silencing signal ends, why do some genes stay silent?
DYNC2LI1 and LAMP2 remained repressed over the published follow-up.
MYL6 was initially silenced, then most of the population expressed it again.
Following descendants of an initially silent clone asks a different question:
how often does silence persist among cells selected for having responded?
```

The study follows endogenous reporters after a pulse, tracks selected clones for longer periods, and asks whether repression survives differentiation. A change in the fraction of silent cells could arise through reactivation, differential growth, or differential survival. The published reporter curves alone cannot distinguish these histories.

## Ravel analyses and results

All six targeted genes showed lower RNA abundance in the corresponding comparisons across the 26 deposited HEK293T libraries. The chromatin replay found day-30 H3K9me3 enrichment at HIST2H2BE and higher promoter methylation at CLTA and DYNC2LI1. None of the five Figure 5 reporters crossed the released growth screen’s depletion threshold. These observations narrow the molecular explanation at specific loci while leaving individual reporter-cell histories unresolved. [Stage results](RESULTS.md) · [Literature context](LITERATURE.md)

![Target RNA abundance recalculated from the deposited count matrices](../../analysis/research/runs/nu21_rna_v1/rna.png)

**Figure.** Each panel shows a comparison calculated from one of the two deposited GSE168012 count matrices. The flow trajectories and clone denominators have their own published-panel readbacks in the gallery. [Plotted comparisons and source values](FIGURES.md) · [Generating script](rna_v1.py)

## Data, methods, and open questions

The RNA unit is a library. Chromatin tracks and CpG calls describe the sampled populations. Published Figure 5F–H reports percent of gated cells off across cultures. Recovering the original flow measurements and gates would allow a direct test of the three-locus trajectories. Distinguishing reactivation from population selection would additionally require information on the same cells or descendants over time. [Source inventory](../../analysis/research/runs/nu21_validation_v1/sources.tsv) · [Stage ledger](../../analysis/research/runs/nu21_validation_v1/STAGE_STATUS.tsv) · [Reproducibility](REPRODUCIBILITY.md) · [Original plan](ANALYSIS_PLAN.md) · [Evidence index](EVIDENCE.md)
