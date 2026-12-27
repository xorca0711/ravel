# Travaglini et al. (2020) — Anatomical cell diversity in the human lung

<a id="nb4-travaglini-nabhan-et-al-2020-human-lung-atlas"></a>

<a id="which-fibroblasts-contribute-to-a-lung-rna-signal"></a>

## Published findings

```text
Proximal and distal human lung tissue plus blood → RNA profiles of 58 populations
  ├─ Epithelium: SFTPC+ AT2 cells include intermixed WIF1-positive and WIF1-negative
  │  populations. Tissue RNA imaging locates the difference within alveoli.
  ├─ Stroma: among COL1A2+ fibroblasts, GPC3 marks alveolar fibroblasts whereas
  │  SERPINF1 marks adventitial fibroblasts concentrated around larger vessels.
  └─ Cross-species comparison: conserved cell identities can express important
     genes in different compartments. SERPINA1 is one example, with expression
     concentrated in human AT2 cells and mouse pericytes in the atlas.

Implication: a lung RNA measurement depends on the anatomical region, its cellular
             mixture and the species. A conserved gene name does not identify its source.
```

Single-cell profiles and tissue localization distinguished alveolar from adventitial fibroblasts. These annotations allow an apparent expression difference to be examined at a fixed mixture of subtypes. [Paper, Fig. 1e–f](https://doi.org/10.1038/s41586-020-2922-4) · [Anatomical validation and human–mouse expression comparisons](https://pubmed.ncbi.nlm.nih.gov/33208946/)

## Ravel analyses and results

In the two source donors with sufficient 10x coverage for Ravel’s comparison, adventitial cells made up roughly 75% and 9% of the sampled fibroblasts. The donor ratio of mean *C3* RNA per cell was 4.92 with those observed proportions and 1.27 with equal subtype weights. Much of the apparent difference depended on which fibroblasts were sampled. [Donor and subtype comparison](reports/RQ_SEQUENCE_RESULTS.md)

<details>
<summary>Additional analysis results</summary>

### Current evidence

The public matrices contain **75,071 cells**, matching the sum of Supplementary
Table 2 population rows but differing from the printed 75,066 total. MYRF/AT1
and TBX5/pericyte contrasts persist across eligible donors and alternative
comparators. Matched-region AT2-s contrasts remain too sparse for the planned
three-donor description.

C3 is adventitial-enriched in eligible original fibroblast comparisons and all
four eligible single-cell donors in Madissoon et al. The broader Hallmark
complement set does **not** transfer coherently. Chemokine directions depend on
assay, donor and cell/nucleus sampling. This motivates a conditional A22/A13
question about **subtype-specific C3-associated responses**, not an established
complement mechanism.

</details>

## Data and methods

The fixed-subtype comparison uses the two source donors with sufficient 10x fibroblast coverage. [Atlas sources and anatomical evidence](SOURCE_SYNTHESIS.md) · [Donor comparison](reports/RQ_SEQUENCE_RESULTS.md)

## Interpretation and open questions

Equal subtype weights reduce the *C3* donor ratio from 4.92 to 1.27 in these samples. Determining how much remains within a subtype requires adequate donor and subtype coverage.

## Figures and supporting documentation

| Study materials | Location |
|---|---|
| Data and design | [Sources and study design](DATASETS.md) |
| Computational methods | [Analysis code](scripts/) |
| Results | [Study results](reports/RQ_SEQUENCE_RESULTS.md) |
| Figures | [Figures and captions](FIGURES.md) |

### Study context and analysis history

**7 October P09 extension:** [fixed sensory-gene expression and transport](../../docs/portfolio_extensions/2026-10-07/g2_niche/RESULTS.md) is executed. Separate-gene enrichment and assay-sensitive co-detection support proposed [A31](../../RQ_Specified/Retired/A31_gria1_fibroblast_response/README.md); acute glutamate response remains unmeasured. [Full package/candidate audit](../../docs/portfolio_extensions/2026-10-07/g2_niche/AUDIT.md).

**Gate 2N, item N3 · source analysis complete; broader proposal plans structured 3 October 2026.**
The requested folder name is preserved. **Nb4** is the owner-selected analysis
label; early immutable `TN2020` records belong to this same analysis. Nb3 remains
the separate Nabhan 2026 study.

[A molecular cell atlas of the human lung from single-cell RNA sequencing](https://doi.org/10.1038/s41586-020-2922-4),
Nature 587, 619–625, joint first authors Travaglini and Nabhan.

This package reconstructs selected source results, audits donor/assay coverage,
executes sensitivity branches and tests fibroblast contrasts in a second atlas.
It is a **partial reproduction using a curated public release**, not a complete
refit of original clustering, differential-expression, spatial or species analyses.

| Start here | Contents |
|---|---|
| [Figure gallery](FIGURES.md) | 15 numbered research figures, PNG/SVG/PDF, captions and plotted-data links |
| [Reproduction review](reports/REPRODUCTION_REVIEW.md) | Source concordance, measurement, recoveries and failed gates |
| [Follow-up results](reports/FOLLOWUP_RESULTS.md) | Donor/assay/depth checks and independent-atlas pilot |
| [Genome-wide visual analysis](reports/EXTENDED_VISUAL_ANALYSIS.md) | t-SNE, new UMAP, donor PCA, GSEA and GO |
| [Sequential RQ results](reports/RQ_SEQUENCE_RESULTS.md) | Three count-based branches, narrowing decisions, preserved endpoint gates |
| [Broader proposal plans](reports/proposals/README.md) | Nine candidate questions, separate pipelines, source requirements, figures and execution queue |
| [RQ pipelines](reports/RQ_PIPELINES.md) | Earlier executed scope, ordered execution and cross-study evidence |
| [RQ derivation](reports/RQ_DERIVATION.md) | Narrowed candidates, rivals and next discriminating evidence |
| [Execution and verification](EXECUTION.md) | Commands, software, immutable runs and verification |
| [Public datasets](DATASETS.md) | Used versus inspected sources, versions, hashes and access limits |
| [Source synthesis](SOURCE_SYNTHESIS.md) / [note reconciliation](NOTE_RECONCILIATION.md) | Paper reading card and corrections to hand-made notes |
| [Repository context](REPOSITORY_CONTEXT.md) / [original plan](ANALYSIS_TRIAL_PLAN.md) | Hierarchy, neighboring precedents and original gates |
| [Original candidates](CANDIDATE_HYPOTHESES.md) / [initial intake](reports/INTAKE.md) | Historical pre-execution reasoning |

**Sequential RQ follow-through completed 3 October 2026:** composition accounting, fixed chemokine-endpoint comparison and MYRF reference diagnostics. Read the [full results](reports/RQ_SEQUENCE_RESULTS.md) before interpreting these as tests of epithelial intervention or mature contribution.

**Broader planning revision, 3 October 2026:** [Nb4-P01–P09](reports/proposals/README.md) cover model transfer, evolutionary redistribution, IPF context, immune tissue association, myeloid identity/state, AT2 heterogeneity, regional epithelium, vascular/mural specialization and fibroblast sensory candidates. These are structured proposals; no new numerical run or A24/A25 assignment is implied.

<a id="figure-gallery"></a>

### Study figures

[Open all 15 figures and captions](FIGURES.md): source coverage, marker dot plots,
external transfer, depth controls, deposited t-SNE, new stromal UMAP, donor PCA,
genome-wide agreement, GSEA and GO.

![Fibroblast transfer across assays and cohorts](figures/publication_v1/03_fibroblast_transfer.png)

<a id="workflow-and-ownership"></a>

### Analysis provenance

```mermaid
flowchart LR
    A[Paper, notes, supplements] --> B[Metadata and source audit]
    B --> C[Targeted reproduction]
    C --> D[Coverage, assay, depth and comparator checks]
    D --> E[Independent atlas pilot]
    E --> F[Genome-wide and pathway diagnostics]
    F --> G[Conditional RQ derivation]
```

`config/` holds specifications and manifests; `scripts/` executable analysis;
`runs/` immutable evidence; `reports/` interpretation; `figures/` generated
exports and render records. Source PDFs, private notes, matrices and cached
arrays remain in ignored `raw_data/travaglini_nabhan_2020/`. Existing MSigDB
files are reused from `raw_data/msigdb/`; source payloads are not redistributed.

Shared question ownership remains in [RQ_Specified](../../RQ_Specified/README.md)
and the [canonical register](../../RESEARCH_QUESTIONS.md). No new A-number or
claim grade is assigned. Paper-specific outcomes remain here; shared indexes
contain navigation and dataset provenance.
