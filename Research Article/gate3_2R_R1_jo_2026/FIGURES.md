# NK-cell stimulation history · Figure gallery

The central question is which changes accompany a later NK response. The figures below use separate mouse preparations and human cohorts. Each panel names the assay, time and biological unit. [Published calcium-feedback mechanism](README.md#published-findings) · [Analysis phases](ANALYSIS_PHASES.md)

## Jo · Mouse Itpkb RNA during calcium stimulation

Three preparations per arm were measured after 22 hours. Ionomycin increased mean *Itpkb* RNA by 69.793 TPM. The preprint’s later calcium transients, NFAT reporter and killing measurements are reported in its Figs. 4–5. [Values](../../analysis/research/runs/jo26_ionomycin_v1/values.tsv) · [Script](scripts/ionomycin_tpm.py) · [Receipt](../../analysis/research/runs/jo26_ionomycin_v1/receipt.json) · [Primary Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F5)

![Mouse Itpkb RNA in three vehicle and three ionomycin preparations](../../analysis/research/runs/jo26_ionomycin_v1/itpkb.png)

## Merino · Day-7 receptor stimulation and promoter methylation

Each cell represents a paired, within-donor methylation difference at an individual CpG. The second figure places the locus-level observations alongside the complete background promoter probes on the same array. [Paired values](../../analysis/research/runs/merino19_promoter_v1/paired_beta.tsv) · [Background quantiles](../../analysis/research/runs/merino19_promoter_v1/background.json) · [Script](../ungated_merino_2019/scripts/promoter_beta.py) · [Receipt](../../analysis/research/runs/merino19_promoter_v1/receipt.json)

![Day-7 NK methylation differences by donor and CpG](../../analysis/research/runs/merino19_promoter_v1/promoter_deltas.png)

![Distribution of donor-median methylation changes at background promoter CpGs](../../analysis/research/runs/merino19_promoter_v1/background.png)

## Schlums and Merino · The same CpGs in sorted subsets and stimulated cultures

Squares show Merino’s seven-donor median, diamonds the three-donor Schlums median, and dots the individual Schlums donors. The comparisons agree at all six *PDCD1* sites and half of the four shared *TIGIT* sites. An altered mix of NK subsets could contribute to the culture-level methylation pattern. [Site comparisons](../../analysis/research/runs/merino19_schlums_subset_v2/site_comparison.tsv) · [Script](../ungated_merino_2019/scripts/plot_schlums_sites.py) · [Receipt](../../analysis/research/runs/merino19_schlums_figure_v1/receipt.json)

![Methylation at 18 shared CpGs in sorted NK subsets and stimulated NK cultures](../../analysis/research/runs/merino19_schlums_figure_v1/subset_comparison.png)
