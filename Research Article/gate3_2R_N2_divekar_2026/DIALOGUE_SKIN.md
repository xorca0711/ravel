# Skin transcript changes in atopic dermatitis

**Di26-P01 · Q7 · 26 December 2026 · Exploratory public-data reanalysis**

[Five-page report](../../analysis/research/runs/dv26_adplates_v1/Divekar_skin.pdf) · [Fifteen figures](../../analysis/research/runs/dv26_adplates_v1/Divekar_figures.pdf) · [Complete report](../../analysis/research/runs/dv26_adplates_v1/Divekar_integrated_report.pdf) · [Plan and search](DIALOGUE_SKIN_PLAN.md) · [Previous phases](DIALOGUE_FOLLOWUP.md)

**Follow-up.** The [comparison with Tan et al.](DIALOGUE_TAN.md) tests whether the WTAP difference persists after matching visits, changing normalization and varying how each donor contributes. [Figure 16](../../analysis/research/runs/dv26_tanplot_v1/Di26_F16.pdf)

**WTAP RNA did not rise alongside the inflammatory transcripts in most paired samples.** In 8 of 10 donors, keratinocytes from lesional skin contained a lower relative abundance of WTAP RNA than those from nonlesional skin. S100A9 rose in 9 and SERPINB3 in all 10. The spatial and longitudinal data offer little support for using WTAP RNA alone to infer local exposure or clinical change. Whether WTAP activity during a flare helps establish a lasting cellular state remains unresolved.

## Why these three comparisons?

The [Divekar preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/) links RNA methylation machinery to the establishment of DNA silencing in other human cell systems. The skin question is whether earlier inflammation could leave keratinocytes with an altered capacity for barrier repair. The three comparisons describe transcript abundance in active disease and across visits. A change in WTAP transcript abundance is neither necessary nor sufficient evidence that the writer complex has changed activity.

[Tan et al., Fig. 5a](https://www.jidonline.org/article/S0022202X23031135/pdf#page=7) used **GSE193309**, the source for 8C, to examine co-expression of WTAP with S100A9 and SERPINB3. Their [primary keratinocyte results](https://pubmed.ncbi.nlm.nih.gov/38029838/) motivate the panel. A correlation among samples, an intervention in culture and a change within a person have different interpretations. The [GENAD abstract](https://pubmed.ncbi.nlm.nih.gov/36496193/) reports substantial variation by individual and skin site alongside relative temporal stability. The released matrix contains 339 columns, including 227 AD biopsies. The article describes a larger collection.

An additional search on 26 December 2026 used “36496193 Gentofte atopic dermatitis site variation clinical severity transcriptome temporal FLG variation mini punch results”, “37312623 spatial stromal fibroblasts COL6A5 TD lesional AD Mitamura results” and “WTAP atopic dermatitis WTAP decrease filaggrin conflicting expression m6A 2025 2026 skin lesions keratinocytes”. The search also identified [dendritic-cell work, abstract and co-culture results](https://pubmed.ncbi.nlm.nih.gov/41297667/) supporting the plausibility of an immune contribution to altered keratinocyte behavior. Our neighborhood scores cannot test that pathway. The [prospective note](DIALOGUE_SKIN_PLAN.md) records the initial search. No claim of independent validation is made.

## 8A · What changes inside captured keratinocytes?

[Figure 12](../../analysis/research/runs/dv26_adplates_v1/Di26_F12.pdf) · [Figure 15](../../analysis/research/runs/dv26_adplates_v1/Di26_F15.pdf) · [Library checks](../../analysis/research/runs/dv26_adcells_v1/libraries.tsv) · [Cell proportions](../../analysis/research/runs/dv26_adpairs_v1/composition.tsv) · [Contrasts](../../analysis/research/runs/dv26_adpairs_v1/transcripts.tsv) · [State weighting](../../analysis/research/runs/dv26_adpairs_v1/standardization.tsv) · [Depth checks](../../analysis/research/runs/dv26_addepth_v1/sensitivity.tsv)

**Qualification.** Of eleven AD donors in the 3′ panel of [GSE204762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204762), P8 had a lesional sample only. The remaining 31 libraries passed subject, channel, lesion, barcode, feature and raw count checks. They contain 213,629 cells including 85,785 keratinocytes. The 27 additional paired files supplement four previously inspected files. [The atlas, Fig. 2](https://www.nature.com/articles/s41467-026-69587-7) describes altered differentiation, motivating a comparison that holds the distribution of shared keratinocyte states constant.

**Measurement.** Sum target and total unique molecular identifiers (UMIs) over captured cells within each donor, site and population. Include cornified keratinocytes in the primary keratinocyte group. Take the difference between lesional (LS) and nonlesional (NL) log₂(1 + counts per million UMIs), requiring at least 20 cells per site. Here and throughout, medians summarize paired donor differences. Each individual contributes once.

| Keratinocyte RNA | LS − NL median | Higher in LS | Median among shared states | Median with fixed weights |
|---|---:|---:|---:|---:|
| WTAP | −0.58 | 2/10 | −0.71 | −0.65 |
| FLG | −2.25 | 4/10 | +0.41 | +0.01 |
| KRT1 | +1.17 | 8/10 | +1.12 | +0.58 |
| S100A9 | +7.08 | 9/10 | +7.07 | +7.22 |
| SERPINB3 | +5.59 | 10/10 | +5.39 | +4.97 |

**Cell composition and weighting.** The median paired changes in captured epithelial, immune and stromal fractions were +13.61, +4.87 and −9.85 percentage points. Medians need not sum to zero. Sampling can change these proportions. Within keratinocytes, each pair shared five to seven fine labels with at least 20 cells on both sides. Restricting both sides to these states changes which cells are included. The final column applies the same weights to each side, using the mean of the two state-specific RNA fractions for each donor. The fixed-weight WTAP difference was negative in nine donors at both cutoffs. The median was −0.65 with 20 cells per state and −0.66 with 100.

**Sampling checks.** For WTAP, pooling and equal piece weighting both gave a median difference of −0.58. Omitting each donor in turn gave medians from −0.77 to −0.39. Restricting to shared named body regions gave −0.77 in nine pairs. The location “other” for P9 is too ambiguous to establish anatomical matching. Only one donor had at least 20 cornified keratinocytes at both sites, so the cornified group alone is poorly resolved.

**Post-result check.** A drop in relative WTAP RNA could reflect rising total RNA. In the same eight donors, captured WTAP UMIs per keratinocyte and the proportion of cells with detectable WTAP also decreased. The median changes were −0.16 UMI per cell and −5.08 percentage points. Total captured UMIs per cell increased in eight donors. This weakens a simple denominator explanation. Capture efficiency and RNA content can affect all three measurements. None measures absolute RNA in an intact cell.

**Why FLG needs special caution.** Retaining only shared states kept a median 99% of cells per site but excluded a median 65.8% of FLG UMIs in lesions and 64.9% at nonlesional sites. Less than 0.5% of WTAP UMIs were excluded at the median in each site type. The large change for FLG occurred when restricting the cells, before fixing the weights. Treat the fixed-weight estimate as a narrower comparison that loses much of the FLG signal. It cannot establish recovery of terminal differentiation.

## 8B · Is the local signal tied to neighboring tissue?

[Figure 13](../../analysis/research/runs/dv26_adplates_v1/Di26_F13.pdf) · [Spatial eligibility](../../analysis/research/runs/dv26_adcheck_v1/spatial_checks.tsv) · [Sections](../../analysis/research/runs/dv26_adspace_v1/sections.tsv) · [Paired estimates](../../analysis/research/runs/dv26_adspace_v1/spatial.tsv)

**Qualification.** Thirteen processed AD sections passed the filtered matrix, position, tissue and marker checks in [GSE197023](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE197023). The nonlesional section for donor 4 has [no processed archive](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM5907087), leaving six donors. Each section supplies one correlation per patient and site. Spots within the section are dependent.

**Measurement.** A spot needed 500 UMIs and at least two adjacent spots with that depth. Select epithelial marker abundance in the upper third of eligible spots within each section. The markers are KRT5, KRT14, KRT10, DSG1 and KRT2. For each selected spot compare target CPM with the average marker CPM of its immediate neighbors. Immune markers are PTPRC, CD3D, CD3E, LST1 and TYROBP. Stromal markers are COL1A1, COL1A2, COL3A1, DCN and LUM. The three marker sets exclude all five targets. Partial rank correlations adjust for the central spot's three marker sums, library depth and neighbor count. The two-hop check recomputes spot eligibility using that outer ring. The raw and adjusted coefficients, number of spots and detection counts are in the section table.

| Transcript | Median paired LS − NL, log₂(1 + CPM) | Donors higher in LS | Median adjusted ρ with adjacent immune RNA in LS | With stromal RNA in LS |
|---|---:|---:|---:|---:|
| WTAP | −0.18 | 1/6 | +0.011 | +0.028 |
| FLG | −0.83 | 2/6 | +0.003 | −0.089 |
| KRT1 | +0.37 | 5/6 | −0.060 | −0.032 |
| S100A9 | +6.84 | 6/6 | +0.019 | −0.192 |
| SERPINB3 | +5.73 | 6/6 | +0.040 | −0.082 |

LS means lesional and NL means nonlesional. For abundance, sum target and total counts across selected spots within a section before normalization. For the neighborhood estimates, use donors with two defined correlations. SERPINB3 has four such donors. The remaining genes have six. The difference of two medians can differ from the median paired difference.

**Review.** WTAP showed little consistent relation to adjacent immune or stromal marker RNA. S100A9 was higher in every lesional sample but showed a more negative association with neighboring stromal RNA in five of six pairs. The median paired shift in adjusted ρ was −0.249. It remained negative using the top half of epithelial signals (−0.194), greater depth (−0.218) and an outer ring (−0.233). Persistence into the outer ring makes broad tissue architecture a credible alternative to a direct neighbor effect. One donor went strongly in the opposite direction. This is a pattern in mixed tissue spots, with no demonstration of cell contact or signaling direction.

## 8C · Does the expression gap track clinical improvement?

[Figure 14](../../analysis/research/runs/dv26_adplates_v1/Di26_F14.pdf) · [Visit eligibility](../../analysis/research/runs/dv26_adcheck_v1/visit_checks.tsv) · [Visits](../../analysis/research/runs/dv26_advisits_v1/visits.tsv) · [Donor changes](../../analysis/research/runs/dv26_advisits_v1/changes.tsv) · [Sensitivity](../../analysis/research/runs/dv26_advisits_v1/severity.tsv)

**Qualification.** There were 68 donor-visit labels across 29 AD participants in [GSE193309](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE193309). Two visits for AD_13 (03 and 05) had contradictory dates, EASI and SCORAD values. AD_27 lacked SCORAD at visit 01. The analysis excluded all pieces in these three visits. Twelve participants had at least two valid dates with both site types. Their eligible first-to-last intervals ranged from 98 to 382 days. The other participants do not contribute longitudinal contrasts.

**Measurement.** Within each biopsy use log₂(1 + counts per million reads assigned to genes in the released filtered matrix). Give biopsies equal weight within donor, date and site type. At each date define the gap as lesional minus nonlesional expression. Subtract the first eligible gap from the last. Correlate the 12 changes with the corresponding change in global disease severity, measured using EASI or SCORAD. Agreement across visits inside individual donors is a separate sensitivity analysis.

| Transcript | Median gap change | Higher gap | ρ with EASI change | ρ with SCORAD change |
|---|---:|---:|---:|---:|
| WTAP | +0.22 | 7/12 | −0.322 | −0.147 |
| FLG | −1.05 | 2/12 | −0.035 | +0.014 |
| KRT1 | −0.51 | 2/12 | +0.294 | +0.371 |
| S100A9 | +1.14 | 8/12 | −0.273 | −0.217 |
| SERPINB3 | +1.74 | 8/12 | −0.035 | +0.273 |

**Review.** WTAP gap changes had a modest inverse rank association with EASI change (−0.322). The coefficient was −0.147 for SCORAD, −0.255 without AD_13 and −0.482 when the gap used shared anatomical regions within each endpoint (11 donors). Matching regions within a visit allows the region to change between visits. Separate EASI coefficients for LS and NL WTAP changes were −0.308 and +0.350. Across the nine people with at least three paired dates, the median within-person EASI correlation with the gap was only −0.105. This is weak evidence for tracking severity.

The FLG gap shifted down in ten of twelve donors, including a negative median change both among the seven whose EASI fell (−1.19) and the five whose EASI rose (−0.62). The two sites contributed differently. Median changes were −0.65 in LS and +0.26 in NL. Median-ratio normalization preserved the direction of the gap shift (−1.12). FLG gap change showed nearly zero rank correlation with EASI. A lower gap means lesional expression fell relative to nonlesional expression. It does not necessarily imply a widening absolute gap. Site substitution, biopsy composition and local severity remain credible explanations. These participants were followed across visits without a common intervention in this comparison. A falling global score does not document recovery of the sampled site.

## Overall decision

The main result is a separation between WTAP transcript abundance and the inflammatory transcripts measured alongside it in active disease. The expected simple positive association is weak in these paired comparisons. At the same time, sparse sampling of differentiated states substantially changes the apparent barrier signal. The next informative question is whether WTAP protein or RNA modification in the relevant keratinocyte states tracks restoration of barrier function across resolution. Prior lesion identity, documented recovery and a common later challenge remain necessary to test the original inflammatory-memory question. None of the three datasets provides that sequence.

## Reproduction

The studies and tissue labels are separate. The five targets carried forward from Phase 5 were visible before this analysis. Columns of the spatial and clinical summaries share observations across sensitivity rules. No formal hypothesis tests or significance thresholds were applied. The analysis used the existing Ravel research runner, the prior Python environment and local public GEO inputs.

| Task | Frozen design | Script | Receipt |
|---|---|---|---|
| 8B–C qualification | [Design](Di26.adcheck_v1.json) | [Code](dialogue_ad_sources.py) | [Record](../../analysis/research/runs/dv26_adcheck_v1/receipt.json) |
| 8A libraries | [Design](Di26.adcells_v1.json) | [Code](dialogue_ad_cells.py) | [Record](../../analysis/research/runs/dv26_adcells_v1/receipt.json) |
| 8A paired comparisons | [Design](Di26.adpairs_v1.json) | [Code](dialogue_ad_pairs.py) | [Record](../../analysis/research/runs/dv26_adpairs_v1/receipt.json) |
| 8A post-result check | [Design](Di26.addepth_v1.json) | [Code](dialogue_ad_depth.py) | [Record](../../analysis/research/runs/dv26_addepth_v1/receipt.json) |
| 8B regional associations | [Design](Di26.adspace_v1.json) | [Code](dialogue_ad_space.py) | [Record](../../analysis/research/runs/dv26_adspace_v1/receipt.json) |
| 8C repeated biopsies | [Design](Di26.advisits_v1.json) | [Code](dialogue_ad_visits.py) | [Record](../../analysis/research/runs/dv26_advisits_v1/receipt.json) |
| Publication figures | [Design](Di26.adplates_v1.json) | [Code](dialogue_ad_plates.py) | [Record](../../analysis/research/runs/dv26_adplates_v1/receipt.json) |

Use the [earlier source instructions](DIALOGUE_AUDIT.md#reproduction-notes) and supply the individual GSE204762 GSM supplementary files named in the [single-cell manifest](Di26.adcells_v1.json). Only the ten donors with both sites enter that manifest. The earlier four-library audit is preserved. Study IDs, input paths, code and output hashes are recorded for each execution. [Independent arithmetic checks](verify_ad_skin.py) cover library totals, pooling, standardization, spatial support, visit order, donor changes and severity coefficients. The four new figures have editable SVG, vector PDF and 300-dpi PNG versions in the [gallery](DIALOGUE_FIGURES.md).
