# Jo, Karampatzakis et al. (2026) — ITPKB and reversibility of NK-cell desensitization

**Gate 3 · second round · R1** · [bioRxiv v1](https://doi.org/10.64898/2026.07.12.738073) · [Current analysis phases](ANALYSIS_PHASES.md) · [Original analysis plan](ANALYSIS_PLAN.md)

## Published findings

```text
Prior ionomycin exposure → weaker responses in expanded primary human NK cells
  ├─ Degranulation during ITPKB inhibition → approached vehicle-control responses
  └─ Raji-cell killing during ITPKB inhibition → partial restoration
       └─ Responsiveness after inhibitor withdrawal remains open
```

Raising degranulation and restoring target killing are separable outcomes. The authors raise the possibility that some desensitized NK cells enter a less reversible state. The primary-donor killing assay establishes the response while drug is present. [Jo and Karampatzakis et al., Fig. 4A–D and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4)

## Ravel analyses and results

Mean *Itpkb* was 119.237 TPM in the vehicle preparations (86.16, 146.44, 125.11) and 189.030 TPM in the ionomycin preparations (156.90, 212.09, 198.10), a difference of +69.793 TPM during the 22-hour mouse experiment. This reproduces the direction in one part of the authors’ Fig. 2A. Each point represents a deposited preparation. Matching animals across the arms is undocumented. [Preparation-level results](IONOMYCIN_RESULTS.md) · [Relation to withdrawal](ANALYSIS_PHASES.md) · [Original RNA matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE336nnn/GSE336796/suppl/GSE336796_vehicle_vs_iono_TPM.csv.gz)

All nine submitted antibody-arm FASTQ filenames agree with their explicitly assigned TPM columns. The GEO title assigns a different treatment to six of them. Each title-defined treatment group contains one file labelled as each of the three conditions. This ordering pattern calls for a sample sheet linking the physical treatments to the libraries. Titles, columns and original filenames agree for all six libraries in the separate vehicle/ionomycin experiment. [Accession and filename table](../../analysis/research/runs/jo26_public_source_labels_v1/sample_keys.tsv) · [Audit receipt](../../analysis/research/runs/jo26_public_source_labels_v1/receipt.json) [Source map](EVIDENCE.md)

## Data and methods

The human comparison requires numeric Raji-cell lysis measurements at a common drug concentration and target ratio. A sequencing manifest linking treatment assignments to libraries 28–36 would distinguish the conflicting annotations in the mouse receptor comparison. [Comparisons and units](ANALYSIS_PLAN.md)

## Interpretation and open questions

The unresolved biological question is what remains of prior stimulation once the environment changes again. Merino measured human NK-cell DNA methylation during receptor stimulation. Schmid followed TGF-β withdrawal and later challenge. Neither study measured which NK cultures recover target killing during ITPKB inhibition. The existing tumor study addresses a separate influence of the surrounding immune niche. [Merino](../ungated_merino_2019/README.md) · [Schmid](../ungated_schmid_2026/README.md) · [Zhang](../gate3_11_zhang_2026_nk/INTERPRETATION_AND_ACCESS_V1.md)

Two public datasets narrow the next comparisons. Schlums shares 18 measured CpGs with Merino. The sorted-subset and day-7 culture contrasts agree at all six *PDCD1* sites and two of four *TIGIT* sites. [Measured subset comparison](../ungated_merino_2019/SCHLUMS_COMPARISON.md) Myers provides paired human RNA counts to ask whether *ITPKB* also changes under prolonged receptor stimulation. [Literature and matched public data](LITERATURE_CONTEXT.md)

## Figures and supporting documentation

The Ravel reproduction covers the six concordantly labelled mouse preparations in the 22-hour ionomycin comparison for *Itpkb*. The human lysis and 48-hour mouse receptor estimates still require their respective source records. [Current analysis phases](ANALYSIS_PHASES.md) · [Published Fig. 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F2) · [Evidence](EVIDENCE.md)

![Six mouse Itpkb TPM measurements, with a mean bar for each treatment](../../analysis/research/runs/jo26_ionomycin_v1/itpkb.png)

[22-hour values](../../analysis/research/runs/jo26_ionomycin_v1/values.tsv) · [Script](scripts/ionomycin_tpm.py) · [22-hour receipt](../../analysis/research/runs/jo26_ionomycin_v1/receipt.json)

[Original Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4) · [Join audit table](../../analysis/research/runs/jo26_geo_join_v1/sample_join.tsv) · [Script](scripts/check_geo_join.py) · [Receipt](../../analysis/research/runs/jo26_geo_join_v1/receipt.json)
