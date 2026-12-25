# Divekar et al. (2026) — RNA m⁶A mediates de novo DNA methylation and heritable epigenetic silencing in human cells

**Gate 3 · second round · N2** · [Preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/) · [Results](RESULTS.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
RNA m⁶A and heritable silencing in human cells
  ├─ Establishment · CD55 reporter
  │    WTAP or VIRMA loss → stronger silencing defect with CRISPRoff than CRISPRi
  ├─ Maintenance · pre-silenced CLTA reporter, eight-day follow-up
  │    ├─ DNMT1 loss → reporter reactivation
  │    └─ Tested m⁶A-factor losses → no significant reactivation
  └─ Endogenous repeats · naïve → primed pluripotent cells
       ├─ METTL3 inhibition → less new DNA methylation at LTR5_Hs, more HERV-K RNA
       └─ L1Hs → weaker methylation response | already primed cells → little change

Implication → An RNA mark can help establish lasting DNA silencing during a
              state transition. The dependence varies by stage and repeat family.
```

Proximity labeling detected m⁶A machinery early in silencing. In a reporter experiment, WTAP was associated with greater promoter methylation that persisted through subsequent divisions. The CD55 and CLTA assays used different loci and cell lines. The pluripotent-cell comparison tested timing at endogenous repeats. [Divekar et al., preprint Figs. 2F–J, 3A–I, 4–5 and S8F–I](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/)

## Ravel analyses and results

WTAP and VIRMA had higher CRISPRoff than CRISPRi enrichment scores in both CD55 guide libraries. Several other factors showed mixed differences between libraries. The released APEX2 tables supported early proximity of RNA writers and chromatin-associated proteins, with METTL3 also present in the 48-hour hit list. The corrected v2 extraction restored two omitted OSBPL9 rows in the source tables and retained the original v1 record. [Source tables and figures](FIGURES.md) · [Corrected receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json)

## Data and methods

Ravel extracted author-reported enrichment scores and proximity-labeling hit lists from five supplementary tables and checked the score pairs against the source PDFs. Each CD55 comparison pairs the two editor scores for one target within the same guide library. The two libraries provide separate comparisons. The recorded accession checks found no sequencing runs for a repeat-level replay. [Source manifest](SOURCE_MANIFEST.md) · [Stage ledger](STAGES.md)

## Interpretation and open questions

Early proximity is consistent with m⁶A machinery acting during establishment. The order of protein recruitment remains open. The eight-day CLTA assay reports median fluorescence. Culture-level gated counts or source fractions would show how many cells reopened the reporter. Results for endogenous repeats remain published observations, with related HERV-H evidence pointing to a different role in an open chromatin state. [Results](RESULTS.md) · [Literature and HERV-H comparison](LITERATURE.md)

## Proposed extensions

The [phase plan](DIALOGUE_PLAN.md) maps seven reading questions to comparisons and evidence limits. The first local analysis would check whether proteins listed in both early proximity assays show a consistent CRISPRoff preference across CD55 libraries. A separate skin comparison would examine barrier-associated transcripts during acute cytokine exposure and treatment. Testing inflammatory memory itself requires a later challenge. [Source checks and sample records](DIALOGUE_SOURCES.md)

## Figures and supporting documentation

[Figure gallery](FIGURES.md) · [Source tables, scripts and run receipts](EVIDENCE.md) · [Analysis plan](ANALYSIS_PLAN.md)

![CD55 screening differences for focal factors in both guide libraries](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen_factors.png)

Each point is the difference between the two author-reported editor scores for one target within a Humagne library. [Source values](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen_factors.tsv) · [Generating script](supplement_replay_v2.py) · [Corrected run receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json)
