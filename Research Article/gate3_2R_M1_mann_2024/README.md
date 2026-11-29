# Mann et al. (2024) — Different signaling interpretations by PKC eta and theta control T cell function and exhaustion

**Gate 3 · second round · M1** · [Preprint version analyzed](https://doi.org/10.1101/2024.09.26.615103) · [Results and literature](CLOSEOUT.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
Why does an antigen that initially activates a CD8 T cell elicit a weaker
response after prolonged exposure?

  ├─ The signaling proteins available to the cell change. In chronic mouse
  │  infection, progenitor exhausted cells had the most PKCθ and terminal cells
  │  the most PKCη. Sustained PKC stimulation in culture depleted θ while η
  │  remained detectable.
  ├─ The two isoforms had different consequences in the same infected mice.
  │  Loss of θ reduced the early progenitor fraction, then virus-specific cells
  │  declined after day 14. With loss of η, cells persisted, a larger fraction
  │  remained progenitor-like at day 28, and more made cytokines on restimulation.
  ├─ Population size and function could change separately. Stabilizing θ yielded
  │  about ten times as many virus-specific cells with little change in several
  │  functional readouts. In a separate tumor model, recovered cells produced
  │  more IFNγ and tumor growth slowed.
  └─ In human CAR T cells, loss of θ reduced cytokine responses. Loss of η had
     little effect in that assay. Inhibiting casein kinase 1 restored much of
     the TNF response in θ-deficient cells.

A cell's stimulation history changes which signals it can transmit the next
time it encounters antigen. Sustaining an antigen-specific population and
restoring cytokine production in its cells are distinct biological outcomes.
```

Mouse phosphoproteomic and proximity measurements implicated casein kinase 1 (CK1) in the PKCη-associated response. Mouse CK1γ2 perturbation and the human CK1 inhibitor tested different levels of that model. Direct phosphorylation of CK1γ2 by PKCη remains unresolved. [Mann et al., September 2024 preprint, Figs. 1B–K, 2F, 3D–M and 4–6](https://doi.org/10.1101/2024.09.26.615103) · [Assay-by-assay evidence](CLOSEOUT.md)

## Ravel analyses and results

In the deposited human colorectal tumor data, the CD8-LAYN cluster had higher mean *PRKCH* RNA than CD8-GZMK in all seven paired tumor samples. The median within-sample difference was **+0.255** in mean log₂(1 + TPM). *PRKCQ* varied in direction. Two samples contributed just one CD8-LAYN cell each. The result describes transcript abundance in sampled cell states. Protein loss, kinase activity and cytokine competence each require their corresponding assay. [Paired contrasts](../../analysis/research/runs/m1_mann_2024_crc_context_v1/paired_contrasts.tsv) · [Results and limits](CLOSEOUT.md)

![Paired PRKCH and PRKCQ expression in seven colorectal tumor samples](../../analysis/research/runs/m1_mann_2024_crc_context_v1/crc_paired_tpm.png)

**Figure.** Each line connects two CD8 cell-state means within one GEO sample. The calculation uses author-processed Smart-seq2 TPM, including zero-expression cells. [Source values, script, and receipt](FIGURES.md)

## Data, methods, and open questions

Preparation-matched linear blot exposures and loading controls would support a numerical replay of the primary four-day PKCθ/PKCη comparison. Mouse-level recovery, sample-keyed phosphosite data and donor-keyed cytokines would distinguish more surviving cells from improved competence within a state. The closeout identifies the available evidence and missing input for each assay. [Reproduction instructions](REPRODUCE.md) · [Literature and S0–S4 closeout](CLOSEOUT.md) · [Original plan](ANALYSIS_PLAN.md) · [Evidence index](EVIDENCE.md)
