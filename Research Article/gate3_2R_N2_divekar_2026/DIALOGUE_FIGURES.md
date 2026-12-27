# Divekar extension figures

**[Ravel D · 27-page PDF](../../analysis/research/runs/di26_standard_d_v1/Divekar_gallery.pdf)** · [Figure standard](../../docs/guides/FIGURE_STANDARD.md) · [Display contract](standard_d_v1.json) · [Receipt](../../analysis/research/runs/di26_standard_d_v1/receipt.json) · [Previous gallery](DIALOGUE_FIGURES_LEGACY.md)

The PDF pairs 23 extension figures with four screen and APEX2 supplements. S1–S4 use the original tables. Figures 1–23 preserve the original coordinates and summaries. Links to earlier reports and source scripts document the underlying analyses.

[Figures 22–23 · original](../../analysis/research/runs/dv26_tenplates_v1/Di26_phase10.pdf) · [Phase 10 findings](DIALOGUE_TEN.md)

[Figures 20–21 · original](../../analysis/research/runs/dv26_recallplates_v1/Di26_recall.pdf) · [Inflammatory history and relapse](DIALOGUE_RECALL.md)

[Combined figures 1–15 · original](../../analysis/research/runs/dv26_adplates_v1/Divekar_figures.pdf) · [Integrated report](../../analysis/research/runs/dv26_adplates_v1/Divekar_integrated_report.pdf) · [Skin report](../../analysis/research/runs/dv26_adplates_v1/Divekar_skin.pdf) · [Phases 6–8](../../analysis/research/runs/dv26_publication_v1/Divekar_followup.pdf) · [Figures 8–11](#figure-8-track-agreement) · [Reproduction gallery](FIGURES.md)

The [article renderer](dialogue_publication.py) uses the repository palette and the [Nb3 publication format](../gate2_N2_nabhan_2026/FIGURES.md). Each figure has a concise caption, panel letters and labeled axes, with vector PDF, editable SVG and 300-dpi PNG versions. Dense points are rasterized where needed. [Contract](Di26.publication_v1.json) · [Receipt](../../analysis/research/runs/dv26_publication_v1/receipt.json) · [Phases 0–5](DIALOGUE_RESULTS.md) · [Phases 6–8](DIALOGUE_FOLLOWUP.md)

[Skin results and ledger](DIALOGUE_SKIN.md) · [Skin renderer](dialogue_ad_plates.py) · [Figures 12–15](#figure-12-paired-keratinocyte-expression)

[Comparison with Tan et al.](DIALOGUE_TAN.md) · [Figure 16](../../analysis/research/runs/di26_standard_d_v1/Di26_F16.pdf)

[Phase 9 results](DIALOGUE_NINE.md) · [Clinical source review](DIALOGUE_RELAPSE.md) · [Figures 17–19 · original](../../analysis/research/runs/dv26_nineplates_v2/Di26_Phase9.pdf)

## Figure 1. Where the CD55 libraries agree

![Where the CD55 libraries agree](../../analysis/research/runs/di26_standard_d_v1/Di26_F01.png)

Each point in A is a shared target. B counts positive CRISPRoff-minus-CRISPRi differences in both libraries. The dotted line shows the one-list rate standardized across mean-score deciles. C preserves disagreement for individual proteins. The APEX2 comparison comes from a separate cell line.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F01.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F01.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F01.png) · [scores](../../analysis/research/runs/dv26_screen_v1/scores.tsv) · [groups](../../analysis/research/runs/dv26_screen_v1/groups.tsv) · [adjustment](../../analysis/research/runs/dv26_screen_v1/adjustment.tsv) · [eligibility](../../analysis/research/runs/dv26_screen_v1/eligibility.tsv)

## Figure 2. Repeat RNA in the two expanded-potential groups

![Repeat RNA in the two expanded-potential groups](../../analysis/research/runs/di26_standard_d_v1/Di26_F02.png)

The family estimates in A and the individual SQuIRE assignments in B use the same RNA samples. C selects the largest linear increases at P2 within each group and checks direction in the other group. Gray marks the fraction across all LTR5_Hs assignments.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F02.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F02.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F02.png) · [family](../../analysis/research/runs/dv26_repeat_v1/family.tsv) · [loci](../../analysis/research/runs/dv26_repeat_v1/loci.tsv) · [concentration](../../analysis/research/runs/dv26_repeat_v1/concentration.tsv) · [reconcile](../../analysis/research/runs/dv26_repeat_v1/reconcile.tsv)

## Figure 3. Matched host genes and repeat accessibility

![Matched host genes and repeat accessibility](../../analysis/research/runs/di26_standard_d_v1/Di26_F03.png)

A compares covariate imbalance in standard deviation units. B reports the mean difference in nearest-gene response for matched, closely matched, and jointly increasing repeat subsets. The bars are chromosome omission ranges. C shows empirical cumulative distributions. The two drug contrasts are separate. No untreated knockout arm was available.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F03.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F03.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F03.png) · [pairs](../../analysis/research/runs/dv26_host_v1/pairs.tsv) · [balance](../../analysis/research/runs/dv26_host_v1/balance.tsv) · [host](../../analysis/research/runs/dv26_host_v1/host.tsv) · [element](../../analysis/research/runs/dv26_host_v1/element.tsv) · [anchors](../../analysis/research/runs/dv26_host_v1/anchors.tsv)

## Figure 4. Methylation gain and changing accessibility

![Methylation gain and changing accessibility](../../analysis/research/runs/di26_standard_d_v1/Di26_F04.png)

Open circles show day 0, filled squares day 10. A and B average within each line and family. In C and D each point represents an LTR5_Hs interval. The bottom right quadrant contains intervals that gained DNA methylation and lost accessibility. Some points overlap at exactly the same values.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F04.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F04.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F04.png) · [preparations](../../analysis/research/runs/dv26_pbat_v1/preparations.tsv) · [samples](../../analysis/research/runs/dv26_pbat_v1/samples.tsv) · [stages](../../analysis/research/runs/dv26_joint_v1/stages.tsv) · [joint](../../analysis/research/runs/dv26_joint_v1/joint.tsv) · [atac preparations](../../analysis/research/runs/dv26_joint_v1/atac_preparations.tsv) · [matched](../../analysis/research/runs/dv26_joint_v1/matched.tsv)

## Figure 5. Acute cytokine responses in two donors

![Acute cytokine responses in two donors](../../analysis/research/runs/di26_standard_d_v1/Di26_F05.png)

Each symbol summarizes two model repeats after within-repeat comparison with untreated controls. Lines give the observed range. The largest difference between donors concerned FLG under combined cytokine exposure. This endpoint precedes any washout.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F05.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F05.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F05.png) · [samples](../../analysis/research/runs/dv26_acute_v1/samples.tsv) · [counts](../../analysis/research/runs/dv26_acute_v1/counts.tsv) · [acute](../../analysis/research/runs/dv26_acute_v1/acute.tsv)

## Figure 6. Longitudinal biopsy availability and expression gaps

![Longitudinal biopsy availability and expression gaps](../../analysis/research/runs/di26_standard_d_v1/Di26_F06.png)

Complete pairs in A require four biopsies. B reports mean change separately for lesional and nonlesional tissue within those patients. C shows the individual change in that gap. Black lines mark medians. The horizontal range varies across transcripts.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F06.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F06.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F06.png) · [availability](../../analysis/research/runs/dv26_recovery_v1/availability.tsv) · [patient](../../analysis/research/runs/dv26_recovery_v1/patient.tsv) · [estimates](../../analysis/research/runs/dv26_recovery_v1/estimates.tsv) · [between](../../analysis/research/runs/dv26_recovery_v1/between.tsv)

## Figure 7. WTAP transcript sources in skin

![WTAP transcript sources in skin](../../analysis/research/runs/di26_standard_d_v1/Di26_F07.png)

A partitions recovered WTAP counts in each sample. B shows sample-level counts per million UMIs within compartments with at least 20 cells. C compares marker rules. The numbers of retained samples change between rules. No trial participant is linked to this cohort.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F07.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F07.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F07.png) · [qc](../../analysis/research/runs/dv26_cells_v1/qc.tsv) · [source](../../analysis/research/runs/dv26_cells_v1/source.tsv) · [summary](../../analysis/research/runs/dv26_cells_v1/summary.tsv)

## Figure 8. Track agreement

![Track agreement](../../analysis/research/runs/di26_standard_d_v1/Di26_F08.png)

A compares all two-by-two ATAC track pairs for day 10 versus day 0 at methylation-gaining LTR5_Hs intervals. B restricts the matrix to shared gains. C shows how many clear increases survive minimum read and CpG requirements. Strict separation is descriptive.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F08.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F08.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F08.png) · [coverage](../../analysis/research/runs/dv26_concordance_v1/coverage.tsv) · [agreement](../../analysis/research/runs/dv26_concordance_v1/agreement.tsv) · [shared](../../analysis/research/runs/dv26_concordance_v1/shared.tsv) · [directions](../../analysis/research/runs/dv26_concordance_v1/directions.tsv)

## Figure 9. Histone context during remethylation

![Histone context during remethylation](../../analysis/research/runs/di26_standard_d_v1/Di26_F09.png)

A and B show changes in log₂(1 + normalized signal). C adjusts for baseline accessibility, methylation, methylation gain, mapping and sequence features, plus starting histone signal for the histone changes. D gives medians of individual changes. A smaller loss of H3K27ac can accompany a rise in ATAC signal.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F09.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F09.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F09.png) · [context](../../analysis/research/runs/dv26_chromatin_v1/context.tsv) · [directions](../../analysis/research/runs/dv26_chromatin_v1/directions.tsv) · [associations](../../analysis/research/runs/dv26_chromatin_v1/associations.tsv) · [shared higher](../../analysis/research/runs/dv26_chromatin_v1/shared_higher.tsv) · [peaks](../../analysis/research/runs/dv26_chromatin_v1/peaks.tsv) · [source checks](../../analysis/research/runs/dv26_chromatin_v1/source_checks.tsv)

## Figure 10. Transfer between stem-cell settings

![Transfer between stem-cell settings](../../analysis/research/runs/di26_standard_d_v1/Di26_F10.png)

A and B show Spearman and adjusted rank correlations. The lines connect estimates for the same measurements. The first two rows compare RNA in two groups from the same study. C retains the original top sets before matching. The host and developmental assays have distinct biological histories.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F10.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F10.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F10.png) · [links](../../analysis/research/runs/dv26_transfer_v1/links.tsv) · [flow](../../analysis/research/runs/dv26_transfer_v1/flow.tsv) · [ranks](../../analysis/research/runs/dv26_transfer_v1/ranks.tsv) · [groups](../../analysis/research/runs/dv26_transfer_v1/groups.tsv)

## Figure 11. Atopic dermatitis source qualification

![Atopic dermatitis source qualification](../../analysis/research/runs/di26_standard_d_v1/Di26_F11.png)

A distinguishes sample labels from patient counts. B counts available participants at each visit. C specifies which processed files and pairing rules were checked. The audit estimates no exposure effects.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F11.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F11.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F11.png) · [availability](../../analysis/research/runs/dv26_skinaudit_v2/availability.tsv) · [visits](../../analysis/research/runs/dv26_skinaudit_v2/visits.tsv) · [cell keys](../../analysis/research/runs/dv26_skinaudit_v2/cell_keys.tsv) · [assays](../../analysis/research/runs/dv26_skinaudit_v2/assays.tsv) · [missing](../../analysis/research/runs/dv26_skinaudit_v2/missing.tsv) · [series](../../analysis/research/runs/dv26_skinaudit_v2/series.tsv) · [screened titles](../../analysis/research/runs/dv26_skinaudit_v2/screened_titles.tsv)

## Figure 12. Paired keratinocyte expression

![Paired keratinocyte expression](../../analysis/research/runs/di26_standard_d_v1/Di26_F12.png)

A links the two sites for each donor. B shows within-donor transcript contrasts. C gives the change in captured proportions. Keratinocyte fractions are nested within epithelial cells. D tests repeat pieces, region labels and common differentiation states. Fixed weights use the mean of both samples’ state-specific UMI shares.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F12.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F12.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F12.png) · [paired](../../analysis/research/runs/dv26_adpairs_v1/paired.tsv) · [capture](../../analysis/research/runs/dv26_adpairs_v1/capture.tsv) · [states](../../analysis/research/runs/dv26_adpairs_v1/states.tsv) · [transcripts](../../analysis/research/runs/dv26_adpairs_v1/transcripts.tsv) · [composition](../../analysis/research/runs/dv26_adpairs_v1/composition.tsv) · [standardization](../../analysis/research/runs/dv26_adpairs_v1/standardization.tsv)

## Figure 13. Spatial context in atopic dermatitis

![Spatial context in atopic dermatitis](../../analysis/research/runs/di26_standard_d_v1/Di26_F13.png)

A aggregates epithelial-rich spots within sections. B displays adjusted correlations of WTAP with neighboring marker RNA. C compares the paired change in these correlations for stromal markers. D checks the S100A9 result under different spot selections and distance.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F13.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F13.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F13.png) · [sections](../../analysis/research/runs/dv26_adspace_v1/sections.tsv) · [spatial](../../analysis/research/runs/dv26_adspace_v1/spatial.tsv)

## Figure 14. Longitudinal skin contrasts

![Longitudinal skin contrasts](../../analysis/research/runs/di26_standard_d_v1/Di26_F14.png)

A compares changes in EASI and the WTAP expression gap. B links first and last eligible visits. C reports donor changes for five genes. D shows the association between each gap change and two clinical scores. Horizontal ranges show sensitivity to omitting one person.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F14.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F14.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F14.png) · [visits](../../analysis/research/runs/dv26_advisits_v1/visits.tsv) · [changes](../../analysis/research/runs/dv26_advisits_v1/changes.tsv) · [severity](../../analysis/research/runs/dv26_advisits_v1/severity.tsv)

## Figure 15. RNA capture and state selection

![RNA capture and state selection](../../analysis/research/runs/di26_standard_d_v1/Di26_F15.png)

A and B compare WTAP molecules and the fraction of cells with detectable transcripts. C reports the share of each transcript excluded by restricting to common states. D shows how this changes the FLG comparison.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F15.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F15.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F15.png) · [depth](../../analysis/research/runs/dv26_addepth_v1/depth.tsv) · [sensitivity](../../analysis/research/runs/dv26_addepth_v1/sensitivity.tsv)

## Figure 16. WTAP across skin cohorts

![WTAP in paired biopsies, captured skin cells and keratinocyte states](../../analysis/research/runs/di26_standard_d_v1/Di26_F16.png)

Paired whole-skin biopsies show a positive median lesional contrast. In the atlas, the difference in the percentage of WTAP-positive keratinocytes changes direction with the weight given to each donor. RNA abundance remains lower when cells are pooled. Different donor support limits comparisons between states.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F16.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F16.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F16.png) · [Tables and interpretation](DIALOGUE_TAN.md) · [Renderer](dialogue_tan_figure.py)

## Figure 17. Paired WTAP differences in granular states

![Paired changes and depth matching](../../analysis/research/runs/di26_standard_d_v1/Di26_F17.png)

Within the same six people, KC5 showed a larger normalized lesion contrast than KC4. The apparent positive KC5 median became small after restricting to the four donors with shared depth. Panel D shows why the RNA denominator matters.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F17.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F17.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F17.png) · [Tables and interpretation](DIALOGUE_NINE.md) · [Renderer](dialogue_nine_plates_v2.py)

## Figure 18. Barrier and inflammatory RNA by position

![Fixed and relative skin depth comparisons](../../analysis/research/runs/di26_standard_d_v1/Di26_F18.png)

A–C show paired RNA changes in fixed-width bands and traced epidermal halves. D compares the stromal association with S100A9 before and after adjusting for position. The final two rows distinguish conditioning on the second ring from subtracting its coefficient.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F18.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F18.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F18.png) · [Tables and interpretation](DIALOGUE_NINE.md) · [Renderer](dialogue_nine_plates_v2.py)

## Figure 19. Image traces and spot positions

![Visual quality checks for the six spatial pairs](../../analysis/research/runs/di26_standard_d_v1/Di26_F19.png)

The lines trace the outer edge and approximate inner boundary drawn from low-resolution histology. Each scale bar represents five spot spacings. Tissue sections have different orientations and thicknesses. The maps provide a check on the traces and spot locations without assigning precise cell layers.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F19.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F19.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F19.png) · [Tables and interpretation](DIALOGUE_NINE.md) · [Renderer](dialogue_nine_plates_v2.py)

## Figure 20. Mouse epidermal responses to a common wound

![Wtap response and accessibility](../../analysis/research/runs/di26_standard_d_v1/Di26_F20.png)

A and B separate the change after wounding from the difference between inflammatory histories. C shows relative ATAC ranks at two widths. D places Wtap alongside five other genes with sufficient expression. All seven Flg records remain in the tables.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F20.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F20.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F20.png) · [Tables and interpretation](DIALOGUE_RECALL.md) · [Renderer](dialogue_recall_plates.py)

## Figure 21. Clinical overlap after local clearance

![Relapse counts and overall clinical severity](../../analysis/research/runs/di26_standard_d_v1/Di26_F21.png)

A and B describe reported recurrence and group composition. C compares overall severity under different restrictions. The same participant may contribute to several comparisons. WTAP was unavailable for these participants.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F21.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F21.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F21.png) · [Tables and interpretation](DIALOGUE_RECALL.md) · [Renderer](dialogue_recall_plates.py)

## Figure 22. Marker identity and coverage in treated skin

![State marker calibration and cell support](../../analysis/research/runs/di26_standard_d_v1/Di26_F22.png)

A shows individual atlas donors at lesional and nonlesional sites. B shows why marker comparisons were withheld in all nine treated samples. C and D show detection and compartment coverage.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F22.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F22.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F22.png) · [Tables](DIALOGUE_TEN.md) · [Renderer](dialogue_ten_plates.py)

## Figure 23. Chromatin context and barrier recovery

![Mouse accessibility reference frequencies and human water loss](../../analysis/research/runs/di26_standard_d_v1/Di26_F23.png)

A and B place the mouse Wtap rank shift in its assay distribution. C shows reported effects and confidence intervals. D gives bounds from clinical counts in a separate cohort.

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_F23.pdf) · [SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_F23.svg) · [PNG](../../analysis/research/runs/di26_standard_d_v1/Di26_F23.png) · [Tables](DIALOGUE_TEN.md) · [Renderer](dialogue_ten_plates.py)
