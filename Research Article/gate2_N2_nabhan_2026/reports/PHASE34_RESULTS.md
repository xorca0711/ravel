# Alveolar epithelial state and nearby fibroblasts

**22 December 2026 · Phases 3 and 4** · [Figures 13–15](../FIGURES.md#figure-13-epithelial-transition-scores-and-fibroblast-rna) · [Three-page PDF](../../../analysis/research/runs/nb3_gallery34_v1/Nb3_phase3_4.pdf) · [Design and sources](PHASE34_DESIGN.md) · [Phases 1–2](DIALOGUE_RESULTS.md)

**Q4** asks whether proliferation alone explains fibroblast remodeling. The difference in fibroblast CTHRC1 RNA between groups of organoids shrank considerably when we matched number and size as well as coverage. **Q7** asks whether an altered niche might in turn compromise nearby AT2 cells. In human lung tissue, lower surfactant RNA tended to occur in AT2 cells relatively close to CTHRC1-positive fibroblasts. The association depended on how we defined proximity. These results come from different systems and cannot jointly demonstrate a feedback loop. **Q8** still needs images that locate AT1 cells within individual budding organoids.

Numbers follow the [eight-question sheet](../DIALOGUE_ANALYSIS_PLAN.md#eight-questions-and-their-next-decisions). These were Q5, Q9 and Q11 in the original discussion. The published findings and earlier Ravel results were known before this exploratory work.

## Phase 3 · Q4 · Does comparable growth explain the fibroblast response?

[Nabhan et al., Fig. 4](https://doi.org/10.1073/pnas.2606113123) connects alveolosphere growth to fibroblast wound-response genes. Phase 1 showed how much the relationship between IFN and transition scores can depend on marker choice. Phase 2 showed that a gastric signature and lower expression of NKX2-1-linked genes can diverge. We therefore kept the epithelial programs separate and checked which perturbations could actually be compared at similar growth.

Of 886 libraries, 115 fell outside paired RNA quality control and one lacked a day-14 image. The remaining 98 controls and 672 targeted wells covered 201 targets in 203 target–plate combinations. We reconciled day-14 coverage, mean size and object count against the [A10 crosswalk](../../../RQ_Specified/Retired/A10_organoid_growth_outcome/tables/well_join.tsv). The field named `day14_area` measures mean object size. The primary match used the proportion of the well covered by organoid bounding boxes.

Within each plate we split targets with at least two repeats by median epithelial transition score. We then paired wells from different targets in the same repeat, requiring overlapping target coverage ranges, a positive score difference and a coverage difference within the plate-specific tolerance derived from TIGIT wells. The assignment maximized the number of pairs without reuse and minimized coverage differences. We froze this [match](../Nb3.matching_v1.json) before computing the [human outcomes](../Nb3.stroma_v1.json).

| Matching rule | Well pairs | CTHRC1 | PLIN2 | IFN score | Transition score |
|---|---:|---:|---:|---:|---:|
| Coverage | 259 | +0.176 | +0.116 | +0.376 | +0.381 |
| Half the coverage tolerance | 229 | +0.112 | +0.085 | +0.237 | +0.348 |
| Coverage, count and mean size | 205 | +0.043 | +0.088 | +0.248 | +0.384 |

Differences are higher minus lower transition group. Each fibroblast marker is log₂(TMM-normalized CPM + 0.5). We took the median of pair differences for each higher-scoring target within a plate, the median across those targets, then the median across four plates. The primary comparison included 67, 53, 58 and 81 technical pairs. Wells share preparations. Neither the pairs nor the targets are independent biological replicates.

* **What survived matching?** Primary CTHRC1 differences were +0.027, +0.255, +0.278 and +0.096 across the four plates. They ranged from +0.138 to +0.215 after leaving out one target at a time. ACTA2 and TAGLN differences were +0.205 and +0.092. PLIN2 also increased. The two epithelial groups differed in IFN RNA as well as transition RNA, so the fibroblast contrast cannot be assigned specifically to a transitional state.
* **What weakened?** Matching the three imaging measures left CTHRC1 differences of +0.065, +0.022, +0.351 and +0.002. The median changed from +0.176 to +0.043. Correcting for species read depth gave +0.183 and +0.094, using total library size gave +0.135 and +0.061, and weighting by lower-scoring targets gave +0.173 and +0.093. Rematching changes the included wells. Coverage is itself an outcome of perturbation, so conditioning on growth can introduce selection bias. The decrease cannot be interpreted as the fraction caused by proliferation.
* **Which targets informed this result?** All seven *Slc34a2* wells matched, with a median CTHRC1 difference of +0.341 and PLIN2 of +0.043 versus their lower-scoring partners. Only one of three *Keap1* wells matched. None of the four wells each for *Becn1*, *Nkx2-1* and *Trp53* matched. This prevents a direct comparison of the two Phase 2 phenotypes at similar growth. Removing *Nkx2-1* does not provide a separate replication.
* **Which control matters?** A common reference cancels within each pair. For the higher-scoring arm alone, CTHRC1 was +0.037 relative to TIGIT and +0.287 relative to tdTomato, which covered only 229 pairs. The absolute change against controls is a separate question. These count-based estimates leave the [human S5 discrepancy](CONCORDANCE_AUDIT.md) unresolved.

[Well eligibility](../../../analysis/research/runs/nb3_matching_v1/design.tsv) · [Tolerances](../../../analysis/research/runs/nb3_matching_v1/calipers.tsv) · [Target support](../../../analysis/research/runs/nb3_matching_v1/targets.tsv) · [All pairs](../../../analysis/research/runs/nb3_stroma_v1/differences.tsv) · [Target summaries](../../../analysis/research/runs/nb3_stroma_v1/target_gaps.tsv) · [Plate summaries](../../../analysis/research/runs/nb3_stroma_v1/plates.tsv) · [Sensitivity estimates](../../../analysis/research/runs/nb3_stroma_v1/summaries.tsv) · [Reference arms](../../../analysis/research/runs/nb3_stroma_v1/references.tsv) · [Target omissions](../../../analysis/research/runs/nb3_stroma_v1/drop_target.tsv)

## Phase 4 · Q7 · Do nearby AT2 cells differ within a lesion?

The [mouse records](../../../analysis/research/runs/nb3_spatial_labels_v1/blocks.tsv) for [GSE307128](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307128) list bleomycin for WT blocks 8 and 16 and knockout blocks 10 and 15. The paper describes AAV. No verified animal key reconciles these records or links the 8 µm bins to the published regions. The mouse comparison remains on hold pending treatment, timing, block and region provenance. No mouse was assigned a genotype from an RNA score.

We used the planned [Vannan et al. human comparison, Figs. 3–4](https://www.nature.com/articles/s41588-025-02080-x). This examines spatial association in diseased human lung. It cannot identify genetically intact neighbors of a knockout cell. The comparison complements the organoid results without independently replicating them.

### Tissue linkage and endpoints

We read the corrected [GSE250346](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE250346) Seurat count matrix with 343 probes and 1,630,319 nuclei. The H&E annotation table had 790,934 rows in 45 cores. Only 114,994 rows matched the full original IDs literally. Many prefixes changed. For each retained core, we required a unique candidate within donor and tissue microarray that matched every annotated barcode, with no reuse of that candidate. Competing partial matches were rejected. VUHD090 was linked by its unique GEO title. We kept 39 cores from 32 donors after excluding both cores of each of VUILD104, VUILD48 and VUILD105 because of ambiguous capture boundaries. Removing 77,341 rows from those donors and 41,240 overlapping annotation rows left 672,353 uniquely assigned nuclei before tissue and depth filters. This conservative exclusion also removed the listed VUILD105 nuclei.

Within each eligible pathology instance we measured the distance from each AT2-labelled nucleus to the nearest fibroblast with at least one CTHRC1 transcript. We required positive panel depth, at least two positive and two other fibroblasts, and at least nine AT2 nuclei. The near and far thirds each contain the integer part of one third of eligible AT2 nuclei. The score averages log(1 + counts per 100 panel transcripts) for SFTPC and SFTPD. We took the difference of the two means within each instance, then the median across instances in a core, cores in a donor, and donors in a cohort. We gave each donor equal final weight.

| Human tissue comparison | Donors | Lower near | Median near − far | Range after omitting one donor |
|---|---:|---:|---:|---:|
| Interstitial lung disease (ILD), distance thirds | 20 | 16 | −0.080 | −0.090 to −0.070 |
| Control tissue, distance thirds | 8 | 4 | −0.011 | −0.027 to +0.006 |
| ILD, exclude neighbors closer than 10 µm | 20 | 16 | −0.081 | −0.090 to −0.071 |
| ILD, require two CTHRC1 transcripts | 19 | 15 | −0.172 | −0.190 to −0.132 |
| ILD, activated fibroblast annotation | 20 | 15 | −0.068 | −0.076 to −0.059 |
| ILD, nearest fibroblast of any included class | 20 | 10 | −0.004 | −0.014 to +0.006 |
| ILD, fixed 60 µm split | 19 | 10 | −0.004 | −0.040 to +0.0004 |
| ILD, omit TMA5 | 10 | 8 | −0.060 | −0.070 to −0.050 |
| ILD, fibrosis annotations only | 9 | 9 | −0.313 | −0.341 to −0.299 |

The primary ILD comparison covered 28,601 AT2 nuclei in 78 fields from 25 cores, with 9,509 nuclei in each tail. Median near and far distances were 28.4 and 117.2 µm. Control tissue contributed 9,515 AT2 nuclei from 13 fields in nine cores. Different donor coverage and tissue architecture preclude interpreting these summaries as a disease effect.

**How local is the pattern?** The contrast persisted when we excluded very close neighbors and was larger in the 18 fibrosis fields, which represented only nine donors. Shuffling CTHRC1 labels 99 times among fibroblasts within each field gave a median expected difference of −0.007. The median observed difference after subtracting each field's shuffle mean was −0.062. The fixed-distance check nearly erased the association. Relative position inside an injured region remains a plausible explanation. The data give no common signaling radius.

**What changed within AT2 labels?** SFTPC showed a clearer decrease (−0.059) than SFTPD (−0.006). NAPSA was lower (−0.062), KRT8 higher (+0.061), and NKX2-1 nearly unchanged (+0.003). Panel depth was lower (−0.032 on the log scale). Raw log surfactant counts also tended lower (−0.092), while the fraction detecting either gene changed little (−0.23 percentage points). The two available IFN markers, IFIT1 and IRF7, had a median score difference of zero. This small panel cannot recover the full Phase 1 programs. KRT8 alone cannot establish a DATP state. RNA abundance does not measure secretion, regenerative capacity or a change in cell fate.

**Did the mixture change?** In 96 ILD fields, the near minus far AT2 share among AT1, AT2, transitional AT2 and proliferating AT2 labels was −0.56 percentage points. Median differences for transitional and proliferating AT2 were both zero, with substantial variation for transitional AT2. This denominator excludes KRT5-negative/KRT17-positive cells. The composition comparison uses its own eligible nuclei and cannot formally partition the RNA difference. Cell annotations may themselves depend on marker abundance. Local damage, incomplete field boundaries, density, segmentation and capture depth remain alternatives to a direct fibroblast effect.

[Probe list](../../../analysis/research/runs/nb3_xenium_keys_v2/probes.tsv) · [Core linkage](../../../analysis/research/runs/nb3_xenium_extract_v1/crosswalk.tsv) · [Exclusions](../../../analysis/research/runs/nb3_xenium_extract_v1/inclusion.tsv) · [Field inventory](../../../analysis/research/runs/nb3_neighborhood_v1/support.tsv) · [Field comparisons](../../../analysis/research/runs/nb3_neighborhood_v1/fields.tsv) · [Donor estimates](../../../analysis/research/runs/nb3_neighborhood_v1/donors.tsv) · [All sensitivity results](../../../analysis/research/runs/nb3_neighborhood_v1/summary.tsv)

## Phase 4 · Q8 · Is AT1 staining preserved near the lumen of budding organoids?

The [source inventory](../../../analysis/research/runs/nb3_spatial_labels_v1/files.tsv) lists counts, plate design, Xenome statistics and imaging measurements for GSE307112. It does not link bud and lumen masks to AT1 and AT2 staining in the same organoid. Whole-well RNA cannot distinguish dilution by an expanded bud from reduced luminal AT1 staining. This question remains open until such images and well keys are available.

## What the two phases change

A useful question for discussion is **how much of each association follows from local tissue structure**. In organoids, number and size altered the CTHRC1 comparison. In tissue, relative position gave a clearer association than a fixed radius. Testing a return effect on intact AT2 cells would require verified recipient genotypes, comparable injury and a way to establish direction over time. The proposed intracellular SLC34A2–NKX2-1 loop remains a separate hypothesis.

## Execution and verification

The [metadata audit](../Nb3.spatial_labels_v1.json), [corrected key reader](../Nb3.xenium_keys_v2.json), [extraction](../Nb3.xenium_extract_v1.json) and [neighborhood comparison](../Nb3.neighborhood_v1.json) record sources and exclusions. The first key reader failed on output handling before saving a table. Version 2 preserves its specification and corrects the writer. The [gallery](../Nb3.gallery34_v1.json) checks all matching variants against archived CPM and reconstructs the primary field distances and scores with direct Euclidean calculations. All 36 [readback checks](../../../analysis/research/runs/nb3_gallery34_v1/verification.tsv) agreed within 3 × 10⁻¹⁴. These are computational checks on shared data. No claim grade has changed.
