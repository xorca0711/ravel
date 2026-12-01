# Jo, Karampatzakis et al. (2026) — ITPKB and reversibility of NK-cell desensitization

**Gate 3 · second round · R1** · [bioRxiv v1](https://doi.org/10.64898/2026.07.12.738073) · [Analysis plan](ANALYSIS_PLAN.md)

## Published findings

```text
Prior ionomycin exposure → weaker responses in expanded primary human NK cells
  ├─ Degranulation during ITPKB inhibition → approached vehicle-control responses
  └─ Raji-cell killing during ITPKB inhibition → partial restoration
       └─ Responsiveness after inhibitor withdrawal remains open
```

Raising degranulation and restoring target killing are separable outcomes. The authors raise the possibility that some desensitized NK cells enter a less reversible state. The primary-donor killing assay establishes the response while drug is present. [Jo and Karampatzakis et al., Fig. 4A–D and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4)

## Ravel analyses and results

All nine submitted antibody-arm FASTQ filenames agree with their explicitly assigned TPM columns. The GEO title assigns a different treatment to six of them. Each title-defined treatment group contains one file labelled as each of the three conditions. This ordering pattern calls for a sample sheet linking the physical treatments to the libraries. Titles, columns and original filenames agree for all six libraries in the separate vehicle/ionomycin experiment. [Accession and filename table](../../analysis/research/runs/jo26_public_source_labels_v1/sample_keys.tsv) · [Audit receipt](../../analysis/research/runs/jo26_public_source_labels_v1/receipt.json) [Source map](EVIDENCE.md)

## Data and methods

The human comparison requires numeric Raji-cell lysis measurements at a common drug concentration and target ratio. A sequencing manifest linking treatment assignments to libraries 28–36 would distinguish the conflicting annotations in the mouse receptor comparison. [Comparisons and units](ANALYSIS_PLAN.md)

## Interpretation and open questions

The unresolved biological question is what remains of prior stimulation once the environment changes again. The linked withdrawal study follows TGF-β history and later challenge. The existing tumor study provides a distinct example of how the surrounding immune niche affects NK cells. [Schmid](../ungated_schmid_2026/README.md) · [Zhang results and interpretation](../gate3_11_zhang_2026_nk/INTERPRETATION_AND_ACCESS_V1.md)

## Figures and supporting documentation

The source figure and individual assay routes are identified in the evidence record. The cloud receipt for `jo26_geo_join_v1` covers the mapping audit. Both biological comparisons remain on hold. [Published Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4) · [Evidence](EVIDENCE.md)
