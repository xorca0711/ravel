# Nuñez et al. (2021) — Genome-wide programmable transcriptional memory by CRISPR-based epigenome editing

**Gate 3 · second round · N1** · [Cell paper](https://doi.org/10.1016/j.cell.2021.03.025) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
Can a human cell inherit a silent gene after the signal that silenced it is gone?

A brief pulse of CRISPRoff induced DNA methylation and repressive chromatin
at targeted promoters.
  ├─ Inheritance across divisions. Of 39 clones selected because CLTA was off,
  │  38 still had it off 15 months later, after roughly 450 cell divisions.
  ├─ The outcome depended on the locus. DYNC2LI1 and LAMP2 stayed off through
  │  day 30 despite lacking annotated promoter CpG islands. MYL6 gained
  │  methylation and fell silent early, then expression returned near baseline.
  ├─ Memory through differentiation. Human pluripotent cells selected for
  │  CD81 silencing retained repression as they differentiated into neurons.
  └─ Reversibility. Targeted DNA demethylation with CRISPRon restored expression
     at previously silenced loci.

A transient signal can change what daughter cells express, even across a change
in cell identity. MYL6 shows why the first drop in expression is insufficient
to predict which genes will carry that memory.
```

The genome-wide growth screen showed that silencing could affect fitness across many targets. The long-term reporters answered a different question. They measured how long particular loci stayed off, and the CLTA denominator included only clones that began silent. [Nuñez et al., Figs. 1L, 3, 4, 5E–I and 7A–E](https://doi.org/10.1016/j.cell.2021.03.025)

## Ravel analyses and results

All six targeted genes showed lower RNA abundance in the corresponding comparisons across the 26 deposited HEK293T libraries. The chromatin replay found day-30 H3K9me3 enrichment at HIST2H2BE and higher promoter methylation at CLTA and DYNC2LI1. None of the five Figure 5 reporters crossed the released growth screen’s depletion threshold. These observations narrow the molecular explanation at specific loci while leaving individual reporter-cell histories unresolved. [Stage results](RESULTS.md) · [Literature context](LITERATURE.md)

![Target RNA abundance recalculated from the deposited count matrices](../../analysis/research/runs/nu21_rna_v1/rna.png)

**Figure.** Each panel shows a comparison calculated from one of the two deposited GSE168012 count matrices. The flow trajectories and clone denominators have their own published-panel readbacks in the gallery. [Plotted comparisons and source values](FIGURES.md) · [Generating script](rna_v1.py)

## Data, methods, and open questions

The RNA unit is a library. Chromatin tracks and CpG calls describe the sampled populations. Published Figure 5F–H reports percent of gated cells off across cultures. Recovering the original flow measurements and gates would allow a direct test of the three-locus trajectories. Distinguishing reactivation from population selection would additionally require information on the same cells or descendants over time. [Source inventory](../../analysis/research/runs/nu21_validation_v1/sources.tsv) · [Stage ledger](../../analysis/research/runs/nu21_validation_v1/STAGE_STATUS.tsv) · [Reproducibility](REPRODUCIBILITY.md) · [Original plan](ANALYSIS_PLAN.md) · [Evidence index](EVIDENCE.md)
