# Divekar et al. (2026) — RNA m⁶A mediates de novo DNA methylation and heritable epigenetic silencing in human cells

**Gate 3 · second round · N2** · [Preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
What does a cell need to establish a silent state, and what keeps it silent later?
The CD55 screen probed establishment under two routes to repression.
The CLTA assay tested whether an established state reopened over eight days.
During a pluripotent-state transition, different repeat families showed
different relationships between RNA modification and DNA methylation.
```

The study links RNA modification to acquisition of DNA methylation in human cells. The reporter experiments separate the establishment and maintenance windows. The H9 transition asks whether the same relationship extends to endogenous repeats. An independent HERV-H study found a role for an m⁶A reader in maintaining an open state, which matters for interpreting differences among repeat families. [Study results](RESULTS.md) · [Literature and counterexample](LITERATURE.md)

## Ravel analyses and results

WTAP and VIRMA had higher CRISPRoff than CRISPRi enrichment scores in both CD55 guide libraries. Several other factors showed mixed differences between libraries. The released APEX2 tables supported early proximity of RNA writers and chromatin-associated proteins, with METTL3 also present in the 48-hour hit list. Proximity alone leaves direct recruitment unresolved. The corrected v2 extraction restored two omitted OSBPL9 rows in the source tables and retained the original v1 record. [Source tables and figures](FIGURES.md) · [Corrected receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json)

![CD55 screening differences for focal factors in both guide libraries](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen_factors.png)

**Figure.** Each plotted difference uses author-reported enrichment scores within one Humagne library. Culture-level validation and percent of cells reactivated at CLTA require different measurements. [Plot data and script](FIGURES.md)

## Data, methods, and open questions

Ravel extracted scores and hit lists from five public supplementary tables and checked the extracted score pairs against the PDFs. The eight-day CLTA panel reports median fluorescence. Estimating a reactivated fraction requires gated cells or source fractions. No runs were available in the recorded public sequencing-accession checks, so the repeat-family RNA and methylation results are documented as published observations. [Source manifest](SOURCE_MANIFEST.md) · [Stage ledger](STAGES.md) · [Original plan](ANALYSIS_PLAN.md) · [Evidence index](EVIDENCE.md)
