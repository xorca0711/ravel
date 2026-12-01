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

GEO provides normalized beta values and raw arrays. Eight donor labels have all three conditions in the processed matrix. The authors excluded two additional donor triplets after quality control. Fig. 8A specifies seven donors for its isotype versus anti-NKG2A/C heatmap. The eligible count for each proposed anti-NKG2C contrast will come from matched, nonmissing measurements. Donor-level methylation differences remain unestimated. [Deposited samples and exclusions](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131973)

## Data and methods

Pair day-seven anti-NKG2C with isotype by documented donor and condition. For the Fig. 8B checkpoint promoters, report 100 times the difference in beta between the two arms, in methylation percentage points. Confirm exact published probe identities or promoter aggregation where recoverable. If only gene names qualify, freeze the EPIC annotation version, promoter definition and all eligible probes at those genes before reading their contrasts. Label that analysis an adapted locus comparison. Show individual donors, eligible counts per feature and discordant CpGs. Sites from one person share a biological unit. [Fig. 8B and methods](https://www.jci.org/articles/view/125916#F8) · [EPIC platform](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL21145)

## Interpretation and open questions

How consistently do the same donors remodel the selected loci during stimulation? An optional array-wide comparison would place the chosen loci among annotated promoter probes using the same donor contrast, quality rules and coverage. This supplies a reference distribution for interpreting checkpoint loci selected from a published positive figure. Selection or expansion of NK subsets could contribute to a bulk shift. This dataset ends during stimulation. Schmid provides a separate withdrawal design, while Jo asks about recovery of target killing during kinase inhibition. [Schmid](../ungated_schmid_2026/README.md) · [Jo](../gate3_2R_R1_jo_2026/ANALYSIS_PHASES.md)

## Figures and supporting documentation

Fig. 8 is the authors’ published heatmap. The first planned Ravel figure shows every eligible donor’s methylation difference at the selected loci. Its caption should identify the probe mapping, arm, denominator and prior exposure to the published result. [Published Fig. 8](https://www.jci.org/articles/view/125916#F8) · [Processed matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE131nnn/GSE131973/suppl/GSE131973_normalized.txt.gz)
