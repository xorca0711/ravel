# Pestal · tissue macrophage identity

**[Ravel D · 18-page PDF](../../analysis/research/runs/pe25_standard_s6_v2/Pestal_gallery.pdf)** · [Figure standard](../../docs/guides/FIGURE_STANDARD.md) · [Original D contract](standard_d_v1.json) · [Original D receipt](../../analysis/research/runs/pe25_standard_d_v1/receipt.json) · [Previous gallery](FIGURES_LEGACY.md)

Figures 1–12 and S1–S6 use the archived numerical tables. S1 and S5 show one point per library and a black tick for the mean on the plotted scale. Animal-level independence is unknown. Links to earlier reports and source scripts document the underlying analyses.

## Figures 7–12 · 26 December 2026

[How the questions changed](README.md) · [Numerical results and audit trail](EXTENSION_RESULTS.md) · [Source designs](DIALOGUE_EXTENSIONS.md)

### Figure 7 · PU.1 overlap after matching resting ATAC peaks

![Figure 7. PU.1 overlap after matching resting ATAC peaks](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F07.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F07.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F07.svg)

Only 35 distal pairs survive the strictest peak-based rule. Each row reports the number of pairs retained and the range of the difference after omitting individual chromosomes.

### Figure 8 · PU.1 overlap using exact-window ATAC signal

![Figure 8. PU.1 overlap using exact-window ATAC signal](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F08.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F08.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F08.svg)

With signal within twofold in both Lavin tracks, the distal comparison includes 136 pairs. Only eight of these also satisfy the tight Tang rule. The two selections share the original PU.1 calls.

### Figure 9 · Klf2 expression and AM origin across four injury contexts

![Figure 9. Klf2 expression and AM origin across four injury contexts](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F09.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F09.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F09.svg)

Each circle or square at left represents one library. Lines join libraries with the same SC label. At right, the comparison omits the KLFs and sort markers. Early gates differ between origins. The time filter removes shared temporal shifts.

### Figure 10 · Cavity gene responses across Gata6 loss, simultaneous cues and stromal maintenance

![Figure 10. Cavity gene responses across Gata6 loss, simultaneous cues and stromal maintenance](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F10.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F10.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F10.svg)

Compare directions within each study. Detection flags matter especially for Gata6 in the precursor arrays. The near-zero Tlr9 contrasts include conditions with no count signal.

### Figure 11 · Embryonic and adult Cebpb loss beside adult Klf4 loss

![Figure 11. Embryonic and adult Cebpb loss beside adult Klf4 loss](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F11.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F11.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F11.svg)

Each contrast uses its own study controls. The first three genes decrease in every column. Fcgr2b moves in opposite directions under the two deletions. No embryonic Klf4 arm was available.

### Figure 12 · Adult C/EBPβ binding and local ATAC changes at AM genes

![Figure 12. Adult C/EBPβ binding and local ATAC changes at AM genes](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F12.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F12.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F12.svg)

Car4 loses accessibility in the absence of a local WT ChIP call. Perp and Cpne5 have peaks in both WT samples. Both assays use the same ±2 kb windows around annotated gene starts.

## Six follow-up figures · 25 December 2026

[Interpretation and limitations](DIALOGUE_RESULTS.md) · [Inputs, verification and corrections](DIALOGUE_SOURCES.md)

### Figure 1 · Clearance genes across culture, transfer and induction

![Clearance genes across culture, transfer and induction](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F01.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F01.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F01.svg)

Read each column separately. Culture minus fresh reverses the tissue-exposure direction. *Timd4*, *Marco* and *Socs3* track all three contexts, while *Dusp1* diverges. [contrasts](../../analysis/research/runs/pestal_dialogue_phase1_v1/contrasts.tsv)

### Figure 2 · Klf2 in individual lung libraries and the origin comparison

![Klf2 in individual lung libraries and the origin comparison](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F02.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F02.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F02.svg)

Both Klf4 KO libraries exceed both WT libraries for *Klf2*. Points on the right are genes, with the late post-injury comparison on the horizontal axis. Origin is unobserved in the Pestal samples. [recovered](../../analysis/research/runs/pestal_dialogue_phase2_v2/recovered.tsv) · [origin summary](../../analysis/research/runs/pestal_dialogue_phase2_v2/origin_summary.tsv)

### Figure 3 · PU.1 overlap in matched chromatin

![PU.1 overlap in matched chromatin](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F03.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F03.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F03.svg)

The difference is largest in the more distant TSS stratum of the two distance groups. The acetylation strata reuse these same pairs. Vertical ticks show the matched control-pool mean. [overlap](../../analysis/research/runs/pestal_dialogue_phase3_v1/overlap.tsv) · [pairs](../../analysis/research/runs/pestal_dialogue_phase3_v1/pairs.tsv)

### Figure 4 · Called PU.1 overlaps at selected loci

![Called PU.1 overlaps at selected loci](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F04.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F04.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F04.svg)

The two *Gata6* intervals mapped but lacked called PU.1 overlap. The *Rarb* placement failed. Window sizes matter at *Rxra*. [Locus counts](../../analysis/research/runs/pestal_dialogue_detail_v1/locus_summary.tsv)

### Figure 5 · Klf4 and Cebpb knockout responses

![Klf4 and Cebpb knockout responses](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F05.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F05.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F05.svg)

Each panel uses the same Klf4 comparison. CD11b strata share the WT comparator. Correlations use 11,121 complete effect pairs after the missing-value correction. [concordance](../../analysis/research/runs/pestal_dialogue_verify_v2/concordance.tsv) · [joined](../../analysis/research/runs/pestal_dialogue_verify_v2/joined.tsv)

### Figure 6 · Shared and divergent lung marker changes

![Shared and divergent lung marker changes](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F06.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F06.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F06.svg)

All 27 eligible panel genes are shown. *Car4* and *Cpne5* move together, whereas *Klf2* and *Fcgr2b* reverse direction across perturbations. Compare signs across studies. [markers](../../analysis/research/runs/pestal_dialogue_detail_v1/markers.tsv)

## Earlier figures

## Cavity marker acquisition after transfer

![Estimated fragment counts normalized by library size for nine markers in input and day-7 WT and Klf2-deficient macrophages](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S01.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S01.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S01.svg)

Each point is one RNA library. The four groups contain two WT and two Klf2-deficient input libraries, and three WT and two deficient day-7 libraries. The plot starts from the deposited Kallisto transcript fragment estimates. Ravel summed the transcripts for each marker and scaled by the total estimated fragments per library. [Unnormalized gene-by-library matrix](../../analysis/research/runs/pestal_gallery_counts_v1/cavity_estimated_counts.tsv) · [Library identifiers and totals](../../analysis/research/runs/pestal_gallery_counts_v1/libraries.tsv) · [Plotted values](../../analysis/research/runs/pestal_gallery_counts_v1/plot_values.tsv) · [GEO deposit](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288281)

The separate flow experiments in published Figs. 1–2 measured resident-cell abundance and donor contribution in shared hosts. No animal-keyed event files or count table were identified in the reviewed sources. Those endpoints remain published observations. [Flow gates and denominators](S0_CAVITY.md) · [Published Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11899981/#fig1) · [Published Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11899981/#fig2)

## Cavity markers after transfer

![Heatmap of cavity macrophage marker expression by transfer RNA library](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S02.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S02.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S02.svg)

Each column is a library. Color shows log₂(gene TPM + 1). [Marker source values](../../analysis/research/runs/pestal_transfer_v1/markers.tsv)

## Transfer dependence, KLF2 occupancy and induction

![Gene-level fold changes after transfer and overexpression alongside native KLF2 peak overlaps](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S03.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S03.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S03.svg)

The heatmap shows the reported fold changes. The adjacent bars count peaks overlapping each locus under the specified rule. [Locus evidence](../../analysis/research/runs/pestal_regulatory_v1/markers.tsv) · [Published CUT&RUN panels](https://pmc.ncbi.nlm.nih.gov/articles/PMC11899981/#fig4)

## Marker expression after overexpression

![Marker RNA heatmap for KLF2, GATA6 and empty-vector libraries](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S04.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S04.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S04.svg)

Color shows log₂(gene TPM + 1) for each library. [Overexpression source values](../../analysis/research/runs/pestal_regulatory_v1/markers.tsv)

## Marker counts in sorted alveolar macrophages

![Estimated fragment counts normalized by library size for twelve markers in two WT and two Klf4-deficient alveolar macrophage libraries](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S05.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S05.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S05.svg)

Each point is one sorted-cell RNA library from the LysM comparison. The twelve panels show marker expression among recovered cells. Donor representation in shared hosts was measured separately by flow in the paper. [Unnormalized gene-by-library matrix](../../analysis/research/runs/pestal_gallery_counts_v1/lung_estimated_counts.tsv) · [Plotted values](../../analysis/research/runs/pestal_gallery_counts_v1/plot_values.tsv) · [Lung interpretation](S3_LUNG.md) · [Published Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC11899981/#fig7)

## Markers in recovered alveolar macrophages

![Full-size heatmap of marker expression in the two control and two knockout lung libraries](../../analysis/research/runs/pe25_standard_s6_v2/Pe25_S06.png)

[Vector PDF](../../analysis/research/runs/pe25_standard_s6_v2/Pe25_S06.pdf) · [Editable SVG](../../analysis/research/runs/pe25_standard_s6_v2/Pe25_S06.svg)

Columns group the two wild-type libraries and the two *Klf4* knockout libraries. Each cell reports log₂(gene TPM + 1) to two decimals on a common 0–11 scale. The pale yellow to navy gradient encodes abundance. The circle and square above the columns identify genotype. Library suffixes do not establish pairing.

[Lung marker source values](../../analysis/research/runs/pestal_lung_v1/markers.tsv) · [S6 display amendment](standard_s6_v2.json) · [S6 verification](../../analysis/research/runs/pe25_standard_s6_v2/receipt.json) · [Previous S6](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S06.pdf)

The original [count-display script](count_gallery.py) and [run receipt](../../analysis/research/runs/pestal_gallery_counts_v1/receipt.json) identify the inputs to the two count plots. The earlier [cavity montage](../../analysis/research/runs/pestal_figures_v1/cavity_population.png) juxtaposes published Figs. 1 and 2. The earlier [lung composite](../../analysis/research/runs/pestal_figures_v1/lung_population_and_state.png) pairs published Fig. 7 with the Ravel TPM heatmap. Published material is credited to Pestal et al., CC BY 4.0.
