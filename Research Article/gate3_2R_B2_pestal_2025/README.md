# Pestal et al. (2025) — KLF family members control expression of genes required for tissue macrophage identities

**gate3_2R_B2** · Brief owner read reported 26 November 2026. Source readback and descriptive replays completed.

## Eight questions and four public-data analyses

**The clearest positional result came from comparing KLF2 and PU.1 binding.** In the lung, individual identity markers changed together even when the genome-wide responses differed. These exploratory studies reuse prior outcomes. [Detailed results](DIALOGUE_RESULTS.md) · [Six figures and source tables](FIGURES.md) · [Methods and corrections](DIALOGUE_SOURCES.md)

| Reading question | Evidence now available |
| --- | --- |
| Q1 · Does mature clearance require KLF2? | *Timd4*, *Marco* and *Socs3* track several cavity contrasts. *Dusp1* diverges. Mature-cell uptake remains untested. |
| Q2 · Do residual cells take another route? | [Han marker comparison](S4_DESIGN.md) cannot assign a route from bulk *Lyve1* or link cells across the two genotypes. |
| Q3 · Why do Gata6-deficient cells lose in competition? | [Compartment and survival evidence](DIALOGUE_FEASIBILITY.md) leaves donor redistribution and loss unresolved. |
| Q4 · Does PU.1 prime sites for KLF2? | PU.1 overlaps 28.3% of 5,018 KLF2 windows and 22.7% of matched controls. Binding order remains unknown. |
| Q5 · Does KLF2 initiate or reinforce retinoid responsiveness? | *Rarg* and *Rxra* respond to KLF2. Basal receptor dependence still requires a temporal comparison. |
| Q6 · Does KLF2 compensate after KLF4 loss? | *Klf2* reaches 159–199 TPM in the two KO libraries versus 44–51 in WT. A late origin reference shows little global agreement. Compensation and cell selection remain open. |
| Q7 · Is there a common C/EBPβ response? | Several AM markers fall in both models, while genome-wide rank correlations are close to zero across 11,121 genes. |
| Q8 · Which niche cue comes first? | Input and day 7 cannot order the earlier events. |

### From cavity exposure to binding sites

![Cavity contrasts for clearance and retinoid genes](../../analysis/research/runs/pestal_dialogue_phase1_v1/clearance.png)

The transfer comparison and the two culture experiments ask different questions about the same genes. See [phase 1](DIALOGUE_RESULTS.md) for the culture denominators and the WT omission check.

![Matched KLF2 and PU.1 overlap](../../analysis/research/runs/pestal_dialogue_phase3_v1/occupancy.png)

The overlap difference is larger at least 2 kb from a TSS. Neither mapped *Gata6* interval overlaps a PU.1 call. [See the individual loci](../../analysis/research/runs/pestal_dialogue_verify_v2/loci.png).

### Which alveolar traits remain?

![Four individual lung libraries and an independent origin reference](../../analysis/research/runs/pestal_dialogue_phase2_v2/lung.png)

Both Klf4 KO libraries have higher *Klf2* RNA despite lower expression of the five original AM markers. The external origin reference comes from a different biological setting.

![Across-model marker differences in lung macrophages](../../analysis/research/runs/pestal_dialogue_detail_v1/markers.png)

The shared decrease in *Car4*, *Perp* and *Cpne5* contrasts with opposite *Fcgr2b* and *Klf2* directions. [Genome-wide comparison](../../analysis/research/runs/pestal_dialogue_verify_v2/convergence.png)

## Published findings

```text
How do macrophages entering different organs acquire the identities each tissue needs?

Peritoneal cavity → transferred precursors acquire cavity markers over seven days.
  Klf2 loss changes which markers recovered cells acquire and reduces the contribution
  of deficient donors to large cavity macrophages in shared hosts.
Lung → Klf4 loss reduces alveolar macrophage recovery and alters the cells that remain.

Which cells occupy a tissue and which traits they acquire can both change.
Following the same entrants over time could distinguish failure to acquire a trait
from selective loss of cells that would have expressed it.
```

The day-0 and day-7 transfer experiment asks when KLF2-dependent expression emerges (Fig. 3). Native-cell binding and ectopic-expression experiments ask which loci might explain that dependence (Figs. 4–5). The lung experiments use a different KLF, macrophage population and set of comparisons (Figs. 6–7, Fig. S5 and Table S5). [Primary paper](https://doi.org/10.1084/jem.20240379)

## Ravel analyses and results

The published cavity flow panels show selective loss of large cavity macrophage representation and distinct residual phenotypes after Klf2 and Gata6 loss. The RNA reanalysis shows a larger separation in cavity marker expression at day 7, mixed locus-level evidence for KLF2 regulation, and partial correspondence to Han’s route markers. In lung, flow measured the population and competitive deficit, while RNA measured expression in recovered alveolar macrophages. [Published cavity flow readback](S0_CAVITY.md) · [Transfer and regulatory results](RESULTS.md) · [Alveolar results](S3_LUNG.md) · [Figures and source values](FIGURES.md)

## Data and methods

GSE288281 includes RNA from donor bone-marrow-derived macrophages before and after cavity transfer, an overexpression series, and sorted alveolar macrophages. GSE288282 contains native large cavity macrophage CUT&RUN, with anti-GFP and IgG paired within three mice. [RNA](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288281) · [CUT&RUN](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288282)

## Interpretation and open questions

Failure to recover a canonical cavity macrophage could reflect impaired niche sensing, poor survival or entry into a different maturation route. Day-zero precursors and the contrasting KLF2 and GATA6 perturbations constrain different explanations. In lung, both abundance and the phenotype of surviving cells can change.

[Eight discussion questions and feasible follow-up analyses](DIALOGUE_FEASIBILITY.md) connects the clearance genes to the Roberts study and asks why *Klf2* RNA rises among recovered Klf4-deficient alveolar macrophages.

## Figures and supporting documentation

[Figure gallery](FIGURES.md) · [Original source tables, scripts and run receipts](EVIDENCE.md)

![Marker counts across input and day-7 libraries from transferred macrophages](../../analysis/research/runs/pestal_gallery_counts_v1/cavity_markers.png)

The nine deposited transfer libraries show expression in recovered macrophages. Resident-cell frequencies and competitive donor shares in Figs. 1–2 are published flow measurements. [Count matrix](../../analysis/research/runs/pestal_gallery_counts_v1/cavity_estimated_counts.tsv) · [Flow source limits](S0_CAVITY.md)

[Retinoid competence, maturation routes and lung identity](LITERATURE_CONTEXT.md) · [RNA, binding and alveolar comparison handoff](ANALYSIS_PLAN.md) · [Roberts on the clearance phenotype](https://doi.org/10.1016/j.immuni.2017.10.006) · [Wang’s example of qualifying a sorted-cell RNA comparison](../gate3_10_wang_2018_ezh2/README.md)
