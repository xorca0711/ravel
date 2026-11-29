# Mann et al. (2024) — Different signaling interpretations by PKC eta and theta control T cell function and exhaustion

**Gate 3 · second round · M1** · [Preprint version analyzed](https://doi.org/10.1101/2024.09.26.615103) · [Results and literature](CLOSEOUT.md) · [Figure gallery](FIGURES.md)

## Published findings

```text
How does a CD8 T cell’s stimulation history change its next response?
The paper followed PKC isoform abundance after sustained signaling, then
measured how many cells were recovered, which subsets they occupied, and
which cytokines they produced. A larger surviving population and improved
function per cell can each contribute to the response.
```

The four-day protein blots, mouse transfers and human CAR-T assays address different parts of that question. The paper reports substantial changes in recovered cells in some settings alongside weaker functional changes. In human cells, the reported PRKCH knockout had little cytokine effect under the tested conditions. [Paper and assay locators](CLOSEOUT.md)

## Ravel analyses and results

In the deposited human colorectal tumor data, the CD8-LAYN cluster had higher mean *PRKCH* RNA than CD8-GZMK in all seven paired tumor samples. The median within-sample difference was **+0.255** in mean log₂(1 + TPM). *PRKCQ* varied in direction. Two samples contributed just one CD8-LAYN cell each. The result describes transcript abundance in sampled cell states. Protein loss, kinase activity and cytokine competence each require their corresponding assay. [Paired contrasts](../../analysis/research/runs/m1_mann_2024_crc_context_v1/paired_contrasts.tsv) · [Results and limits](CLOSEOUT.md)

![Paired PRKCH and PRKCQ expression in seven colorectal tumor samples](../../analysis/research/runs/m1_mann_2024_crc_context_v1/crc_paired_tpm.png)

**Figure.** Each line connects two CD8 cell-state means within one GEO sample. The calculation uses author-processed Smart-seq2 TPM, including zero-expression cells. [Source values, script, and receipt](FIGURES.md)

## Data, methods, and open questions

Preparation-matched linear blot exposures and loading controls would support a numerical replay of the primary four-day PKCθ/PKCη comparison. Mouse-level recovery, sample-keyed phosphosite data and donor-keyed cytokines would distinguish more surviving cells from improved competence within a state. The closeout identifies the available evidence and missing input for each assay. [Reproduction instructions](REPRODUCE.md) · [Literature and S0–S4 closeout](CLOSEOUT.md) · [Original plan](ANALYSIS_PLAN.md) · [Evidence index](EVIDENCE.md)
