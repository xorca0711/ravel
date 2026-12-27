# Divekar et al. (2026) — RNA m⁶A mediates de novo DNA methylation and heritable epigenetic silencing in human cells

**Gate 3 · second round · N2** · [Preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

[Figure gallery](DIALOGUE_FIGURES.md) · [Ravel D · 27-page PDF](../../analysis/research/runs/di26_standard_d_v1/Divekar_gallery.pdf)

## Published findings

```text
RNA m⁶A and heritable silencing in human cells
  ├─ Establishment · CD55 reporter
  │    WTAP or VIRMA loss → stronger silencing defect with CRISPRoff than CRISPRi
  ├─ Maintenance · pre-silenced CLTA reporter, eight-day follow-up
  │    ├─ DNMT1 loss → reporter reactivation
  │    └─ Tested m⁶A-factor losses → no significant reactivation
  └─ Endogenous repeats · naïve → primed pluripotent cells
       ├─ METTL3 inhibition → less new DNA methylation at LTR5_Hs, more HERV-K RNA
       └─ L1Hs → weaker methylation response | already primed cells → little change

Implication → An RNA mark can help establish lasting DNA silencing during a
              state transition. The dependence varies by stage and repeat family.
```

Proximity labeling detected m⁶A machinery early in silencing. In a reporter experiment, WTAP was associated with greater promoter methylation that persisted through subsequent divisions. The CD55 and CLTA assays used different loci and cell lines. The pluripotent-cell comparison tested timing at endogenous repeats. [Divekar et al., preprint Figs. 2F–J, 3A–I, 4–5 and S8F–I](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/)

## Ravel analyses and results

WTAP and VIRMA had higher CRISPRoff than CRISPRi enrichment scores in both CD55 guide libraries. Several other factors showed mixed differences between libraries. The released APEX2 tables supported early proximity of RNA writers and chromatin-associated proteins, with METTL3 also present in the 48-hour hit list. The corrected v2 extraction restored two omitted OSBPL9 rows in the source tables and retained the original v1 record. [Source tables and figures](FIGURES.md) · [Corrected receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json)

## Data and methods

Ravel extracted author-reported enrichment scores and proximity-labeling hit lists from five supplementary tables and checked the score pairs against the source PDFs. Each CD55 comparison pairs the two editor scores for one target within the same guide library. The two libraries provide separate comparisons. The recorded accession checks found no sequencing runs for a repeat-level replay. [Source manifest](SOURCE_MANIFEST.md) · [Stage ledger](STAGES.md)

## Interpretation and open questions

**[A46 · Keratinocyte differentiation and local immune activity after dermatitis](../../RQ_Specified/A46_wtap_epidermal_recovery/README.md)** · [Dossier](../../docs/research_dossiers/A46.md) · Waiting on data

[Cellular source of a persistent skin phenotype](../../docs/research_reviews/2026-12-27-waiting-literature/PAPERS.md#divekar) · [Tan et al. (2026)](https://doi.org/10.1016/j.lfs.2025.124110) found that WTAP-dependent regulation of ALOX15 in dendritic cells can change keratinocyte differentiation in coculture. This provides a competing explanation for a residual epithelial phenotype. Persistence of that signal in healed skin is unmeasured.

**What might an epidermal cell remember after a flare?** The [three-part literature review](DIALOGUE_MECHANISM.md) separates a change in RNA methylation during inflammation, a regulatory state retained after recovery and a different response to later injury. Mouse skin studies support the last step. A role for WTAP in establishing that state in atopic dermatitis remains a hypothesis. [Primary sources and limits](DIALOGUE_MECHANISM_SOURCES.md)

Early proximity is consistent with m⁶A machinery acting during establishment. The order of protein recruitment remains open. The eight-day CLTA assay reports median fluorescence. Culture-level gated counts or source fractions would show how many cells reopened the reporter. Results for endogenous repeats remain published observations, with related HERV-H evidence pointing to a different role in an open chromatin state. [Results](RESULTS.md) · [Literature and HERV-H comparison](LITERATURE.md)

## Seven questions about epigenetic memory

[Phases 0–5](DIALOGUE_RESULTS.md) · [Phases 6–8](DIALOGUE_FOLLOWUP.md) · [Paired skin analyses](DIALOGUE_SKIN.md) · [WTAP across cohorts](DIALOGUE_TAN.md) · [Integrated report and fifteen figures](../../analysis/research/runs/dv26_adplates_v1/Divekar_integrated_report.pdf) · [Full gallery](DIALOGUE_FIGURES.md) · [Evidence and source decisions](DIALOGUE_EVIDENCE.md) · [Phase plan](DIALOGUE_PLAN.md)

**Where does the signal recur?** Of 223 genes on both early proximity lists, 82 favored CRISPRoff in both guide libraries. In an independent stem-cell dataset, 53 of the top 56 LTR5_Hs RNA increases in one group occurred in the other. Reversing the selection gave 50 of 56. The nearby host-gene difference became smaller under tighter matching. Only one of six preselected naïve-state genes entered the matched comparison.

![Repeat RNA at the family and individual interval levels](../../analysis/research/runs/di26_standard_d_v1/Di26_F02.png)

**What else changed where DNA methylation increased?** During normal human stem-cell capacitation, 310 of 446 methylation-gaining LTR5_Hs intervals in HNES1 and 219 of 267 in reset H9 lost accessibility. By contrast, mean LTR7 accessibility rose. The signals were measured at two stages. Their temporal order remains open.

![DNA methylation and accessibility in two stem-cell lines](../../analysis/research/runs/di26_standard_d_v1/Di26_F04.png)

**Which chromatin features tracked accessibility?** Among 250 LTR5_Hs regions gaining methylation in both lines, seven showed a clear rise in ATAC signal in both. Coverage limits interpretation of these seven. Across all gainers within each line, H3K27ac change tracked accessibility change (adjusted rank correlations 0.56 and 0.57). RNA responses to METTL3 loss in expanded-potential cells gave little indication of the rank of developmental methylation gain. [Comparison and alternatives](DIALOGUE_FOLLOWUP.md)

![Histone context of the ATAC change](../../analysis/research/runs/di26_standard_d_v1/Di26_F09.png)

**What would demonstrate memory?** The strongest test requires a matched later challenge. Public T-cell data did not provide paired responses for the two writer fusions. In separate skin datasets, the two donors differed in their acute FLG response, only 21 of 52 trial patients had complete biopsy sets and WTAP RNA was detected in several cell groups. These observations constrain how a future study could distinguish epithelial history from changing immune or stromal populations. A [patient and file audit](DIALOGUE_AUDIT.md#skin-studies) identified ten donors with matched single-cell skin sites and six processed spatial pairs. A test of recall after documented recovery still needs a separate design.

![Within-patient changes and trial attrition](../../analysis/research/runs/di26_standard_d_v1/Di26_F06.png)

**What do paired skin measurements add?** WTAP RNA was lower in lesional keratinocytes in eight of ten donors. S100A9 and SERPINB3 were higher in nine and ten, respectively. Regional WTAP associations and links to severity changes were weak. The FLG estimate was sensitive to the loss of rare keratinocyte states. [Skin results](DIALOGUE_SKIN.md) · [Five-page report](../../analysis/research/runs/dv26_adplates_v1/Divekar_skin.pdf)

**Why did Tan et al. report higher WTAP?** The same whole-skin data show higher lesional WTAP RNA in 22 of 27 people after pairing visits. In the keratinocyte atlas, weighting by cell count reversed the difference in detection frequency, while WTAP abundance remained lower. The whole-skin and keratinocyte measurements still disagree. [Comparison with Tan et al.](DIALOGUE_TAN.md) · [Figure 16](../../analysis/research/runs/di26_standard_d_v1/Di26_F16.pdf)

**What survived donor matching?** All six eligible donors showed a more positive WTAP lesion contrast in KC5 than KC4. KC5 itself changed little at the median in the four donors with shared depth. Relative position changed the interpretation of superficial FLG, while S100A9 remained higher across the sampled regions. No expression matrix linked to later relapse was verified. [Phase 9 results](DIALOGUE_NINE.md) · [Clinical source review](DIALOGUE_RELAPSE.md) · [Figures 17–19 · original](../../analysis/research/runs/dv26_nineplates_v2/Di26_Phase9.pdf)

**Does the WTAP difference survive recovery?** In a mouse wound model, Wtap rose in both groups. Changing the baseline libraries reversed the apparent history effect. The day 30 difference in relative accessibility near Wtap was more consistent, but both day 180 ranges included zero. In a separate human remission cohort, 15 of 22 evaluable people had an opposite-outcome counterpart of the same sex and treatment at the cubital fossa. The next test is whether the difference between two granular states persists at a healed site relative to matched uninvolved skin. [Phase 8D and 9B evidence](DIALOGUE_RECALL.md) · [Figures 20–21 · original](../../analysis/research/runs/dv26_recallplates_v1/Di26_recall.pdf)

**Do the markers identify the same cells through recovery?** The broader CNFN/KLK7 comparison recovered the same WTAP direction in six of six donors, yet the cells expressing both markers changed substantially in composition across sites. No treated specimen met the required coverage for that contrast. Clinical data also show why local barrier measurements and a healthy reference matter. [Phase 10 results and limitations](DIALOGUE_TEN.md) · [Figures 22–23 · original](../../analysis/research/runs/dv26_tenplates_v1/Di26_phase10.pdf) · [Qualification](DIALOGUE_TEN_PLAN.md)

![WTAP across granular states with fixed donors and depth matching](../../analysis/research/runs/di26_standard_d_v1/Di26_F17.png)

![Matched keratinocyte expression and captured cell fractions](../../analysis/research/runs/di26_standard_d_v1/Di26_F12.png)

## Figures and supporting documentation

[Figure gallery](FIGURES.md) · [Source tables, scripts and run receipts](EVIDENCE.md) · [Analysis plan](ANALYSIS_PLAN.md)

![CD55 screening differences for focal factors in both guide libraries](../../analysis/research/runs/di26_standard_d_v1/Di26_S02.png)

Each point is the difference between the two author-reported editor scores for one target within a Humagne library. [Source values](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen_factors.tsv) · [Generating script](supplement_replay_v2.py) · [Corrected run receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json)
