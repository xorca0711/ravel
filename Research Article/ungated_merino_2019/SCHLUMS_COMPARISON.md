# How much of the day-7 NK methylation pattern resembles mature NK subset differences?

In Merino’s stimulated cultures, five of six *PDCD1* promoter sites shifted toward lower methylation and one toward higher methylation. All six directions also occurred in the comparison of sorted adaptive and canonical NK cells from Schlums. Agreement was partial at *LAG3* and evenly split at *TIGIT*. The reference subset difference therefore resembles one part of the culture response particularly closely. [Earlier culture result](PROMOTER_RESULTS.md) · [Schlums et al., Fig. 4](https://doi.org/10.1016/j.immuni.2015.02.008) · [Merino et al., Figs. 1 and 8](https://www.jci.org/articles/view/125916#F8)

| Gene | Shared sites | Same direction | Opposite direction |
|---|---:|---:|---:|
| *PDCD1* | 6 | 6 | 0 |
| *LAG3* | 8 | 5 | 3 |
| *TIGIT* | 4 | 2 | 2 |
| All | 18 | 13 | 5 |

At *PDCD1* cg02122525, the median differences were +1.43 percentage points in Merino and +10.08 in Schlums. The five other sites had negative medians in both studies. At *TIGIT* cg19421218, the culture contrast was −8.49 points and the sorted-subset contrast was +9.21. A second *TIGIT* site, cg19456938, also reversed. Several *LAG3* culture shifts were close to zero, so the direction counts should be read alongside the effect sizes. Omitting each Schlums donor in turn preserved all 18 site directions. These correlated sites describe three selected promoter regions. [All 22 sites and their coverage](../../analysis/research/runs/merino19_schlums_subset_v2/site_comparison.tsv) · [Paired donor values](../../analysis/research/runs/merino19_schlums_subset_v2/paired_beta.tsv) · [Donor omissions](../../analysis/research/runs/merino19_schlums_subset_v2/direction_counts.tsv)

![Donor differences and study medians for all shared sites, grouped by gene](../../analysis/research/runs/merino19_schlums_figure_v1/subset_comparison.png)

## Source and comparison

Merino used separate day-7 anti-NKG2C and isotype culture aliquots from seven paired donors. Schlums profiled sorted CD57-positive, EAT-2-negative adaptive and CD57-positive, EAT-2-positive canonical NK cells. Donors 1, 2 and 3 have both subsets, and donor 4 lacks the corresponding canonical sample. Within each study, subtract the paired reference beta value from the exposed or adaptive beta value and multiply by 100. At each site, compare the median across donors in each study. Four of Merino’s 22 annotated probes were absent from the processed 450K matrix. The cohorts have no donor-level cross-study linkage. [Merino source records](SOURCES.md) · [Schlums series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE66nnn/GSE66562/matrix/GSE66562_series_matrix.txt.gz) · [Prespecified comparison](S3.schlums_subset_v2.json)

## What changes biologically

Schlums et al. (2015), Fig. 4A–C, already established broad methylation differences between the sorted subsets. Merino et al. (2019), Fig. 1, documented subset expansion during receptor stimulation. The exact-site comparison makes a change in the mix of NK cells a concrete explanation for part of the bulk *PDCD1* pattern. The two discordant *TIGIT* sites weaken the idea that this one subset contrast explains the full response. Neither study measured the abundance and methylation of each subset over time in the same Merino cultures. A matched subset-and-withdrawal series would distinguish shifts in abundance from changes retained within a given subset. Testing recovery of killing during ITPKB inhibition would require a linked functional measurement. [Jo phase synthesis](../gate3_2R_R1_jo_2026/ANALYSIS_PHASES.md) · [Schmid withdrawal comparison](../ungated_schmid_2026/README.md)

## Execution and verification

The initial run stopped when it encountered an absent probe whose Merino summary was blank. The amended contract preserves that blank and all original eligibility rules. On 1 December 2026 the amended run passed locally and in the earlier NK cloud session at revision `934e74de`. All three numerical TSVs were byte-identical across executors. A separate cloud readback checked the 54 paired differences, the 22 site records and all 16 rows of full and donor-omitted counts. Numeric differences were below 1e−10 percentage points. This checks computational reproducibility using the same sources. [Archived first attempt](../../analysis/research/runs/merino19_schlums_subset_v1/failed_attempt.zip) · [Numerical script](scripts/schlums_subset_comparison_v2.py) · [Numerical receipt and checksums](../../analysis/research/runs/merino19_schlums_subset_v2/receipt.json) · [Figure script](scripts/plot_schlums_sites.py) · [Figure receipt](../../analysis/research/runs/merino19_schlums_figure_v1/receipt.json)
