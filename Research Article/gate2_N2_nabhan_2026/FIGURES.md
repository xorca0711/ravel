# Nb3: research figure gallery

**[Ravel D · 22-page PDF](../../analysis/research/runs/nb3_standard_d_v1/Nabhan_gallery.pdf)** · [Figure standard](../../docs/guides/FIGURE_STANDARD.md) · [Display contract](standard_d_v1.json) · [Receipt](../../analysis/research/runs/nb3_standard_d_v1/receipt.json) · [Previous gallery](FIGURES_LEGACY.md)

The 19 main figures and three supplements keep the original panel coordinates, marker meanings and summaries. Technical wells can share a preparation. Links to earlier reports and source scripts document the underlying analyses.

Numbered multipanel figures from the recorded reproduction and extension
results, with 300-dpi PNG, editable SVG and PDF exports. Dense gene scatter
layers are rasterized within otherwise vector PDFs. The original source records follow the England, Cardoso and Yu study packages. The [initial figures](FIGURES_INITIAL.md)
and frozen result tables retain their original bytes.

Read the [reproduction](reports/REPRODUCTION_REVIEW.md),
[extension](reports/EXTENSION_REVIEW.md) and
[additional-analysis plan](reports/PRE_RQ_ANALYSIS_PLAN.md).
**Human S5 numeric DE is not reproduced**; see the
[source audit](reports/CONCORDANCE_AUDIT.md). Count-derived human observations
remain separate. Wells share preparations; wells and targets are not
independent biological replicate counts. Marker panels measure RNA, not
pathway activation, cell fractions, immune recruitment or fate.

**Phases 1 and 2** · [Figures 10–12](#figure-10-interferon-and-transition-markers-in-human-at2-cells) · [Three-page PDF · original](../../analysis/research/runs/nb3_gallery_v4/Nb3_phase1_2.pdf) · [Results by question](reports/DIALOGUE_RESULTS.md)

**Phases 3 and 4** · [Figures 13–15](#figure-13-epithelial-transition-scores-and-fibroblast-rna) · [Three-page PDF · original](../../analysis/research/runs/nb3_gallery34_v1/Nb3_phase3_4.pdf) · [Results by question](reports/PHASE34_RESULTS.md)

**Phases 5–7** · [Figures 16–19, four-page PDF · original](../../analysis/research/runs/nb3_gallery57_v1/Nb3_phase5_7.pdf) · [Comparison checklist and interpretation](reports/PHASE57_RESULTS.md)

**Original package:** [11-page figure atlas](figures/Nb3_complete_figure_atlas_v2.pdf).
The separate [external E5 pilot](#figure-9-external-e5-epithelial-response-pilot)
adds Figure 9; the original atlas and numerical outputs are unchanged.
Base package:
[renderer](scripts/13_publication_figures.py) and
[input/output hashes](figures/publication_v1/render_record.json).
The versioned `source_data/` directory contains all 25 plotted-value tables,
including target/control counts and technical intervals where applicable.

## Figure 1. Imaging reconstruction across focal perturbations

![Day-14 imaging contrasts](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F01_imaging.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F01_imaging.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F01_imaging.svg) · [Data](figures/publication_v1/source_data/F01_imaging.tsv)

**A–C**, day-14 organoid count, mean segmented size and bounding-box union
coverage for the unchanged 16-target focal set. Points are within-plate
standardized effects versus same-plate TIGIT; bars are unadjusted 95% OLS
intervals over technical wells. Size retains the deposited measurement scale.
CTNNB1 is an activating edit. These endpoints do not measure mature alveolar
function. Per-target sample counts and plate identities are in the data table.

## Figure 2. Source concordance and the unresolved S5 discrepancy

![Source-table concordance](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F02_source_concordance.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F02_source_concordance.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F02_source_concordance.svg) · [Target correlations](figures/publication_v1/source_data/F02_target_concordance.tsv) · [Source consistency](figures/publication_v1/source_data/F02_source_consistency.tsv)

**A–B**, source versus reconstructed NKX21 log2 fold changes, joined by exact
stable gene ID (5,136 mouse and 7,195 human source-selected genes); dashed lines
indicate equality. **C**, correlations for 200 mouse and 195 human targets;
black ticks mark medians, and vertical jitter is display only. **D**, source
up/down lists versus their own numeric logFC signs: 0/12,897 mouse and
8,987/18,976 human conflicts. This internal check is independent of Nb3's model.
Source-selected universes are not unbiased genome-wide validation sets.
The unresolved human labels and coefficients have not been repaired by guesswork.

## Figure 3. Compartment-specific marker-panel contrasts

![Fixed marker panels](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F03_fixed_panels.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F03_fixed_panels.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F03_fixed_panels.svg) · [Data and intervals](figures/publication_v1/source_data/F03_fixed_panels.tsv)

**A**, seven epithelial panels; **B**, six fibroblast panels, across 16 targets.
Values are target-minus-same-plate TIGIT/tdTomato contrasts of mean
log2(TMM CPM + 0.5), on one common signed scale. Duplicate-symbol CPM was summed
before logging. Complete definitions are frozen in the v1 contract and S7
amendment. Mitochondrial ND comprises three ND genes; PLIN2 is a single-gene
sentinel. Named marker lists are not complete pathways. Separate species
normalizations do not support a cross-species RNA abundance ratio.

## Figure 4. Epithelial identity and paired fibroblast responses

![NKX21 and target-level associations](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F04_paired_niche.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F04_paired_niche.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F04_paired_niche.svg) · [NKX21](figures/publication_v1/source_data/F04_NKX21_panels.tsv) · [AT2 association](figures/publication_v1/source_data/F04_association_1.tsv) · [Growth association](figures/publication_v1/source_data/F04_association_2.tsv)

**A–B**, NKX21 effects with technical 95% intervals: four target wells and
30 mouse/27 human references. **C–D**, chemokine versus AT2-marker or coverage
contrasts across 195 eligible targets. Rose points mark the previously
nominated NKX21, TRP53, BECN1 and KEAP1 targets; only NKX21 is labelled. No
regression or causal-mediation line is fitted. A strong focal phenotype
coexists with modest cross-target association. Neither establishes immune
recruitment or a growth-independent mechanism.

## Figure 5. Candidate state patterns and component activities

![Transition, Wnt, AT1 and component patterns](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F05_candidate_patterns.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F05_candidate_patterns.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F05_candidate_patterns.svg) · [Transition/stress](figures/publication_v1/source_data/F05_panel_A.tsv) · [Wnt/AT1](figures/publication_v1/source_data/F05_panel_B.tsv) · [SLC34A2](figures/publication_v1/source_data/F05_panel_C.tsv) · [ICA](figures/publication_v1/source_data/F05_source_ICA.tsv)

**A**, transition, interferon and hypoxia marker contrasts for NKX21, BECN1 and
CSNK2A1. **B**, Wnt/AT1 contrasts, retaining broad ELOVL1/ATP6V0E Wnt intervals
and the FZD5 counterexample. **C**, SLC34A2's marker profile. **A–C** show
technical 95% intervals, with sample counts in the source tables. **D**, signed
S6 component activities, with no ICA refit. Signs are arbitrary and require
the projections in Figure S2. Bulk patterns do not establish two trajectories
or molecular mechanisms.

## Figure 6. Receptor expression and growth context

![Receptor expression and perturbation effects](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F06_receptor_context.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F06_receptor_context.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F06_receptor_context.svg) · [Expression](figures/publication_v1/source_data/F06_receptor_expression.tsv) · [Day 7](figures/publication_v1/source_data/F06_receptor_growth_day07.tsv) · [Day 14](figures/publication_v1/source_data/F06_receptor_growth_day14.tsv)

**A–B**, receptor CPM median and interquartile range in 111 mouse/99 human
control libraries; bars summarize distributions, not confidence. **C**,
nonzero-expression frequency. **D**, coverage contrasts at secondary day 7
and primary day 14 with technical 95% intervals. Expression does not establish
receptor protein/function, and mouse bulk does not distinguish AT2 from AT1.
A small EGFR growth contrast does not establish dispensability. No DepMap or
clinical fibrosis result is inferred.

## Figure 7. Local sensitivity and paired-depth follow-up

![Local and depth sensitivity](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F07_followup_sensitivity.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F07_followup_sensitivity.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F07_followup_sensitivity.svg) · [Marker data](figures/followup_v1/source_data/F07_panel_sensitivities.tsv) · [Depth contrasts](figures/followup_v1/source_data/F07_NKX21_depth.tsv) · [Associations](figures/followup_v1/source_data/F07_depth_associations.tsv)

**A–B**, combined controls, TIGIT-only, tdTomato-only, single-marker omission
and single-target-well omission for NKX21 and SLC34A2. Lines span specification
estimates and are **not confidence intervals**. Blue/rose identify mouse/human
compartments. NKX21 has four target wells; SLC34A2 has eight, with technical
nesting retained. **C**, paired NKX21 contrasts before/after both log read depths
enter the model, with 95% technical intervals. **D**, associations across the
same 195 targets or 194 without NKX21. Read depth may be downstream of
perturbation; conditioning does not identify a direct effect. All ineligible
omission cases remain in the full sensitivity table.

## Figure 8. Hallmark context and correlation sensitivity

![Hallmark context and assumption sensitivity](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F08_hallmark_context.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F08_hallmark_context.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F08_hallmark_context.svg) · [All comparisons](figures/followup_v1/source_data/F08_all_enrichment_comparisons.tsv) · [Coverage](runs/followup_v1/hallmark_coverage.tsv)

**A–B**, 12 themes related to v1's questions, across all 16 targets per species.
This includes null Wnt results; it is not a selection of significant sets.
All 50 assessed sets remain in the tables. Rose/blue indicate up/down rank
enrichment. Dot area is 9 + 3 × min(−log10 q, 10) points squared at fixed
intergene correlation 0.01. Filled dots meet global BH q < 0.05 there; black
rings meet q < 0.05 at correlation 0.05. **C**, all 1,486 eligible comparisons
per specification; dashed lines denote q = 0.05. Threshold-passing entries
fall from 251 to six. These correlations are assumptions, not estimates from
independent biological replicates. Dot size is not biological effect size or
causal pathway activity.

Follow-up: [renderer](scripts/15_followup_figures.py), [hashes](figures/followup_v1/render_record.json), [223-check verification](reports/Nb3_followup_verification.json), [findings](reports/FOLLOWUP_RESULTS.md).

Final S3 title-layout correction: [receipt](figures/publication_v1/S03_layout_v2/layout_revision.json). Numerical values and original exports are preserved.

## Figure 9. External E5 epithelial-response pilot

![External receptor-context pilot](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F09_E5_external_pilot.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F09_E5_external_pilot.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F09_E5_external_pilot.svg) · [Report](reports/E5_EXTERNAL_FEASIBILITY.md) · [Gene contrasts](runs/E5_external_v1/gene_contrasts.tsv) · [Plotted values](runs/E5_external_v1/selected_normalized_values.tsv) · [Design/QC](runs/E5_external_v1/sample_design_qc.tsv)

**A**, target-transcript contrasts under EGFR/ERBB3 knockdown versus matched
controls, with CPM and prespecified normalization sensitivity. **B**, all six
fixed inflammatory-marker contrasts, in mean log2(CPM + 1) units; mixed gene
directions remain visible. **C**, AT2-marker detection among two control
libraries per source context at CPM ≥ 1. GSE306184 has 14 deposited libraries;
independent donors and protocol details remain unresolved. `Cyto` is the
deposited label; `IR` denotes irradiation. No uninjured knockdown exists.
No biological confidence intervals or pathway/fate conclusions are implied.
The first export clipped left labels; v2 widens the margin and preserves v1.
[Renderer](scripts/20_e5_external_figure.py), [layout revision](scripts/21_e5_layout_revision.py),
[render hashes](figures/E5_external_v2/render_record.json).

## Figure 10. Interferon and transition markers in human AT2 cells

![Within-subject AT2 associations, marker sensitivities and the second cohort](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F10_human.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F10_human.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F10_human.svg) · [Reyfman estimates](../../analysis/research/runs/nb3_human_v1/subjects.tsv) · [Habermann estimates](../../analysis/research/runs/nb3_habermann_v1/subjects.tsv) · [Sensitivity table](../../analysis/research/runs/nb3_gallery_v4/cohorts.tsv)

**A** shows 16 subjects from GSE122960. Filled circles denote donor lungs and open squares denote fibrotic explants. Each horizontal line spans the central 95% of 499 within-subject depth-matched shuffles. **B** gives equally weighted medians and subject bootstrap intervals. **C** repeats the comparison in GSE135893. Open circles mark subjects with fewer than 50 AT2 cells and diamonds indicate medians. The full-panel medians were 0.037 and 0.080. Both fell when IFITM3 was omitted. Neither cohort detected SPRR1A in the analysed cells. These measurements leave the identity and fate of transitional cells unresolved.

## Figure 11. Basal-like repair and AT2 interferon RNA

![Mouse sampling days, basal-like proportions and the day 42 and day 90 comparisons](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F11_mouse.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F11_mouse.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F11_mouse.svg) · [Samples](../../analysis/research/runs/nb3_mouse_v1/samples.tsv) · [Gene detection](../../analysis/research/runs/nb3_mouse_v1/genes.tsv) · [Within-day comparisons](../../analysis/research/runs/nb3_mouse_v1/day.tsv)

**A–B** display the mean IFN score in AT2 cells and the percentage of epithelial cells labelled Krt5 in each of 25 mouse captures. Short horizontal bars indicate medians. Days are spaced categorically and Base denotes homeostasis. **C** labels the eight day-42 samples by scRNA identifier. **D** compares the mean cell score with RNA pooled across AT2 cells before normalization. Day 42 gave ρ = −0.333 and +0.024, respectively. Day 90 had only four samples. No positive association was consistent across summaries. Dissociation removes the spatial information needed to test a local pod effect.

## Figure 12. NKX2-1-linked expression and epithelial markers

![Organoid matched-gene contrasts, promoter classes and marker profiles](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F12_binding.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F12_binding.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F12_binding.svg) · [Target profiles](../../analysis/research/runs/nb3_gallery_v4/targets.tsv) · [Matched genes](../../analysis/research/runs/nb3_binding_v1/matches.tsv) · [Well omissions](../../analysis/research/runs/nb3_binding_v1/omit.tsv)

**A** summarizes 349 gene pairs per perturbation. Each point is the median change in AT2 promoter-linked genes relative to expression-matched genes without a listed NKX2-1 site. The comparison uses TIGIT, tdTomato or both references from the same plate. Lines give the range after removing each well in turn from the TIGIT comparison. **B** separates four classes from Little et al. **C** reports median marker log₂ fold changes against TIGIT. Blue and rose show decreases and increases, respectively. Shading saturates at ±0.30 in B and ±3 in C. *Becn1* targeting increased gastric markers with a small matched difference. *Slc34a2* targeting showed a partial decrease across AT2-linked genes. Independent preparations are unknown. Binding activity and feedback remain unmeasured.

[Methods, biological interpretation and checks](reports/DIALOGUE_RESULTS.md) · [Download Figures 10–12 together · original](../../analysis/research/runs/nb3_gallery_v4/Nb3_phase1_2.pdf) · [Render record](../../analysis/research/runs/nb3_gallery_v4/receipt.json)

## Figure 13. Epithelial transition scores and fibroblast RNA

![Target support, expression differences by plate and sensitivity to matching rules](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F13_matching.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F13_matching.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F13_matching.svg) · [Matched pairs](../../analysis/research/runs/nb3_stroma_v1/differences.tsv) · [All targets by plate](../../analysis/research/runs/nb3_stroma_v1/target_gaps.tsv) · [Plate estimates](../../analysis/research/runs/nb3_stroma_v1/plates.tsv)

**A** plots target medians within plates. Rose diamonds identify the five targets examined in Figure 12. **B** shows how many eligible wells had a partner with comparable coverage but a different transition score. All seven *Slc34a2* wells matched. None of the *Becn1* or *Nkx2-1* wells did.

**C** shows differences in human fibroblast log₂(TMM CPM + 0.5) after taking medians within the higher-scoring target and then across targets in each plate. **D** compares matching rules. Adding count and mean size reduced the median CTHRC1 difference from +0.176 to +0.043. The sets of technical wells differ, so the change cannot quantify a contribution from proliferation.

## Figure 14. AT2 cells near CTHRC1-positive fibroblasts

![Human spatial map, surfactant RNA by distance, donor contrasts and alveolar composition](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F14_spatial.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F14_spatial.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F14_spatial.svg) · [Core identifiers](../../analysis/research/runs/nb3_xenium_extract_v1/crosswalk.tsv) · [Field comparisons](../../analysis/research/runs/nb3_neighborhood_v1/fields.tsv) · [Donor estimates](../../analysis/research/runs/nb3_neighborhood_v1/donors.tsv)

**A** shows the eligible interstitial lung disease (ILD) field with the most AT2 nuclei. The original annotation VUILD102MF maps to VUILD102MA in the corrected assay. Rose marks fibroblasts with detectable CTHRC1. AT2 colors show distance thirds within this field. **B** shows equal-weight donor summaries of SFTPC and SFTPD RNA across thirds. Each blue line represents one donor. The rose line joins the medians at each distance.

**C** first subtracts the far mean from the near mean within a field, then summarizes fields by core and cores by donor. The result can differ from subtracting the two medians in B. Sixteen of 20 ILD donors and four of eight controls had lower scores nearby. **D** measures percentages among AT1, AT2, transitional AT2 and proliferating AT2 labels, with its own eligibility criteria. Tied values can coincide. The median transitional AT2 difference was zero.

## Figure 15. Sensitivity of the spatial association

![Gene measurements, alternative fibroblast definitions, distance rules and shuffling checks](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F15_sensitivity.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F15_sensitivity.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F15_sensitivity.svg) · [All sensitivity estimates](../../analysis/research/runs/nb3_neighborhood_v1/summary.tsv)

**A** separates gene measurements from depth. Each gene uses log(1 + counts per 100 panel transcripts). Depth uses log(1 + total panel counts). SFTPC contributed more clearly than SFTPD. The KRT8 measurement alone cannot define a transitional cell. **B** compares CTHRC1 detection, activated fibroblast labels and proximity to any fibroblast in the included classes.

**C** shows the influence of distance definition and pathology. The median difference was −0.080 for relative thirds, −0.004 for a fixed 60 µm split and −0.313 in the nine donors with eligible fibrosis fields. **D** shuffles positive labels 99 times within each field while preserving fibroblast positions and the number of positive labels. Local injury can still explain the association. These human samples cannot establish an effect of *Nkx2-1* loss in neighboring cells.

[Methods, interpretation and open questions](reports/PHASE34_RESULTS.md) · [Download Figures 13–15 together · original](../../analysis/research/runs/nb3_gallery34_v1/Nb3_phase3_4.pdf) · [Numerical checks](../../analysis/research/runs/nb3_gallery34_v1/verification.tsv) · [Render record](../../analysis/research/runs/nb3_gallery34_v1/receipt.json)

## Figure 16. Chromatin near Slc34a2 and matched gene expression

![Accessibility at 12 sites, pooled Cebpa profiles and matched RNA differences](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F16_chromatin.png)

A compares two control and two *Nkx2-1* mutant ATAC tracks across 12 linked sites and the promoter windows. B shows the separate pooled *Cebpa* comparison. C compares linked RNA changes for 86 genes meeting the accessibility criterion and the remaining 263. D varies the reference. The *Slc34a2* gap was small compared with the *Nkx2-1* calibration.

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F16_chromatin.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F16_chromatin.svg) · [PNG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F16_chromatin.png) · [Source table](../../analysis/research/runs/nb3_chromatin_v1/specificity.tsv) · [Companion table](../../analysis/research/runs/nb3_multiome_v1/joint.tsv)

## Figure 17. Epithelial and fibroblast programs during injury recovery

![Four separate marker scores across bleomycin and LPS recovery](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F17_time.png)

A and B show AT2 and transitional RNA in epithelial-enriched cells. C and D show remodeling and resident RNA in fibroblast-enriched cells. Small marks denote sample tags. Larger summaries show medians at the sampled days. The groups are unpaired. After low-dose bleomycin the AT2 score approached the untreated value by day 42 while the transitional markers diverged.

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F17_time.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F17_time.svg) · [PNG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F17_time.png) · [Source table](../../analysis/research/runs/nb3_timecourse_v2/samples.tsv) · [Companion table](../../analysis/research/runs/nb3_extension_check_v1/recovery.tsv)

## Figure 18. Neighboring fibroblast RNA and epithelial programs

![Mouse lung section maps and section-specific rank correlations](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F18_sections.png)

A and B map the OldD28a section. C and D compare the AT2 and transitional scores against neighboring RNA across six sections before and after adjustment. The center spot is excluded from the exposure. The adjusted AT2 association with adjacent *Cthrc1* varied in direction. These spots cannot distinguish the genotype of a neighboring cell.

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F18_sections.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F18_sections.svg) · [PNG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F18_sections.png) · [Source table](../../analysis/research/runs/nb3_recovery_v1/sections.tsv) · [Companion table](../../analysis/research/runs/nb3_recovery_v1/estimates.tsv)

## Figure 19. Gastric RNA across autophagy and stress perturbations

![Gastric changes, marker panels and chromatin-linked contrasts across 11 targets](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F19_autophagy.png)

A shows the four-gene median with target-well omission ranges. B shows each gastric marker. C compares stress and epithelial programs. The color scales in B and C saturate at ±3 and ±1, respectively. D shows the TIGIT contrast and the range across three reference choices. *Becn1* and *Atg16l1* had similar accessibility-linked RNA differences but distinct gastric responses.

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F19_autophagy.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F19_autophagy.svg) · [PNG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F19_autophagy.png) · [Source table](../../analysis/research/runs/nb3_autophagy_v1/summary.tsv) · [Companion table](../../analysis/research/runs/nb3_extension_check_v1/all_targets.tsv)

## Figure S1. QC and scaling sensitivity

![QC and scaling diagnostics](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S01_QC_and_scaling.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S01_QC_and_scaling.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S01_QC_and_scaling.svg) · [Retention](figures/publication_v1/source_data/S01_retention.tsv) · [Detection](figures/publication_v1/source_data/S01_gene_detection.tsv) · [Xenome](figures/publication_v1/source_data/S01_xenome.tsv) · [Scaling](figures/publication_v1/source_data/S01_imaging_scaling.tsv)

**A**, 886 input wells, 850 mouse QC passes, 771 human passes and their 771-well
intersection; groups overlap. **B**, genes with at least one read per species;
cutoffs are 7,500 mouse and 10,000 human genes. **C**, empirical cumulative
Xenome unambiguous-read fraction with median. RNA fractions are not cell
fractions. **D**, 201 target effects per endpoint under primary versus
already-run tdTomato-excluded scaling at day 14; dashed line indicates equality.

## Figure S2. Deposited projections and budding-associated coefficients

![Source component projections and budding contrasts](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S02_source_components_and_budding.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S02_source_components_and_budding.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S02_source_components_and_budding.svg) · [Projections](figures/publication_v1/source_data/S02_ICA_projections.tsv) · [Budding](figures/publication_v1/source_data/S02_budding_source.tsv)

**A**, S7 projection z values for 23 available marker genes in ICA 5/13/17.
Only Sox9 and Tgfb3 from the five-gene Wnt panel occur in this source universe;
no full-Wnt average is inferred. **B–C**, S3 Wnt/AT1 coefficients for budding
versus controls and versus other imaged targets. Markedly different source
coefficient scales are retained on separately labelled axes. Source p/q values
remain in the table; new uncertainty is not invented. Original morphology
assignment and image segmentation have not been independently regenerated.

## Figure S3. Depth and target-influence diagnostics

![Depth and influence diagnostics](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S03_depth_and_influence.png)

[PDF](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S03_depth_and_influence.pdf) · [SVG](../../analysis/research/runs/nb3_standard_d_v1/Nb3_S03_depth_and_influence.svg) · [Depth](figures/publication_v1/source_data/S03_depth_diagnostics.tsv) · [Omissions](figures/publication_v1/source_data/S03_leave_target_out.tsv) · [Associations](figures/publication_v1/source_data/S03_associations.tsv)

**A**, marker-score versus log read-depth Spearman correlation in 99 paired
control wells, before/after plate residualization. M/H identify the score's
compartment; columns identify the depth compartment. **B**, raw AT2/chemokine
and coverage/chemokine associations, coverage-residual AT2/chemokine association,
and omission of each focal target. Open circles identify NKX21 omission.
Primary n = 195 targets; omission n = 194. These are influence checks, not
replication. Residual correlations do not identify a direct mechanism. The new
paired-depth refits are reported separately in the follow-up results.
