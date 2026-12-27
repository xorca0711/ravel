# What changes with KLF loss in cavity and lung macrophages?

**Interpretation update · 26 December 2026.** The [eight revised questions](README.md) and [literature addendum](DIALOGUE_EXTENSIONS.md) link the original comparisons below to specific published precedents and proposed tests. The added sample checks establish availability only. All measured values and corrected denominators below are unchanged.

**Pe25-P01 · 25 December 2026 · exploratory results.** Four comparisons extend [Pestal et al.](https://doi.org/10.1084/jem.20240379). Previous outcomes were visible, including the direction of the Klf2 RNA change in lung. Each comparison addresses a narrower question than the proposed mechanism. The [figure guide](FIGURES.md) links all plotted data. [Source details](DIALOGUE_SOURCES.md) give the library and interval definitions.

## 1. Q1 and Q5 · Which genes follow cavity exposure?

[Roberts et al.](https://doi.org/10.1016/j.immuni.2017.10.006) separated uptake of apoptotic cells from the response to their contents. Pestal Figs. 3–5 ask how cells acquire a cavity phenotype. A receptor expressed by a recovered cell can respond to the niche without proving that a mature cell still needs KLF2 to engulf its next target.

| RNA contrast | Timd4 | Marco | Olr1 | Socs3 | Dusp1 | Ptpn6 | Tlr9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Culture minus fresh, experiment 1 | −3.34 | −0.62 | −3.05 | −1.08 | −6.64 | −1.47 | +1.08 |
| Culture minus fresh, experiment 2 | −3.95 | −0.83 | +4.07 | −0.97 | −5.41 | −1.16 | +1.80 |
| WT minus Klf2 KO, day 7 | +2.79 | +6.51 | +1.50 | +2.49 | −0.29 | +0.56 | −2.91 |
| KLF2 minus vector | +1.13 | +4.49 | +0.65 | +1.46 | +0.39 | +0.27 | −0.08 |
| GATA6 minus vector | −0.15 | +0.56 | +2.24 | +0.19 | −0.01 | −0.14 | ≈0 |

Values are differences of mean log₂(TPM + 1) within each experiment. [Inputs, day-zero effects, WT omission, author estimates and exact values](../../analysis/research/runs/pestal_dialogue_phase1_v1/contrasts.tsv) · [Figure 1](../../analysis/research/runs/pestal_dialogue_phase1_v1/clearance.png)

**The split runs through the functional categories.** Both receptors *Timd4* and *Marco* and the regulator *Socs3* fall in both culture experiments, favor WT after transfer and rise with KLF2 overexpression. The corresponding day-7 differences remain positive without the third WT (+2.50, +6.49 and +3.00). *Dusp1* falls sharply in culture but shows a small opposite difference at day 7. *Olr1* even reverses direction between culture experiments. *Tlr9* starts below 1 TPM in fresh cells and shows little response to either factor alone. Culture withdrawal is a broad environmental change. It is a poor substitute for removing KLF2 selectively from mature cells.

**Receptor competence remains plausible.** KLF2 overexpression raises *Rarg* and *Rxra* by +1.48 and +1.23, compared with +0.68 and +0.68 under GATA6. Both arms share the vector control. Their separate contrasts do not test a difference between the factors. Exogenous GATA6 contributes to the GATA6-arm RNA measurement. Native occupancy and ATRA enhancement support a possible reinforcement route. Basal receptor dependence at the onset of GATA6 induction remains unmeasured.

## 2. Q6 · Is the Klf2 increase confined to one lung library?

| Sorted LysM AMs | WT 1 | WT 2 | Klf4 KO 1 | Klf4 KO 2 |
| --- | ---: | ---: | ---: | ---: |
| Klf2 TPM | 43.73 | 51.37 | 199.49 | 159.01 |
| Klf4 TPM | 25.96 | 28.39 | 27.62 | 36.77 |

Both KO libraries exceed both controls for *Klf2*. The KO-minus-WT mean log₂(TPM + 1) difference is +1.89. Table S5 gives +1.76 after reversing its contrast, with adjusted P = 1.76 × 10⁻⁵. These calculations share libraries. Whole-gene *Klf4* RNA cannot establish recombination of the targeted allele. The sort selects cells through markers altered in Fig. 6. [Recovered TPM](../../analysis/research/runs/pestal_dialogue_phase2_v2/recovered.tsv) · [Figure 2](../../analysis/research/runs/pestal_dialogue_phase2_v2/lung.png)

**A post-injury origin reference explains little of the aggregate ranking.** [Misharin et al., Fig. 7 and Table S5](https://pubmed.ncbi.nlm.nih.gov/28694385/) found that monocyte-derived and tissue-resident AMs became more similar during late recovery. The deposited SH_B matrix provides a deliberately limited comparison to that setting. Spearman ρ was −0.008 across 10,358 joint genes. Among the 66 genes stably higher in the monocyte-derived reference by at least one log unit, 38 had the same direction in Klf4 KO cells. Of 46 genes higher in the tissue-resident reference, 22 agreed. The respective median KO differences were +0.14 and 0.00. The median across all 10,358 joint genes was +0.119, so relative to that reference the two medians are +0.02 and −0.12. The gap between the two groups is unchanged. With the all-gene median as the reference, agreement falls from 38/66 to 35/66 for the monocyte-derived group and rises from 22/46 to 30/46 for the tissue-resident group. This comparison asks where each group lies within the distribution of KO differences. It cannot identify the origin of the cells.

The all-gene median was +0.230 without KO library 1 and +0.009 without KO library 2. For the 66 monocyte-derived genes alone, omitting KO library 1 brought the uncentered median close to zero (−0.003). At the 0.5 threshold both group medians were near zero. [Reference check](../../docs/audits/2026-12-26-repository-review/README.md#rna-reference-distribution) · [Reference rows](../../analysis/research/runs/pestal_dialogue_phase2_v2/origin_reference.tsv) · [Sensitivity](../../analysis/research/runs/pestal_dialogue_phase2_v2/origin_summary.tsv)

These results weaken a specific resemblance to this late reference. A newly recruited cell, a differently selected resident cell or another mixture could behave differently. Testing compensation would require showing that KLF2 changes what the KLF4-deficient cells can do. Four bulk libraries cannot answer that question.

## 3. Q4 · Where do KLF2 and PU.1 peaks coincide?

[Gosselin et al., Fig. 4C](https://pubmed.ncbi.nlm.nih.gov/25480297/) identified KLF motifs in peritoneal PU.1 regions. Pestal Fig. 4B reports ETS motifs in KLF2 peaks. We compared actual genomic positions across the two studies. Of 6,602 KLF2 calls, 6,543 passed strict reciprocal conversion. After sequence and chromatin restrictions, 5,025 were eligible and 5,018 found a matched nonpeak window. [Eligibility counts](../../analysis/research/runs/pestal_dialogue_detail_v1/flow.tsv) · [Mapping audit](../../analysis/research/runs/pestal_dialogue_phase3_v1/peaks.tsv)

| Nearest annotated TSS | KLF2 windows with PU.1 | Matched windows with PU.1 | Difference |
| --- | ---: | ---: | ---: |
| All | 1,420 / 5,018 (28.3%) | 1,139 / 5,018 (22.7%) | +5.6 percentage points |
| Under 2 kb | 833 / 3,226 (25.8%) | 740 / 3,226 (22.9%) | +2.9 points |
| At least 2 kb | 587 / 1,792 (32.8%) | 399 / 1,792 (22.3%) | +10.5 points |

The distal difference was +10.49 percentage points across 1,792 pairs. In [Phase 5](EXTENSION_RESULTS.md#phase-5--how-much-pu1-overlap-survives-accessibility-matching), requiring positive ATAC signal on both sides in both Lavin tracks left 1,072 pairs (+4.29 points). Requiring signals within twofold in each track left 136 pairs (+2.94 points). Each filter changes which sites enter the comparison. With 136 pairs we cannot reliably distinguish a small excess from zero. The distal excess has not been shown to survive accessibility matching.

The mean over the eligible control pools was 22.2%. Because the grid begins at domain boundaries, we also required both windows to fit entirely inside their H3K4me2 domains. This post hoc restriction retained 4,543 pairs. The gap was +5.0 points overall and +9.1 points at least 2 kb from a TSS. [Paired intervals](../../analysis/research/runs/pestal_dialogue_phase3_v1/pairs.tsv) · [All strata](../../analysis/research/runs/pestal_dialogue_phase3_v1/overlap.tsv) · [Interior sensitivity](../../analysis/research/runs/pestal_dialogue_detail_v1/interior.tsv) · [Figure 3](../../analysis/research/runs/pestal_dialogue_phase3_v1/occupancy.png)

**The overall tendency is uneven at individual loci.** Across the earlier gene body plus TSS ±2 kb features, neither of the two *Gata6* intervals intersected a called PU.1 peak. Four of nine *Rara* intervals and one of five *Rarg* intervals did. The one *Rxra* overlap disappears with a central 200 bp window. The *Rarb* interval failed mapping. Those three outcomes have different meanings. Absence of a called overlap can reflect assay sensitivity or a regulatory site outside the selected feature. [Locus audit](../../analysis/research/runs/pestal_dialogue_detail_v1/loci.tsv) · [Figure 4](../../analysis/research/runs/pestal_dialogue_verify_v2/loci.png)

This prioritizes a subset of more distant regions for studying PU.1 and KLF2. Distance alone does not identify an enhancer or target. Histone marks approximate regulatory context and leave direct accessibility and peak-calling biases unresolved. Separate datasets cannot establish simultaneous occupancy, binding order, or recruitment.

## 4. Q7 · Is there a common C/EBPβ and KLF4 response?

[Dörr et al., Figs. 2–3](https://pubmed.ncbi.nlm.nih.gov/36112694/) distinguish adult Cebpb-deficient CD11b-low and CD11b-high AMs. Across 11,121 jointly eligible genes, Spearman ρ for Cebpb loss versus Klf4 loss was −0.009 and +0.018 respectively. After removing the 27 jointly measured marker-panel genes the estimates were −0.010 and +0.017. Omitting individual reference libraries gave ranges of −0.030 to +0.015 and +0.0004 to +0.028. The reference strata reuse WT controls. [Agreement and omission results](../../analysis/research/runs/pestal_dialogue_verify_v2/concordance.tsv) · [Figure 5](../../analysis/research/runs/pestal_dialogue_verify_v2/convergence.png)

**Specific traits agree despite little overall agreement.** *Car4*, *Perp* and *Cpne5* decrease across the three contrasts. *Fcgr2b* decreases after Klf4 loss but rises in both Cebpb strata. *Klf2* goes the other way, increasing after Klf4 loss and decreasing after Cebpb loss. *Pparg* is nearly unchanged after Klf4 loss (+0.06), while it falls in both Cebpb strata (−1.83 and −2.78). These comparisons concern gene-level RNA. They do not resolve PPARγ2 or C/EBPβ protein activity. [Full table](../../analysis/research/runs/pestal_dialogue_verify_v2/joined.tsv) · [Marker differences](../../analysis/research/runs/pestal_dialogue_detail_v1/markers.tsv) · [Figure 6](../../analysis/research/runs/pestal_dialogue_detail_v1/markers.png)

Requiring ≥5 TPM in all four Pestal libraries within the origin-reference intersection left 6,442 Cebpb comparison genes. Correlations remained small (−0.022 and +0.010). The origin comparison retained 6,585 genes (−0.028). This post hoc filter selects against genes lost in either group. It cannot remove differences between models. [Detection sensitivity](../../analysis/research/runs/pestal_dialogue_detail_v1/detection.tsv)

## What remains open

Q2 needs joint phenotypes and fate evidence separating Gata6-deficient survivors from cells accumulating after Klf2 loss. Q3 needs donor recovery across anatomical compartments in the same hosts. Q8 needs earlier measurements of niche signals and transcriptional responses. [Earlier evidence for these questions](DIALOGUE_FEASIBILITY.md)

No claim grades changed. The primary observations are transcriptional and positional. [Methods, correction history and arithmetic checks](DIALOGUE_SOURCES.md)
