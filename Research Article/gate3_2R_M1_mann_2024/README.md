# Mann et al. (2024) — Different signaling interpretations by PKC eta and theta control T cell function and exhaustion

**Gate 3 · second round · M1** · [Preprint version analyzed](https://doi.org/10.1101/2024.09.26.615103) · [Results and literature](CLOSEOUT.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
Persistent stimulation → changing PKC balance in CD8 T cells
  ├─ Chronic infection · progenitor cells, PKCθ high | terminal cells, PKCη high
  │    ├─ θ loss → lower early progenitor fraction → cell loss after day 14
  │    └─ η loss → higher day-28 progenitor fraction, ↑ IFNγ/TNF on restimulation
  ├─ Stabilized θ
  │    ├─ Infection → ~10× as many virus-specific cells, little functional change
  │    └─ Tumor → more IFNγ in recovered cells, slower tumor growth
  └─ Human CAR T cells · θ loss → lower cytokine response | η loss → little change
       CK1 inhibition → TNF recovery in θ-deficient cells

Implication → Stimulation history changes how CD8 cells respond to later antigen.
              Population persistence and cytokine competence can change separately.
```

Sustained PKC stimulation in culture depleted PKCθ while PKCη remained detectable. Phosphoproteomics and proximity assays implicated casein kinase 1 (CK1) in the PKCη-associated response. Mouse CK1γ2 perturbation and human CK1 inhibition support a functional contribution. Direct phosphorylation of CK1γ2 by PKCη remains untested here. [Mann et al., September 2024 preprint, Figs. 1B–K, 2F, 3D–M and 4–6](https://doi.org/10.1101/2024.09.26.615103)

## Ravel analyses and results

In the deposited human colorectal tumor data, the CD8-LAYN cluster had higher mean *PRKCH* RNA than CD8-GZMK in all seven paired tumor samples. The median within-sample difference was **+0.255** in mean log₂(1 + TPM). *PRKCQ* varied in direction. [Paired contrasts](../../analysis/research/runs/m1_mann_2024_crc_context_v1/paired_contrasts.tsv) · [Results and limits](CLOSEOUT.md)

## Data and methods

GSE146771 provides author-processed Smart-seq2 TPM for human colorectal tumor cells. Ravel averaged log₂(1 + TPM), including zeros, within each CD8 cluster and paired the two means within each of seven tumor samples. Mouse transfers, protein blots and human CAR-T cytokines were assessed from published panels. [Reproduction instructions](REPRODUCE.md) · [Assay-by-assay closeout](CLOSEOUT.md)

## Interpretation and open questions

Higher *PRKCH* RNA in CD8-LAYN cells supports a state-associated transcript difference. Protein abundance and kinase activity require separate measurements. Preparation-matched blot exposures and loading controls would quantify the four-day PKCθ/PKCη comparison. Mouse-level recovery and cytokines measured within the same state would distinguish more surviving cells from greater responsiveness per cell. [Literature and source limits](CLOSEOUT.md)

## Figures and supporting documentation

[Figure gallery](FIGURES.md) · [Source tables, scripts and run receipts](EVIDENCE.md) · [Analysis plan](ANALYSIS_PLAN.md)

![Paired PRKCH and PRKCQ expression in seven colorectal tumor samples](../../analysis/research/runs/m1_mann_2024_crc_context_v1/crc_paired_tpm.png)

Each line connects the two cluster means in one tumor sample. Two samples contributed a single CD8-LAYN cell each. [Sample means](../../analysis/research/runs/m1_mann_2024_crc_context_v1/sample_summary.tsv) · [Generating script](scripts/crc_context_v1.py) · [Run receipt](../../analysis/research/runs/m1_mann_2024_crc_context_v1/receipt.json)
