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

## Rückert · Measured accessibility after 12 hours of NKG2C stimulation

The left panel shows control-peptide accessibility around the 18 CpGs. The right panel shows activating minus control peptide for each of two donors. In IL-15 alone, all six *PDCD1* windows had more ATAC insertions in both donors following stimulation. With IL-12/18 added, only one retained this pattern. Values are insertion counts normalized to the donor-condition autosomal library total. [All 144 counts](../../analysis/research/runs/merino19_ruckert_atac_v1/window_counts.tsv) · [Paired differences](../../analysis/research/runs/merino19_ruckert_atac_v1/paired_accessibility.tsv) · [Script](../ungated_merino_2019/scripts/ruckert_atac.py) · [Receipt](../../analysis/research/runs/merino19_ruckert_atac_v1/receipt.json)

![Per-donor control accessibility and changes in 501-bp CpG windows](../../analysis/research/runs/merino19_ruckert_atac_v1/atac_windows.png)

## Rückert · Regional insertion profiles and candidate NFAT and AP-1 motifs

Gray fill shows control PQS peptide and the green step shows activating LFL peptide in IL-15 alone. Donors have separate columns on a common scale for each gene. Tick marks locate the CpGs and triangles locate candidate NFAT and AP-1 recognition sequences. Of 376 full donor-by-peptide 50-bp bins, 163 contained zero cuts. Grouping three adjacent bins reduced this to 22 empty observations out of 120 full 150-bp bins. The final partial bin is shown at its measured width. Rebinning preserves each series’ total and trades spatial resolution for more observations per bin. [150-bp values](../../analysis/research/runs/merino19_ruckert_gallery_v2/bins_150bp.tsv) · [Bin support](../../analysis/research/runs/merino19_ruckert_gallery_v2/bin_support.tsv) · [50-bp detail](../../analysis/research/runs/merino19_ruckert_gallery_v1/motif_tracks.png) · [Motif coordinates](../../analysis/research/runs/merino19_ruckert_atac_v1/motif_matches.tsv) · [Figure script](../ungated_merino_2019/scripts/ruckert_bin_display.py) · [Receipt](../../analysis/research/runs/merino19_ruckert_gallery_v2/receipt.json)

![Donor-resolved ATAC insertion profiles at three checkpoint promoters with candidate motif positions](../../analysis/research/runs/merino19_ruckert_gallery_v2/donor_tracks.png)
