# Merino et al. (2019) — NK-cell DNA methylation during chronic receptor stimulation

**Outside-sequence source study** · [Journal of Clinical Investigation](https://www.jci.org/articles/view/125916) · [GSE131973](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131973)

## Published findings

```text
Seven days of receptor stimulation in cultures from HCMV-seropositive donors
  ├─ Adaptive NKG2C-positive NK cells → increased checkpoint receptor expression
  └─ NK-cell methylation arrays → lower promoter methylation at LAG3, PDCD1 and TIGIT
       └─ Several affected genes were previously implicated in exhausted CD8 T cells
```

The receptor-specific flow measurements and the culture-level methylation arrays describe different populations. The paper’s CD8 comparison used previously reported RNA and accessibility results. [Merino et al., Figs. 6 and 8](https://www.jci.org/articles/view/125916#F8)

## Ravel analyses and results

Among seven documented anti-NKG2C/isotype donor pairs, the median of the complete CpG site changes was −3.745 percentage points for *PDCD1*, −0.343 for *LAG3*, and −4.545 for *TIGIT*. At each site the effect was first measured within donor and summarized by the median across donors. Five of six *PDCD1*, seven of nine *LAG3* and four of six *TIGIT* CpGs had negative site medians. All three promoters contained CpGs moving in the opposite direction. [Measured CpG and donor differences](PROMOTER_RESULTS.md) · [Relation to the other NK measurements](../gate3_2R_R1_jo_2026/ANALYSIS_PHASES.md) · [Deposited samples](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131973)

The day-7 culture and sorted adaptive-versus-canonical NK contrasts agreed at all six shared *PDCD1* sites, five of eight *LAG3* sites and two of four *TIGIT* sites. The single positive *PDCD1* site agreed as well. This makes subset composition particularly relevant to the *PDCD1* result. [Schlums comparison and interpretation](SCHLUMS_COMPARISON.md)

## Data and methods

Rückert’s independent acute receptor experiment supplied donor-labeled single-cell ATAC fragments at the same genomic neighborhoods. The analysis measures actual insertion counts around all 18 CpGs and annotates nearby reference motifs. Both donors had higher relative accessibility at all six *PDCD1* windows under activating peptide in IL-15 alone. [ATAC measurements and figures](ATAC_RESULTS.md) · [Approach and eligibility](ATAC_PLAN.md)

Eight donor labels have A, B and C columns. GEO describes both 1089B and 1089C as dual-receptor conditions, so donor 1089 lacks a documented anti-NKG2C-only pair. Two other donor triplets had already failed the authors’ quality control. Individual donor changes are 100 times the difference in beta between day-seven anti-NKG2C and isotype. The adapted comparison uses TSS200/TSS1500 EPIC annotations because the authors’ exact probe list and aggregation for Fig. 8B could not be recovered. Of 22 target probes, 21 had all seven pairs. One *LAG3* site had a missing pair. The published Fig. 8A used a different antibody comparison. [GEO sample 1089B](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3832995) · [GEO sample 1089C](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3833000) · [Fig. 8](https://www.jci.org/articles/view/125916#F8)

## Interpretation and open questions

Across 187,543 background promoter CpGs, the median paired change was −0.006 percentage points and the central 90% spanned −5.881 to +3.433. The nearly zero background median and the variation within the selected promoters favor a locus-specific description. These bulk measurements also allow selection or expansion of cellular subsets. Persistence after withdrawal and recovery of target killing arise in different experiments. [Schmid](../ungated_schmid_2026/README.md) · [Jo](../gate3_2R_R1_jo_2026/ANALYSIS_PHASES.md)

## Figures and supporting documentation

[Open the NK-cell figure gallery](../gate3_2R_R1_jo_2026/FIGURES.md)

Fig. 8 is the authors’ published heatmap. Ravel’s adapted analysis preserves donor and CpG differences at the three selected promoters. [Published Fig. 8](https://www.jci.org/articles/view/125916#F8) · [Processed matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE131nnn/GSE131973/suppl/GSE131973_normalized.txt.gz)

![Promoter CpG methylation differences by donor and site, with missing values in gray](../../analysis/research/runs/merino19_promoter_v1/promoter_deltas.png)

![Distribution of donor-median changes at other complete EPIC promoter CpGs](../../analysis/research/runs/merino19_promoter_v1/background.png)

[Donor-by-site values](../../analysis/research/runs/merino19_promoter_v1/paired_beta.tsv) · [Site summaries](../../analysis/research/runs/merino19_promoter_v1/sites.tsv) · [Background quantiles](../../analysis/research/runs/merino19_promoter_v1/background.json) · [Script](scripts/promoter_beta.py) · [Receipt](../../analysis/research/runs/merino19_promoter_v1/receipt.json)

![Methylation differences at 18 matched CpGs in stimulated cultures and sorted NK subsets](../../analysis/research/runs/merino19_schlums_figure_v1/subset_comparison.png)

[Shared-site values](../../analysis/research/runs/merino19_schlums_subset_v2/site_comparison.tsv) · [Figure script](scripts/plot_schlums_sites.py) · [Figure receipt](../../analysis/research/runs/merino19_schlums_figure_v1/receipt.json)

[Probe selection and eligibility](PROMOTER_PLAN.md) · [Source and sample records](SOURCES.md) · [Independent readback](../../analysis/research/runs/merino19_readback_v1/receipt.json)
