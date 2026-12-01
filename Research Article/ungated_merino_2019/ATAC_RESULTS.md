# Early regional accessibility at the 18 shared NK methylation sites

Activating NKG2C increased normalized ATAC insertion density around all six shared *PDCD1* CpGs in both donors in IL-15 alone. With IL-12 and IL-18 added, the two donors still agreed on an increase at one *PDCD1* window, agreed on a decrease at another, and differed at four. In that cytokine background all four *TIGIT* windows showed lower insertion density in both donors. The *LAG3* windows showed less consistent donor responses. These are 12-hour measurements in sorted CD7-positive, NKG2C-positive NK cells from HCMV-seronegative individuals. [Rückert et al., activation experiment](https://doi.org/10.1038/s41590-022-01327-7) · [Source sample](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM5907291)

| Background | Promoter | Both donors higher | Both donors lower | Discordant or zero |
|---|---|---:|---:|---:|
| IL-15 | *PDCD1* | 6 | 0 | 0 |
| IL-15 | *LAG3* | 0 | 1 | 7 |
| IL-15 | *TIGIT* | 1 | 1 | 2 |
| IL-15 + IL-12/18 | *PDCD1* | 1 | 1 | 4 |
| IL-15 + IL-12/18 | *LAG3* | 3 | 0 | 5 |
| IL-15 + IL-12/18 | *TIGIT* | 0 | 4 | 0 |

For example, at *PDCD1* cg02122525 the activating-minus-control differences were +0.201 and +0.263 insertions per million autosomal insertions in IL-15, and +0.091 and +0.494 with IL-12/18 added. Across the 144 window-by-donor-by-condition measurements, 143 had at least one insertion and the raw counts ranged from 0 to 72. Accessibility was already detectable in many control windows. Nearby windows overlap and can reuse the same insertions. The six *PDCD1* windows therefore describe a promoter neighborhood, with only two biological donors. [Raw counts, coordinates and denominators](../../analysis/research/runs/merino19_ruckert_atac_v1/window_counts.tsv) · [Both donor contrasts](../../analysis/research/runs/merino19_ruckert_atac_v1/paired_accessibility.tsv) · [Cell and library coverage](../../analysis/research/runs/merino19_ruckert_atac_v1/donor_coverage.tsv)

![Control accessibility and paired 12-hour changes around 18 CpGs](../../analysis/research/runs/merino19_ruckert_atac_v1/atac_windows.png)

## What the motifs add

At the frozen sequence cutoff, the union of the 18 windows contained 20 NFATC2-profile matches (*PDCD1* 6, *LAG3* 9, *TIGIT* 5) and six FOS::JUN-profile matches (2, 3 and 1). Each genomic match is counted once per motif and strand, even when it is near multiple probes. The tracks place these reference sequences alongside the measured local accessibility in the IL-15 arm. The NFAT profile was selected because Jo et al. measured NFAT reporter inducibility. Rückert et al. reported an AP-1-associated response in their broader activation analysis. The local match counts neither identify which factors bound these regions nor estimate enrichment or activity. [Motif positions, strands and sequences](../../analysis/research/runs/merino19_ruckert_atac_v1/motif_matches.tsv) · [Per-donor 50-bp insertion bins](../../analysis/research/runs/merino19_ruckert_atac_v1/track_bins.tsv)

![Donor-resolved ATAC insertion profiles with candidate NFAT and AP-1 motif positions](../../analysis/research/runs/merino19_ruckert_gallery_v2/donor_tracks.png)

**Why the fine-resolution track looks sparse.** In the IL-15 profiles, 163/376 complete 50-bp donor-by-peptide bins had zero insertions (median one). As a post hoc display check, three consecutive bins were combined while retaining each donor and every insertion. At 150 bp, 22/120 full bin observations were empty (median two). The figure displays density per 100 bp so a shorter terminal bin retains the correct scale. The [original 50-bp detailed track](../../analysis/research/runs/merino19_ruckert_gallery_v1/motif_tracks.png) remains available. A neighboring Ravel example shows H3K9me3 ChIP across 20 kb at 100 bp, using antibody-enriched histone-mark coverage. Its plotting span, normalization and assay differ from these 1.4–1.9 kb NK accessibility tracks. [Resolution comparison](../../analysis/research/runs/merino19_ruckert_gallery_v2/bin_support.tsv) · [Display receipt](../../analysis/research/runs/merino19_ruckert_gallery_v2/receipt.json) · [Nuñez figure gallery](../gate3_2R_N1_nunez_2021/FIGURES.md)

## How this changes the interpretation

The methylation arrays showed that the day-7 *PDCD1* pattern resembled pre-existing NK subset differences. The fragment data now show that the corresponding promoter neighborhood also responds to an acute receptor stimulus within a sorted population. Both processes could contribute across a longer exposure. The studies used different donors, treatments and sampling times, so their measurements cannot establish that demethylation caused accessibility to change, that NFAT bound these sites, or that the changes persisted after withdrawal. A donor-matched rest and rechallenge measurement in defined NK subsets would address the last question. [Methylation comparison](SCHLUMS_COMPARISON.md) · [Source eligibility and frozen site test](ATAC_PLAN.md) · [Schmid withdrawal evidence](../ungated_schmid_2026/EVIDENCE.md)

The governed cloud run used revision `3cdab2a2`. An independent implementation checked all 9,543 barcode assignments, eight library denominators, 144 window counts, 72 donor contrasts and 26 reference motif hits. This verifies the calculations on the same source fragments. [Coordinate mapping](scripts/ruckert_regions.py) · [Counting and motif script](scripts/ruckert_atac.py) · [Frozen contract](S5.ruckert_atac_v1.json) · [Run receipt](../../analysis/research/runs/merino19_ruckert_atac_v1/receipt.json)
