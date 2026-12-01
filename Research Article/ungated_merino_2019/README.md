# Merino et al. (2019) · NK promoter methylation during chronic stimulation

## Published findings

```text
Human NK cultures from HCMV-seropositive donors
  ├─ Isotype + IL-15 → time-matched reference
  └─ NKG2C agonism + IL-15 → proliferation and checkpoint induction
                              ↳ altered promoter CpG methylation at day 7
```

The authors reported hypomethylation in promoter regions associated with PDCD1, LAG3 and TIGIT in Fig. 8B under chronic antibody stimulation. Other assays documented reduced function after tumor-target challenge. The methylation collection was during the seven-day culture exposure. [JCI article](https://www.jci.org/articles/view/125916) · [Figure 8](https://www.jci.org/articles/view/125916/figure/8)

## Ravel analyses and results

In seven GEO-verified donor pairs, the median of complete CpG medians was −3.745 pp for PDCD1, −0.343 pp for LAG3, and −4.545 pp for TIGIT. Every promoter contained both positive and negative CpG medians. Individual donor changes frequently straddled zero. [Results and coverage](PROMOTER_RESULTS.md)

## Data and methods

The adapted exploratory comparison uses the deposited average beta matrix and all positional TSS200/TSS1500 CpG assignments from the Illumina B4 EPIC v1 manifest. Each donor contributes a paired day-7 anti-NKG2C minus isotype difference. The matched background uses the same coverage rule. [Plan](PROMOTER_PLAN.md) · [Frozen contract](S1.promoter_v1.json) · [Source and key audit](SOURCES.md)

## Interpretation and open questions

Each of the three promoter summaries trends lower, while sites and donors vary. Bulk culture composition, selective expansion and survival are unresolved. These methylation differences during receptor stimulation address a different endpoint and time from the published [Schmid withdrawal study](../ungated_schmid_2026/README.md). The [Jo ionomycin RNA comparison](../gate3_2R_R1_jo_2026/IONOMYCIN_RESULTS.md) is a separate descriptive mouse preparation comparison. These studies cannot establish a matched-donor relationship or a causal ITPKB–chromatin link.

## Figures and supporting documentation

![Promoter CpG methylation differences by donor and site, with missing values in gray](../../analysis/research/runs/merino19_promoter_v1/promoter_deltas.png)

![Distribution of donor-median changes at other complete EPIC promoter CpGs](../../analysis/research/runs/merino19_promoter_v1/background.png)

[Donor-by-site values](../../analysis/research/runs/merino19_promoter_v1/paired_beta.tsv) · [Site summaries](../../analysis/research/runs/merino19_promoter_v1/sites.tsv) · [Background quantiles](../../analysis/research/runs/merino19_promoter_v1/background.json) · [Script](scripts/promoter_beta.py) · [Receipt](../../analysis/research/runs/merino19_promoter_v1/receipt.json)
