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

The cloud source audit found conflicting treatment assignments in six of nine GEO sample-to-column mappings. Independent readback of the deposited files reproduced the conflict. Mouse receptor-specific differences and primary human donor-level killing effects remain unestimated. [Source map](EVIDENCE.md)

## Data and methods

The human comparison requires numeric Raji-cell lysis measurements at a common drug concentration and target ratio. The mouse comparison requires an authoritative key linking the three treatment groups to TPM columns. [Comparisons and units](ANALYSIS_PLAN.md)

## Interpretation and open questions

The unresolved biological question is what remains of prior stimulation once the environment changes again. The linked withdrawal study follows TGF-β history and later challenge. The existing tumor study provides a distinct example of how the surrounding immune niche affects NK cells. [Schmid](../ungated_schmid_2026/README.md) · [Zhang results and interpretation](../gate3_11_zhang_2026_nk/INTERPRETATION_AND_ACCESS_V1.md)

## Figures and supporting documentation

The source figure and individual assay routes are identified in the evidence record. The cloud receipt for `jo26_geo_join_v1` covers the mapping audit. Both biological comparisons remain on hold. [Published Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4) · [Evidence](EVIDENCE.md)
