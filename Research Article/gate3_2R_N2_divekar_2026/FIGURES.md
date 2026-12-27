# Di26-P01 figure gallery

**[Ravel D · 27-page PDF](../../analysis/research/runs/di26_standard_d_v1/Divekar_gallery.pdf)** · [Figure standard](../../docs/guides/FIGURE_STANDARD.md) · [Display contract](standard_d_v1.json) · [Receipt](../../analysis/research/runs/di26_standard_d_v1/receipt.json) · [Previous gallery](FIGURES_LEGACY.md)

The PDF pairs 23 extension figures with four screen and APEX2 supplements. S1–S4 use the original tables. Figures 1–23 preserve the original coordinates and summaries. Links to earlier reports and source scripts document the underlying analyses.

[Publication figures 1–15 · original](../../analysis/research/runs/dv26_adplates_v1/Divekar_figures.pdf) · [Figure captions, SVGs and data tables](DIALOGUE_FIGURES.md)

[Comparison with Tan et al.](DIALOGUE_TAN.md) · [Figure 16](../../analysis/research/runs/di26_standard_d_v1/Di26_F16.pdf)

[Phase 9 results](DIALOGUE_NINE.md) · [Clinical source review](DIALOGUE_RELAPSE.md) · [Figures 17–19 · original](../../analysis/research/runs/dv26_nineplates_v2/Di26_Phase9.pdf)

The [extension figures](DIALOGUE_FIGURES.md) and [annotated report](../../analysis/research/runs/dv26_adplates_v1/Divekar_integrated_report.pdf) cover the additional datasets. The panels below document the initial reproduction.

All plots regenerate from the October 22 bioRxiv v1 supplements (DOI 10.64898/2026.10.21.760774, PMC13738763). They are original plots of author-processed source values, a shared-source reproduction. [Generating script](supplement_replay_v2.py) · [Frozen contract](supplement_contract_v2.json) · [Result receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json) · [Source manifest](SOURCE_MANIFEST.md)

## S1 · CD55 primary screen

![CD55 author screen scores, separately for Humagne A and B](../../analysis/research/runs/di26_standard_d_v1/Di26_S01.png)

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_S01.pdf) · [Editable SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_S01.svg)

Each dot uses the S1/S2 reported log₂ enrichment for CD55-positive sorted versus unsorted guide pools after three days of editor induction. Each panel uses its own library. The diagonal shows equal scores. Gold indicates visible no-site controls. Magenta indicates the factors in the next panel. The source reports scores per guide target. Replicate-level data were unavailable. [Table and PDF page locators](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen.tsv)

![Focal screen target differences across Humagne libraries](../../analysis/research/runs/di26_standard_d_v1/Di26_S02.png)

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_S02.pdf) · [Editable SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_S02.svg)

Each point is the CRISPRoff score minus the CRISPRi score within the indicated library in log₂ enrichment units. The library estimates are descriptive. [Values and differences](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen_factors.tsv)

## S2 · APEX2 proximity enrichment

![Reported APEX2 hits among RNA and chromatin factors](../../analysis/research/runs/di26_standard_d_v1/Di26_S03.png)

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_S03.pdf) · [Editable SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_S03.svg)

Columns are author APEX2 log₂ fold changes versus the dCas9-only background. Table S3 is N-terminal at 24 h, and S4 is C-terminal at 24 h. The asterisk marks S5's conflicting header and caption, with the 48 h assignment taken from the PDF title and Fig. 3C. Each source fold change summarizes two reported preparations. Gray cells indicate absence from the published positive-hit table. [Values and PDF page locators](../../analysis/research/runs/n2_divekar_2026_supplement_v2/apex.tsv)

![All released APEX2 hits ranked within each table](../../analysis/research/runs/di26_standard_d_v1/Di26_S04.png)

[Vector PDF](../../analysis/research/runs/di26_standard_d_v1/Di26_S04.pdf) · [Editable SVG](../../analysis/research/runs/di26_standard_d_v1/Di26_S04.svg)

Each contrast is ranked by its own released log₂ fold changes. Magenta highlights the factors shown in the heatmap. Ranking uses the PDF tables' retained hits. [All three source contrasts](../../analysis/research/runs/n2_divekar_2026_supplement_v2/apex.tsv)

## Published-panel readback

[Results](RESULTS.md) identify the CD55 validation FSS, CLTA eight-day reporter, promoter methylation and H9 repeat figures as published-panel readback. Their missing culture-level inputs are recorded in the [stage ledger](STAGES.md).
