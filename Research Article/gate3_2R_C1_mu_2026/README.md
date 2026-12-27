# Mu et al. (2026) — Trained immunity links hematopoietic stem cell aging to aging-associated inflammation

**gate3_2R_C1** · Brief owner read reported 26 November 2026. The [five-phase reanalysis](DIALOGUE_RESULTS.md) and [nine figures and two sensitivity panels](FIGURES.md) extend the original descriptive replay.

## Published findings

```text
Where does chronic inflammation in aging begin, and how does it reach distant organs?

Long-lived hematopoietic stem cells (HSCs) continually replenish short-lived myeloid cells.
  ├─ After priming in mice, marrow-derived macrophages release more inflammatory
  │  cytokines when challenged again.
  │  Increasing SIRT3 in the hematopoietic compartment attenuates cytokine recall.
  ├─ Mice aged after marrow transplantation differ in liver inflammation and endurance
  │  according to the donor marrow they received.
  └─ Transferring myeloid cells from aged marrow chimeras to young mice carries a
     donor-dependent difference in endurance. The T-cell comparison is much smaller.

Aging blood formation can thus be one upstream source of inflammation and functional
decline beyond the marrow. How long an imprint persists after its driver is withdrawn,
and how much this route contributes to chronic inflammation in humans, remain open.
```

The authors test whether maladaptive trained immunity in an aging blood-forming system can affect tissues supplied by its descendants. Figures 1–3 distinguish acute priming from spontaneous aging and from aging after marrow transplantation. Figures 4–7 test what transfers to a young host, including an IL-1β-sensitive recipient response and a comparison of myeloid and T-cell donors. Figure 8 and Extended Data Figs. 5–6 examine candidate molecular changes upstream. These mouse experiments identify a hematopoietic contribution. Continuing SIRT3 expression and changes in the mix of progenitors remain alternatives to a persistent imprint within individual HSCs. [Mu et al., Figs. 1–8](https://doi.org/10.1038/s43587-026-01175-2)

## Ravel analyses and results

Mu appeared as X3 in the A3/A14 literature review. This plan returns to X3’s question of persistence after an initiating exposure, starting with cytokine recall and then tracing myeloid output and tissue inflammation through transfer. The former accession lead GSE335257 resolves to aged-HSC H3K4me3 CUT&Tag. No Mu numerical run was registered at `0d32085`. The current replay found a smaller cytokine increment after initial priming, lower liver CD68 abundance and inflammatory fraction, and a +25.26-minute myeloid-versus-T-cell endurance interaction. [Results, figures and provenance](RESULTS.md). [Historical X3 review](../../docs/portfolio_extensions/2026-10-07/SOURCE_ONLY_REVIEW.md) · [H3K4me3 deposit](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE335257)

## Data and methods

Extended Data Fig. 1 supplies cytokine readouts for four combinations of stem-cell and myeloid-cell priming. Qualify the preparation behind each observation. In Fig. 7b a young recipient supplies a treadmill measurement, and several recipients may share donor material. The plan maps these workbooks and six sequencing accessions to their respective cohorts.

## Interpretation and open questions

[A42 source correction](../../docs/research_reviews/2026-12-27-waiting-literature/README.md#a42) · Fig. 7 compares T3 and Cre donor conditions within each lineage. The T3 myeloid arm had smaller airspaces and longer mean treadmill endurance. A late difference in airspace size cannot identify impaired repair. [Inflammatory recall and clonal output](../../docs/research_reviews/2026-12-27-waiting-literature/PAPERS.md#mu) remains an article-level question.

The [five phases](DIALOGUE_RESULTS.md) link a second tissue phenotype to the lineage contrast. Relative alveolar size was 43% lower with T3-derived myeloid cells and 2% lower with T cells. The donor contribution advantage persisted into secondary transplantation (+10.92 percentage points). The two experiments address distinct outcomes. The first cannot separate damage from repair, and the second cannot establish reversal after decline.

Both histone marks moved together at 14 of 16 inflammatory promoters, but only five retained both signs after each library omission. Three also retained the same direction in ATAC. In lineage-negative marrow, equalizing broad marker groups barely changed the promoter signal gap. Balancing sequencing depth as well reduced it substantially. One file per genotype and many ambiguous barcodes limit the comparison. The remaining biological question is whether the molecular state persists after SIRT3 returns to baseline and predicts later responses in identified descendants. [Plan and public accessions](DIALOGUE_FEASIBILITY.md) · [Measurements and uncertainty](DIALOGUE_RESULTS.md)

## Figures and supporting documentation

[Ravel D · 11-page PDF](../../analysis/research/runs/mu26d_sem_v1/Mu_2026_gallery.pdf) · [Figure gallery](FIGURES.md) · [Original source tables, scripts and run receipts](EVIDENCE.md)

![Lung structure and treadmill endurance after myeloid or T-cell transfer](../../analysis/research/runs/mu26d_sem_v1/Mu26_F05.png)

Figure 5 shows individual measurements, means and source-verified SEMs for lineage transfer. The separate marrow and mixed-cell comparisons in C have different exposure times. [All five extension phases](DIALOGUE_RESULTS.md) · [Editable figures](FIGURES.md)

[Inflammatory recall, subset selection and recovery](LITERATURE_CONTEXT.md) · [Inflammatory recall, transfer and sequencing handoff](ANALYSIS_PLAN.md) · [Navarro Negredo’s animal and RNA evidence](../gate3_12_navarro_negredo_2026/STAGE_STATUS.md)


[Source qualification and final synthesis](CLOSEOUT.md) · [Numerical results and study-unit map](RESULTS.md)

| Stage | Figure and legend | Source values | Code and receipt |
|---|---|---|---|
| S0 | [Panel, cohort and unit map](RESULTS.md#source-and-unit-map). Published-only panel limits are recorded in the closeout. | [Publisher source-data index](https://doi.org/10.1038/s43587-026-01175-2) | [Verified plan](ANALYSIS_PLAN.md) |
| S1 | [Cytokines and driver controls](../../analysis/research/runs/mu2026_s1_v1/source_values.pdf). Dots are released values and red bars are group means. Histories distinguish the two priming stages. | [Cells](../../analysis/research/runs/mu2026_s1_v1/observations.tsv) · [Contrasts](../../analysis/research/runs/mu2026_s1_v1/contrasts.tsv) | [Replay script](replay_workbooks.py) · [Contract](s1_contract_v1.json) · [Receipt](../../analysis/research/runs/mu2026_s1_v1/receipt.json) |
| S2 | [Aging, blood counts and liver histology](../../analysis/research/runs/mu2026_s2_v1/source_values.pdf). Dots are released values and red bars are group means. The abundance and IL-6-high fraction panels use separate axes without row pairing. | [Cells](../../analysis/research/runs/mu2026_s2_v1/observations.tsv) · [Contrasts](../../analysis/research/runs/mu2026_s2_v1/contrasts.tsv) | [Replay script](replay_workbooks.py) · [Contract](s2_contract_v1.json) · [Receipt](../../analysis/research/runs/mu2026_s2_v1/receipt.json) |
| S3 | [Transfer, blockade and physiology](../../analysis/research/runs/mu2026_s3_v1/source_values.pdf). Dots are released values and red bars are group means. Fig. 7b shows all four recipient distributions in minutes. | [Cells](../../analysis/research/runs/mu2026_s3_v1/observations.tsv) · [Contrasts](../../analysis/research/runs/mu2026_s3_v1/contrasts.tsv) | [Replay script](replay_workbooks.py) · [Contract](s3_contract_v1.json) · [Receipt](../../analysis/research/runs/mu2026_s3_v1/receipt.json) |
| S4 | [Aged HSC count figure](../../analysis/research/runs/mu2026_s4_rna_figure_v1/hsc_library_counts.pdf). One point per library, Cre in blue and T3 in red. Each gene has its own normalized count axis. [Chromatin source limits](CLOSEOUT.md#s4-bulk-chromatin-eligibility). | [Raw and normalized library counts](../../analysis/research/runs/mu2026_s4_rna_v1/hsc_counts.tsv) | [Counts script](replay_hsc_counts.py) · [Counts receipt](../../analysis/research/runs/mu2026_s4_rna_v1/receipt.json) · [Figure script](plot_hsc_counts.py) · [Figure receipt](../../analysis/research/runs/mu2026_s4_rna_figure_v1/receipt.json) |
| S5–S6 | [Literature comparison and evidence chain](CLOSEOUT.md#s5-what-ross-and-zeng-distinguish). Signature scoring requires compatible within-subset evidence. | [Verified literature context](LITERATURE_CONTEXT.md) | [Withdrawal and rechallenge synthesis](CLOSEOUT.md#s6-what-still-requires-withdrawal-or-rechallenge) |
