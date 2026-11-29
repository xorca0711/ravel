# Divekar et al. (2026) — RNA m⁶A mediates de novo DNA methylation and heritable epigenetic silencing in human cells

**Gate 3 · second round · N2** · [Preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
When a human cell first silences a locus, can a mark on RNA help establish
the DNA methylation that daughter cells will inherit?

  ├─ Establishing silence. In the CD55 reporter, loss of the RNA m⁶A writer
  │  components WTAP or VIRMA impaired silencing more strongly with CRISPRoff
  │  than with CRISPRi. Early proximity labeling also detected m⁶A machinery
  │  near the silencing complex as the state was being established. A separate
  │  reporter experiment linked WTAP to greater promoter DNA methylation that
  │  persisted through subsequent divisions.
  ├─ Maintaining silence. At an already silent CLTA reporter, loss of DNMT1
  │  restored expression. Loss of the tested m⁶A factors produced no significant
  │  reactivation over eight days. This assay measured reporter fluorescence.
  └─ An endogenous transition. As human pluripotent cells went from naïve to
     primed, HERV-K repeats gained DNA methylation and their RNA declined.
     Inhibiting the m⁶A writer METTL3 impaired methylation at LTR5_Hs and
     left more HERV-K RNA. L1Hs methylation was less sensitive. In already
     primed cells, methylation at the tested repeats changed little.

RNA modification can help establish a heritable silent state during a change
in cell identity. The requirement depends on the repeat family and on whether
the cell is acquiring methylation or already copying it through division.
```

The CD55 and CLTA assays used different loci and cell lines. The pluripotent-cell comparison adds a timing test at endogenous repeats. Proximity labeling places proteins nearby but leaves the order of recruitment open. [Divekar et al., preprint Figs. 2F–J, 3A–I, 4–5 and S8F–I](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/) · [Related HERV-H findings](LITERATURE.md)

## Ravel analyses and results

WTAP and VIRMA had higher CRISPRoff than CRISPRi enrichment scores in both CD55 guide libraries. Several other factors showed mixed differences between libraries. The released APEX2 tables supported early proximity of RNA writers and chromatin-associated proteins, with METTL3 also present in the 48-hour hit list. Proximity alone leaves direct recruitment unresolved. The corrected v2 extraction restored two omitted OSBPL9 rows in the source tables and retained the original v1 record. [Source tables and figures](FIGURES.md) · [Corrected receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json)

![CD55 screening differences for focal factors in both guide libraries](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen_factors.png)

**Figure.** Each plotted difference uses author-reported enrichment scores within one Humagne library. Culture-level validation and percent of cells reactivated at CLTA require different measurements. [Plot data and script](FIGURES.md)

## Data, methods, and open questions

Ravel extracted scores and hit lists from five public supplementary tables and checked the extracted score pairs against the PDFs. The eight-day CLTA panel reports median fluorescence. Estimating a reactivated fraction requires gated cells or source fractions. No runs were available in the recorded public sequencing-accession checks, so the repeat-family RNA and methylation results are documented as published observations. [Source manifest](SOURCE_MANIFEST.md) · [Stage ledger](STAGES.md) · [Original plan](ANALYSIS_PLAN.md) · [Evidence index](EVIDENCE.md)
