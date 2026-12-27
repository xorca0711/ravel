# Interferon responses and alveolar identity in the Nabhan screen

**22 December 2026 · Exploratory reanalysis of Phases 1 and 2**
[Figures 10–12](../FIGURES.md#figure-10-interferon-and-transition-markers-in-human-at2-cells) · [Three-page PDF](../../../analysis/research/runs/nb3_gallery_v4/Nb3_phase1_2.pdf) · [Plan](../DIALOGUE_ANALYSIS_PLAN.md) · [Literature and data sources](DIALOGUE_LITERATURE.md)

Two observations change the questions we can ask. First, the small association between interferon and transition markers in human AT2 cells depends appreciably on which genes contribute. Second, the strongest gastric response outside the *Nkx2-1* comparison occurred with *Becn1* targeting, whereas *Slc34a2* targeting more closely resembled the decrease in genes linked to adult AT2 NKX2-1 binding. A gastric signature alone is a poor guide to that second change.

These analyses use existing public data and previously examined outcomes. They do not change a claim grade or establish a new AT2 subset. Question numbers follow the eight-question sequence in the [plan](../DIALOGUE_ANALYSIS_PLAN.md#eight-questions-and-their-next-decisions).

## Phase 1 · Do the same cells express both programs?

### Q2 · Human AT2 cells

Nabhan Fig. 3 separates perturbations measured in whole wells. I asked whether an AT2 cell with more interferon-associated RNA also tends to have more transition-associated RNA than another AT2 cell from the same subject. [Reyfman](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE122960) supplies the human data used in Fig. S6. The original authors’ AT2 labels were used because the exact Nabhan cluster assignments are unavailable.

| Within-subject comparison | Reyfman median ρ | Habermann median ρ |
|---|---:|---:|
| Full panels | 0.037 (14/16 positive) | 0.080 (23/28 positive) |
| Above the mean of depth-matched shuffles | 0.037 | 0.067 |
| Omit IFITM3 | 0.012 (8/16 positive) | 0.020 (16/26 positive) |
| Omit KRT8 | 0.019 | −0.008 |
| Hypoxia versus transition | 0.028 | 0.053 |
| IFN versus CLDN4 | 0.021 | −0.025 |

[Cross-cohort summaries](../../../analysis/research/runs/nb3_gallery_v4/cohorts.tsv) · [Reyfman subject estimates](../../../analysis/research/runs/nb3_human_v1/subjects.tsv) · [Habermann subject estimates](../../../analysis/research/runs/nb3_habermann_v1/subjects.tsv)

**The panel largely measures a KRT8/CLU pattern.** SPRR1A was represented in each assay but detected in zero of 26,586 and zero of 9,309 analysed AT2 cells. ZBP1 was detected in 36 and 3 cells, respectively. IFITM3 was detected in 20,827 and 8,940. Omitting IFITM3 also made the remaining panel uninformative in two Habermann subjects. In Reyfman, 577 cells expressed at least two members of each panel. This requires KRT8 and CLU on the transition side. The unadjusted overlap is sensitive to RNA depth. [Detection by subject](../../../analysis/research/runs/nb3_human_v1/detection.tsv) · [Second cohort](../../../analysis/research/runs/nb3_habermann_v1/detection.tsv) · [QC flags](../../../analysis/research/runs/nb3_human_v1/quality.tsv)

**The apparent precision depends on the question.** The Reyfman full-panel median had a 95% subject bootstrap interval of 0.013 to 0.077. Omitting one subject gave 0.0364 to 0.0370. One downsampling to 1,000 UMIs per eligible cell reduced the median to 0.011 (−0.005 to 0.032). Removing cycling-marker-positive cells gave 0.038. Trimming depth and excluding PTPRC- or COL1A1-positive cells gave 0.025. The median fraction of labelled macrophages with detectable SFTPC was 92.5%, flagging ambient or engulfed RNA and possible mixing. These checks cannot quantify contamination. Adding labelled AT1 cells gave 0.037 and does not recover every cell excluded by the original annotations. [Sensitivities](../../../analysis/research/runs/nb3_human_v1/summary.tsv) · [Subject omissions](../../../analysis/research/runs/nb3_human_v1/drop_subject.tsv)

The [Habermann series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893) provided a second context after the first results were known. Of 30 named subjects, one had no labelled AT2 cells and another had two. With at least 50 AT2 cells, the median was 0.067 in 20 subjects and 0.011 without IFITM3. Fifty cells is a sensitivity cutoff, with no power claim. No matching barcode–UMI–gene-count triples were found in the annotation check. A person-level cross-study key was unavailable. Keep the two sources separate. [Subject eligibility](../../../analysis/research/runs/nb3_audit_v1/habermann.tsv) · [Exclusions](../../../analysis/research/runs/nb3_habermann_v1/excluded.tsv)

**Implication for Q2.** A weak same-cell association recurs. It gives little support for labelling an IFN–DATP population. The two panels could coexist transiently, or a broad injury response could affect the few detectable genes. Human cross-sectional RNA cannot distinguish separate trajectories from successive stages of repair. The IL-1β, tumor-niche and Defender studies remain distinct biological precedents in the [literature review](DIALOGUE_LITERATURE.md).

### Q3 · Does a larger basal-like compartment accompany more AT2 interferon RNA?

In [Niethamer GSE262927](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE262927), the median AT2 IFN score was highest at day 6 (1.146, two captures), when neither sample contained an author-labelled Krt5 cell. At day 42 the median IFN score was 0.087 and the median Krt5-labelled fraction of epithelium was 8.43%. This difference across sampling days would dominate a pooled comparison.

| Day | Labelled captures | ρ with mean AT2 score | Single-capture omission range | ρ with AT2 pseudobulk |
|---|---:|---:|---:|---:|
| 42 | 8 | −0.333 | −0.571 to −0.071 | +0.024 |
| 90 | 4 | +0.400 | −0.500 to +1.000 | −0.200 |

[Individual samples](../../../analysis/research/runs/nb3_mouse_v1/samples.tsv) · [Within-day estimates and alternatives](../../../analysis/research/runs/nb3_mouse_v1/day.tsv) · [Gene detection](../../../analysis/research/runs/nb3_mouse_v1/genes.tsv)

The day-42 association was −0.214 when estimated with Krt5/Trp63 codetection among epithelial cells and −0.429 with an epithelial denominator excluding the ciliated and secretory categories. Cell means give each AT2 cell equal weight after log normalization. Pseudobulk pools counts before normalization and gives more influence to RNA-rich cells. The result depends on that choice. Other days had fewer than four labelled samples, so their distributions are shown without correlations. Sampling location, genotype, labelling window and capture depth can differ. Krt5-labelled cells from dissociated tissue cannot be localized to persistent pods.

**Implication for Q3.** There is no consistent positive sample-level association. A highly local effect could still be diluted in whole-lung sampling. [Lu et al.](https://doi.org/10.1016/j.stem.2025.12.005) motivate the question about local inflammation. This analysis cannot assign IFN-γ, identify a source, or measure AT2 differentiation near pods.

## Phase 2 · Which perturbations resemble the loss of alveolar identity?

### Q1, Q5 and Q6 · Gastric markers and NKX2-1-linked genes

The independent reference was [Little et al., Fig. 1 and Supplementary Data 1](https://www.nature.com/articles/s41467-021-22817-6). The endpoint compares the day-14 log₂ expression change of each gene linked to an adult AT2-specific NKX2-1 site with the change of a similarly expressed gene without a listed link. A negative median means the linked genes decreased relative to their matches. The assay measures RNA in [Nabhan GSE307112](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307112). It provides no direct measurement of post-perturbation binding or activity.

| Target | Target wells / TIGIT wells | Median paired difference | Omit one well | Gastric markers | AT2 markers | Transition markers |
|---|---:|---:|---:|---:|---:|---:|
| *Nkx2-1* | 4 / 22 | −0.283 | −0.299 to −0.227 | +6.28 | −1.59 | +1.73 |
| *Becn1* | 4 / 22 | −0.024 | −0.048 to +0.004 | +2.60 | +0.09 | +0.35 |
| *Keap1* | 3 / 22 | +0.041 | +0.013 to +0.066 | +1.31 | +0.20 | −1.01 |
| *Trp53* | 4 / 22 | −0.018 | −0.043 to −0.004 | +1.27 | −0.15 | +0.14 |
| *Slc34a2* | 8 / 24 | −0.114 | −0.137 to −0.087 | −0.40 | −0.08 | +0.57 |

The last three columns give median **gene-level** log₂ fold changes against TIGIT. Earlier [panel scores](FOLLOWUP_RESULTS.md) used a different aggregation. Preparations are unidentified. The wells describe technical sensitivity, with shared controls on plate 1. *Slc34a2* was assayed on plate 4. Differences between targets therefore lack a randomized cross-plate interpretation. [Target summaries](../../../analysis/research/runs/nb3_gallery_v4/targets.tsv) · [Individual markers](../../../analysis/research/runs/nb3_binding_v1/markers.tsv) · [Omitted wells](../../../analysis/research/runs/nb3_binding_v1/omit.tsv)

**Q1.** All four gastric marker estimates increased with *Becn1* targeting, yet the broad AT2-linked shift was near zero. The change remained small with tdTomato (−0.022), the joint reference (−0.024) or a 2 kb window (−0.031). The *Nkx2-1* comparison decreased for both AT2-linked (−0.283) and AT1-linked (−0.218) genes. The *Becn1* pattern weakens a simple broad loss-of-function interpretation. A narrower regulatory change, stress or altered cell composition remains possible. Elevated hypoxia-marker RNA does not establish a stress mechanism.

**Q5.** Gastric, AT2, AT1 and transition markers can change by different amounts in a well. The contrasts support treating those readouts separately. They do not identify which programs coexist in a particular cell or establish a hierarchy among ICA components. Partial or time-limited NKX2-1 loss, reversibility, renewal and actual AT1 production remain unmeasured. This leaves [A8](../../../RQ_Specified/Retired/A8_maturation_component_at1_contribution/README.md) and [A19](../../../RQ_Specified/Retired/A19_fzd_response_reversibility/README.md) open.

**Q6.** The *Slc34a2* decrease persisted with tdTomato (−0.149), joint controls (−0.140) and a 2 kb window (−0.109). Its AT1-linked change was positive (+0.109), unlike *Nkx2-1*. This partial resemblance sharpens the question of selective AT2 maintenance. It cannot show reciprocal regulation. [Zhu et al.](https://www.nature.com/articles/s41417-025-00928-2) studied lung cancer cells. The [A23 human pilot](../../../RQ_Specified/Retired/A23_slc34a2_transition_homeostasis/reports/external_pilot_v2/RESULTS.md) did not show the anticipated broad transitional increase in its single affected subject. Phosphate handling, stress and tissue composition remain plausible explanations.

## Methods and checks

- **Linkage.** All 76,070 human author labels matched library, barcode, gene and UMI totals. The first inventory stopped at GSM3489196 because the GEO title uses an underscore where the file uses a hyphen. The [amendment](../Nb3.keys_v2.json) documents the alias. Mouse metadata required [three additional EEM prefixes](../Nb3.mousekeys_v1.json). Removing the two reporter features SiteA and SiteB reconciled UMIs and gene counts in all 123,189 labelled cells across 25 captures, including 5,263 AT2 and 1,257 Krt5-labelled cells. Eight further captures lacked author labels. [Initial coverage](../../../analysis/research/runs/nb3_keys_v2/libraries.tsv) · [Mouse supplement](../../../analysis/research/runs/nb3_mousekeys_v1/checks.tsv) · [Habermann count checks](../../../analysis/research/runs/nb3_habermann_v1/linkage.tsv)
- **Scores.** The disjoint IFN panel contained ISG15, IFIT1, IFITM3, IRF7 and ZBP1. Transition markers were KRT8, SPRR1A and CLU. Hypoxia markers were NDRG1, NDRG2, ALDOA and HILPDA. Per-cell scores average log1p counts normalized to 10,000 UMIs. Human correlations use ranked residuals after fitting log1p UMI depth separately within each subject. Shuffle ranks 499 times within library and depth strata. The median weights each subject equally. The Reyfman bootstrap resampled subjects 5,000 times. No cell-level significance tests were used.
- **Matched genes.** Link each reported gene to category b within 1 kb of the annotated TSS. Retain one unambiguous proximal class, uniquely mapped protein-coding symbols and mean log₂(CPM + 0.5) above 1.5 outside the five focal and two control groups. Exclude screened target symbols and fixed marker genes. Match nearest baseline expression with replacement within 0.1 log₂ units. Of 354 eligible AT2 genes, 349 met the caliper, using 292 distinct comparators. An unlisted gene may still be bound. [Gene pairs](../../../analysis/research/runs/nb3_binding_v1/matches.tsv) · [Per-gene contrasts](../../../analysis/research/runs/nb3_binding_v1/effects.tsv)
- **Readback.** Reconstruct human AT2 profiles independently from the transposed count buffers and barcode strings. Separate regression and rank calculations agreed within 10⁻¹². Mouse sample fractions, IFN means and ranks were recomputed from the component tables. The archived mouse count checksum, well totals and TMM effective sizes matched across the 886 input libraries and 850 eligible mouse wells. The joint-control voom fits reproduced all 47,210 fitted gene coefficients per target within 10⁻¹². Direct weighted means reproduced the same-plate TIGIT contrasts. Single-well omission keeps the original precision weights fixed. [Human arithmetic](../../../analysis/research/runs/nb3_audit_v1/human_check.tsv) · [Archive comparison](../../../analysis/research/runs/nb3_binding_v1/archive.tsv) · [Matched medians](../../../analysis/research/runs/nb3_audit_v1/binding_check.tsv)
- **Scope.** The earlier [human S5 discrepancy](CONCORDANCE_AUDIT.md) concerns chimeric fibroblast DE. Neither phase uses that table. No fibroblast response analysis, spatial inference or changes to prior evidence were made.

## Execution record

The registry identifies the article-local candidates Nb3-D1 and Nb3-D2. The source checks use [keys](../../../analysis/research/runs/nb3_keys_v2/receipt.json) and [mouse metadata](../../../analysis/research/runs/nb3_mousekeys_v1/receipt.json). Numerical runs cover [Reyfman](../../../analysis/research/runs/nb3_human_v1/receipt.json), [Niethamer](../../../analysis/research/runs/nb3_mouse_v1/receipt.json), [occupancy](../../../analysis/research/runs/nb3_binding_v1/receipt.json), [readback](../../../analysis/research/runs/nb3_audit_v1/receipt.json), [Habermann](../../../analysis/research/runs/nb3_habermann_v1/receipt.json) and the [colour gallery](../../../analysis/research/runs/nb3_gallery_v4/receipt.json). Each receipt binds the specification, source hashes, code and outputs. The display revisions preserved both numerical summaries byte for byte. The gallery uses [Ravel’s palette](../../../analysis/config/palette.json) for data marks and black serif text. The [monochrome edition](../../../analysis/research/runs/nb3_gallery_v3/Nb3_phase1_2.pdf) remains available.
