# How much of the alveolar response is shared?

Nabhan et al. · 23 December 2026 · Exploratory extensions of [Phases 1–2](DIALOGUE_RESULTS.md) and [Phases 3–4](PHASE34_RESULTS.md) · [Figures 16–19](../../../analysis/research/runs/nb3_gallery57_v1/Nb3_phase5_7.pdf)

The results separate three observations. *Slc34a2* targeting gave a small additional RNA decrease among genes whose linked chromatin lost accessibility after *Nkx2-1* deletion. During bleomycin recovery the AT2 and transitional scores changed on different schedules. *Becn1* targeting gave the largest gastric response among the selected autophagy and lysosomal targets, even though *Atg16l1* targeting produced a similar chromatin-linked RNA contrast. The mechanism behind each observation remains open.

## Coverage of the proposed work

| Question and plan | What was examined | What remains unresolved |
|---|---|---|
| [Q6 · Phase 5](Q6_PLAN.md) | NKX2-1 and CEBPA occupancy, accessibility after *Nkx2-1* deletion, joint gene set, selective RNA change after *Slc34a2* targeting, comparisons with ER stress, AT2 identity and phosphate-related transcripts | Phosphate stress assessed indirectly. No phosphate measurement, validated AT2 phosphate-stress panel or kinase activity. |
| [Q7 · Phase 6](Q7_PLAN.md) | Four separate programs in an injury time course, individual markers, co-detection, alternate selections, within-day associations and spatial proximity on six usable sections | No identification of genetically intact neighbors of a mutant clone. Two additional human sources were screened for eligibility only. |
| [Q1 · Phase 7](Q1_PLAN.md) | All 11 targets, individual gastric markers, same-plate blocks, exclusions, alternate controls, stress panels and the NKX2-1-linked subset | Editing, growth, survival, autophagic flux and within-cell coexpression remain unresolved. |

Each plan records the prior observations, primary literature, dataset roles and alternatives. Outcomes from the original screen were known at design. RNA reuses the same screen throughout Q1 and Q6. Q7's second selection was designed after seeing poor coverage in the first. These are descriptive comparisons. A linked gene, a well, a spot and a cell do not each constitute a replicated animal.

## Q6 · Is the response to Slc34a2 loss selective?

[Figure 16](../../../analysis/research/runs/nb3_gallery57_v1/Nb3_F16_chromatin.pdf) · [Track inventory](../../../analysis/research/runs/nb3_chromatin_v1/tracks.tsv) · [Locus](../../../analysis/research/runs/nb3_chromatin_v1/locus.tsv) · [Sites](../../../analysis/research/runs/nb3_chromatin_v1/sites.tsv)

1. **Occupancy.** The [UCSC mm10 RefGene](https://hgdownload.soe.ucsc.edu/goldenPath/mm10/database/refGene.txt.gz) start used here is chr5:53,049,352 (zero based). The ±1 and ±2 kb windows both overlapped NKX2-1 peaks in two controls and CEBPA peaks in three profiles. Of 12 regions assigned to *Slc34a2* by [Little et al.](https://www.nature.com/articles/s41467-021-22817-6), 12 had NKX2-1 peaks in both controls and five had CEBPA peaks in at least two of three tracks. Eleven retained NKX2-1 peaks in both *Cebpa* mutant profiles. The published assignment and the UCSC start use different offsets. A peak near a gene cannot identify the responsible enhancer.
2. **Accessibility.** In [GSE158024](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158024), six of the 12 assigned sites had accessible peaks in both controls and lower signal in both *Nkx2-1* mutants than in either control. Neither promoter window met that criterion. Mean signal increased from 6.18 to 7.60 at ±1 kb and from 5.58 to 6.23 at ±2 kb. Signal is integrated pileup per base after scaling each track to the same autosomal total. A subset of sites changed while the promoter remained accessible.
3. **Joint set.** Across [349 matched gene pairs](../../../analysis/research/runs/nb3_chromatin_v1/genes.tsv) with AT2 NKX2-1 links, 86 met the lower-accessibility criterion and 263 formed the comparison. The rule ranks two tracks per genotype. It does not establish that NKX2-1 directly regulates transcription at every site.
4. **RNA selectivity.** For each linked gene, subtract the log₂ expression change of a baseline-expression-matched unlinked gene in the same day-14 screen contrast. The gap below is the median of those differences in the 86 genes minus the median in the 263. More negative values indicate a greater relative decrease in the first group. [Full contrasts and sensitivity checks](../../../analysis/research/runs/nb3_chromatin_v1/specificity.tsv).

| Target vs plate TIGIT | Lower accessibility (86) | Remaining (263) | Gap |
|---|---:|---:|---:|
| *Nkx2-1* | −0.833 | −0.127 | −0.706 |
| *Slc34a2* | −0.178 | −0.099 | −0.079 |
| *Becn1* | −0.164 | +0.016 | −0.179 |
| *Atg16l1* | −0.161 | ≈0 | −0.162 |

The *Slc34a2* gap was −0.046 with tdTomato controls and −0.085 with joint controls. Restricting to open controls or repeated ChIP overlap gave −0.077 and −0.078. All 86 lower-accessibility sites had repeated NKX2-1 ChIP overlap, as did 251 of the 263 comparison sites. The continuous rank association between accessibility change and matched RNA change was weak (ρ = 0.072). The *Nkx2-1* calibration was much larger. Other perturbations also produced negative gaps, which weakens a specific feedback interpretation.

5. **Stress and identity alternatives.** With *Slc34a2* targeting, target RNA fell by 0.807 log₂ units. ER stress (+0.032), oxidative stress (−0.093), AT2 (−0.082) and identity (−0.075) showed smaller median changes than the transitional panel (+0.566). *Slc20a1* and *Slc20a2* increased by 0.113 and 0.195, respectively. The four stress kinase transcripts changed in mixed directions (median −0.008). *Lrrk2* decreased by 0.349 while *Nkx2-1* RNA increased by 0.134. These [RNA measurements](../../../analysis/research/runs/nb3_autophagy_v1/markers.tsv) leave phosphate stress and NKX2-1 activity unresolved. The [phosphate study](https://pubmed.ncbi.nlm.nih.gov/37139431/) and [cancer-cell mechanism](https://www.nature.com/articles/s41417-025-00928-2) motivate different explanations.

**Pooled assay context.** The [multiome key audit](../../../analysis/research/runs/nb3_multiome_v1/keys.tsv) matched 13,779 QC nuclei in [GSE247130](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE247130). This comparison deletes *Cebpa*. In [pooled profiles](../../../analysis/research/runs/nb3_multiome_v1/joint.tsv), control to mutant *Slc34a2* RNA decreased from 34.37 to 27.26 per 10,000, ±1 kb accessibility from 0.419 to 0.378, and *Nkx2-1* RNA rose from 4.57 to 4.95. There was one pool per genotype (5,753 and 8,026 nuclei). The pools cannot establish between-animal variability or reverse regulation by SLC34A2.

## Q7 · Do the four programs recover together?

[Figure 17](../../../analysis/research/runs/nb3_gallery57_v1/Nb3_F17_time.pdf) · [Sample tags](../../../analysis/research/runs/nb3_timecourse_v2/tags.tsv) · [Per-tag values](../../../analysis/research/runs/nb3_timecourse_v2/samples.tsv) · [All days and selection checks](../../../analysis/research/runs/nb3_timecourse_v2/summary.tsv)

From nine [GSE264278](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264278) matrices, 173,819 cells mapped to 62 sample tags after excluding 18,019 doublet or unassigned labels. Each condition and day had five tags except high-dose bleomycin day 14 (two). The high-dose series ends at day 14. These terminal samples are unpaired across time. Library and day effects can coincide.

**Coverage failure and amendment.** The [first selection](../../../analysis/research/runs/nb3_timecourse_v1/summary.tsv) excluded cells with any detected competing markers and yielded condition medians of only 0–8 epithelial cells under the broad gate. That version remains archived. In the [revised analysis](../scripts/dialogue_timecourse_v2.py), relative lineage enrichment used separate selection genes and competing lineage scores, at least 500 counts and two marker hits, plus an epithelial hit for epithelial selection. A tag required ten qualifying cells in the compartment. Stricter selection and omission of *Sftpb* tested sensitivity. These selections enrich for compartments and may miss injured cells that lose lineage markers.

| Compartment | RNA panel | Interpretation limit |
|---|---|---|
| AT2 | *Sftpc, Sftpd, Slc34a2, Abca3, Nkx2-1* | Surfactant and identity RNA can change with composition. |
| Transitional epithelium | *Krt8, Cldn4, Clu, Sprr1a* | Different genes can reflect different injury responses. |
| Remodeling fibroblasts | *Cthrc1, Postn, Col1a1, Acta2* | Co-detection and expression intensity can diverge. |
| Resident fibroblasts | *Plin2, Tcf21, Pdgfra, Wnt2* | A separate estimate drops *Wnt2*. Niche function is unmeasured. |

Scores summarize log(1 + counts per 10,000) within selected cells, averaged by sample tag and then summarized by the median across tags. Compare days **within a column**.

| Exposure | AT2 | Transitional | Remodeling | Resident |
|---|---:|---:|---:|---:|
| Untreated | 2.266 | 0.440 | 0.717 | 1.066 |
| Low-dose bleomycin day 14 | 1.591 | 0.699 | 1.014 | 0.552 |
| Day 28 | 1.725 | 0.835 | 0.976 | 0.803 |
| Day 42 | 2.281 | 0.724 | 0.904 | 0.850 |
| Day 63 | 2.138 | 0.621 | 0.691 | 0.879 |
| LPS day 14 | 3.159 | 0.574 | 0.805 | 1.071 |
| LPS day 42 | 2.972 | 0.529 | 0.749 | 1.102 |

**Different recovery schedules.** Between bleomycin days 14 and 42 the AT2 score rose 0.690 and resident fibroblast score rose 0.298. Removing *Wnt2* preserved the resident increase (0.687 to 1.056). The remodeling score fell 0.110. The fraction with two or more remodeling markers rose from 0.491 to 0.572, so the lower mean score cannot be interpreted as fewer remodeling cells. By day 63, resident RNA was still below the untreated value. The AT2 increase was absent over the same interval after LPS.

**What the average hides.** The transitional score changed only +0.025 from day 14 to 42. The [single-tag omission range](../../../analysis/research/runs/nb3_extension_check_v1/recovery.tsv) was −0.074 to +0.043 and the stricter selection reversed the direction. [Individual markers](../../../analysis/research/runs/nb3_timecourse_v2/genes.tsv) separated. *Cldn4* fell from 0.38 to 0.04 and *Sprr1a* from 0.14 to 0.03, while *Clu* rose from 0.99 to 1.28 and *Krt8* from 1.38 to 1.54. This cannot establish persistence of a single DATP population. [Within-day associations](../../../analysis/research/runs/nb3_timecourse_v2/within_day.tsv) also varied. AT2 versus remodeling changed from ρ = +0.90 on day 14 to −0.90 on day 42 with just five tags each.

### Is the spatial association consistent?

[Figure 18](../../../analysis/research/runs/nb3_gallery57_v1/Nb3_F18_sections.pdf) · [Section eligibility](../../../analysis/research/runs/nb3_recovery_v1/sections.tsv) · [All estimates](../../../analysis/research/runs/nb3_recovery_v1/estimates.tsv)

Six of eight [GSE234198](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234198) sections remained after the two low-capture exclusions in [Truchi et al.](https://www.nature.com/articles/s41467-025-62431-4). The analysis compared epithelial-enriched spots with *Cthrc1* or *Postn* in the first or second ring of neighboring spots, excluding the center. The adjusted rank comparison accounts for depth, epithelial and fibroblast representation, neighbor count and injury-associated RNA (*Spp1, Lgals3, Fn1*) locally and nearby.

| Adjusted first-ring AT2 vs neighboring *Cthrc1* | Young | Older a | Older b |
|---|---:|---:|---:|
| Day 14 | −0.002 | −0.084 | +0.033 |
| Day 28 | +0.091 | −0.033 | −0.128 |

The direction differed between sections. Median adjusted AT2 correlations across the six sections were −0.018 and −0.051 for first- and second-ring *Cthrc1*, and +0.014 and +0.008 for *Postn*. Adjacent fibroblast remodeling RNA showed a clearer positive association across all six sections for both markers and rings. Both genes contribute to the remodeling panel, so local clustering of that RNA is a plausible explanation.

With one young section per day an age interaction is unresolved. Taken together, the time course weakens the idea that all four programs must recover together. These mixed spots cannot establish whether feedback spreads to genetically intact AT2 cells.

**Human eligibility.** [GSE276934](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE276934) shares TMA5 with the previously analyzed human series. Three [Weeratunga IMC](https://zenodo.org/records/10930946) files (RB098_B1_F, RB108_B3_N and RB108_B3_F) had epithelial channels including ProSPC, EPCAM, KRT5 and KRT17 but no CTHRC1 label in the inspected metadata. Neither source was used as independent human validation.

## Q1 · Does the gastric response generalize across perturbations?

[Nabhan et al. (2026), Fig. 3G](https://doi.org/10.1073/pnas.2606113123)
already report the *Becn1* and *Keap1* responses in these wells. The comparison
below examines whether other perturbations share them. The authors describe
*Trp53* as a growth comparator without gastric induction. Its positive median
here (+1.272) uses a descriptive four-gene score. The scoring and statistical
criteria need reconciliation before interpreting this difference as a conflict.
[Source and measurement comparison](../../../docs/research_reviews/2026-12-27-question-rationale/README.md#a39).


[Figure 19](../../../analysis/research/runs/nb3_gallery57_v1/Nb3_F19_autophagy.pdf) · [All targets and control choices](../../../analysis/research/runs/nb3_autophagy_v1/summary.tsv) · [Coverage](../../../analysis/research/runs/nb3_autophagy_v1/coverage.tsv) · [Gene-level results](../../../analysis/research/runs/nb3_autophagy_v1/markers.tsv)

The [GSE307112](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307112) screen measures whole wells. The endpoint is the median log₂ change of *Hnf4a, Onecut2, Vsig1* and *Tff1* relative to same-plate TIGIT controls. Plate 1 had 22 reference wells and plate 4 had 24. *Slc34a2* had eight eligible RNA wells. The earlier image-matched analysis used seven.

| Rationale | Target (wells) | Gastric change |
|---|---|---:|
| Autophagy initiation | *Becn1* (4) | +2.600 |
| Autophagy initiation | *Ulk1* (4) | −0.440 |
| Autophagosome formation | *Atg16l1* (4) | +0.323 |
| Lysosomal regulation | *Tfeb* (4) | +0.009 |
| Lysosomal regulation, plate 4 | *Lamp2* (4) | +0.036 |
| ER stress | *Xbp1* (3) | +0.057 |
| ER stress | *Eif2ak3* (3) | +0.233 |
| Oxidative stress | *Keap1* (3) | +1.309 |
| Epithelial identity | *Nkx2-1* (4) | +6.277 |
| Growth comparator | *Trp53* (4) | +1.272 |
| Phosphate transport, plate 4 | *Slc34a2* (8) | −0.404 |

1. **Shared autophagy response.** All four gastric genes increased with *Becn1* targeting (*Hnf4a* +2.14, *Onecut2* +1.08, *Vsig1* +3.06, *Tff1* +5.28). *Becn1* exceeded *Ulk1, Atg16l1* and *Tfeb* in each of four [matched blocks](../../../analysis/research/runs/nb3_autophagy_v1/paired_repeats.tsv). The selected autophagy perturbations did not reproduce a common response of that magnitude.
2. **Specificity.** [Omitting one gastric gene](../../../analysis/research/runs/nb3_autophagy_v1/omissions.tsv) gave +2.136 to +3.064 and dropping one target well with fixed full-fit weights gave +2.293 to +2.840. The tdTomato and combined references gave +2.731 and +2.631. *Keap1* and *Trp53* also had elevated gastric RNA. A distinctive *Becn1* response within this comparator set leaves both Beclin-related functions and broader changes in growth or composition plausible.
3. **Stress.** The *Becn1* ER score was −0.440 and oxidative score +0.166. Across 11 targets the gastric score correlated negatively with ER RNA (ρ = −0.47) and positively with oxidative RNA (+0.61). The ER correlation was −0.38 on plate 1 excluding *Nkx2-1* and −0.07 after also excluding *Becn1*. [Correlations](../../../analysis/research/runs/nb3_autophagy_v1/correlations.tsv) share controls and depend on the selected targets. A common positive ER explanation receives little support.
4. **Lineage regulation.** The earlier broad matched *Becn1* difference was −0.024. In the accessibility-defined subset the [gap](../../../analysis/research/runs/nb3_extension_check_v1/all_targets.tsv) was −0.179, close to *Atg16l1* at −0.162 despite their different gastric responses. Loss of this RNA subset alone is a poor discriminator of the gastric phenotype. An entire well can contain separate gastric-like and AT2-like populations.

## What the comparisons change

The sharpest distinction for discussion is **which aspects of alveolar identity change together**. For Q1, similar changes in a chromatin-linked subset accompanied very different gastric responses. For Q6, selective loss was small compared with direct *Nkx2-1* targeting. For Q7, AT2 expression returned near baseline while some injury markers remained elevated. None of these comparisons demonstrates a feedback loop.

The missing discriminators differ. Q1 requires evidence that gastric and alveolar programs occur in the same edited cells with comparable target engagement. Q6 requires measurements that separate phosphate status and NKX2-1 activity. Q7 requires spatial identification of intact AT2 cells and mutant neighbors with injury context. These remain open questions.

**Verification.** [Six numerical checks](../../../analysis/research/runs/nb3_extension_check_v1/readback.tsv) covered 583 entries across the matched contrasts, gastric scores, accessibility directions, sample medians, directed neighbor counts and spatial ranks. The largest absolute discrepancy was below 7 × 10⁻¹⁵. These checks verify calculation consistency. They add no biological replicates.
