# Ravel: Public Omics Reanalysis of Cellular States, Tissue Homeostasis and Disease

[![Repository checks](https://github.com/xorca0711/ravel/actions/workflows/repository-checks.yml/badge.svg)](https://github.com/xorca0711/ravel/actions/workflows/repository-checks.yml)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)

Ravel grew out of a question about lung repair after influenza. How do inflammatory
signals from immune and stromal cells shape the states that alveolar epithelial
cells enter after injury, and what determines whether those states lead to
functional repair or persistent remodelling?

The project reads primary literature critically and reanalyses public data on cell
identity, signalling and function. Analyses cover single-cell and bulk RNA
sequencing, RNA–chromatin comparisons, and accessible spatial, imaging,
perturbation and clonal measurements. Each study starts with a published finding
and a defined comparison, and keeps its own biological units and interpretation
limits. Mixed and unfavorable results stay in the record.

**Research interests** · What tissues keep after inflammation · epigenetic memory
and persistent cell states · repair, remodelling and ageing shaped by inflammatory
history.

**Related interests** · Epithelial–immune–stromal crosstalk · immune and tissue
metabolism · cell fate and lineage dynamics.

A difference between disease and control is not by itself something retained.
Where the data allow, the repository separates persistence after recovery from
ongoing stimulation, shifts in cell composition and clonal selection.

## How the project developed

The question started in the lung. In a 2026 undergraduate project on repair after
influenza, injury-associated epithelial states were still present well after the
injury. Ravel began that August with public lung atlases and became a reading
sequence in September. The reading moved the question from which state a cell is in
to what a tissue keeps once inflammation ends.

The repository was renamed from `scRNA_seq` on 7 October 2026
([migration record](docs/migrations/2026-10-07-ravel/README.md)), when the work had
become paper-driven reanalysis across tissues and measurement types. The
[article index](Research%20Article/README.md#reading-gates) describes the reading
gates in the order they opened.

**Where it stands.** The [article index](Research%20Article/README.md) covers
38 papers, and the [question register](RESEARCH_QUESTIONS.md) holds 45 questions,
A0–A44. A0–A36 were developed in [RQ_Specified](RQ_Specified/README.md), which lists
all 45; the homes of A37–A44 are pointer pages, because their evidence stays in the
packages.
[A37–A44](RESEARCH_QUESTIONS.md#package-held-research-questions-a37a44) came from the
Nabhan 2026, Pestal 2025 and Mu 2026 rounds. Their evidence stays in those paper
packages, where new questions are now developed.

**Recent work.** December's rounds covered alveolar repair
([Nabhan 2026](Research%20Article/gate2_N2_nabhan_2026/README.md)), macrophage
identity ([Pestal 2025](Research%20Article/gate3_2R_B2_pestal_2025/README.md)), gene
silencing ([Divekar 2026](Research%20Article/gate3_2R_N2_divekar_2026/README.md)) and
blood stem-cell ageing
([Mu 2026](Research%20Article/gate3_2R_C1_mu_2026/README.md)). Each package gives its
results and what is still unmeasured.

## Start here

The [confirmed study priorities](RQ_Specified/README.md#working-priorities) carry four of 45 questions forward, leave 25 awaiting data and retire 16 from further analysis of the current material.

| What you need | Where to start |
|---|---|
| Browse related biological topics across questions and papers | [Topic map](docs/guides/RESEARCH_TOPICS.md) |
| Source papers, current question work and results | [Research article roadmap](Research%20Article/README.md) |
| Canonical list of A-series questions and their rationale | [Question register](RESEARCH_QUESTIONS.md) |
| How the A-series questions were developed, with their results | [RQ_Specified, the earlier working area](RQ_Specified/README.md) |
| Public-data use, local deposits and eligibility | [Single source register](docs/DATASETS.md) |
| Current results and remaining work | [Project state](PROGRESS.md) |
| Evidence grades, corrections and negative results | [Claim summary](docs/CLAIM_SUMMARY.md) · [Negative results](docs/NEGATIVE_RESULTS.md) |
| Reproduction and research development | [Reproducibility](REPRODUCIBILITY.md) · [Research governance](docs/RESEARCH_GOVERNANCE.md) · [Documentation index](docs/README.md) |

## Bioinformatics methods in practice

Selected results from completed repository analyses. The panel highlights
single-cell, epigenomic, spatial and statistical workflows; each preview opens
the full-resolution figure, with methods and source values linked below.

| Single-cell RNA · UMAP | Patient-paired expression · PCA and heatmaps |
|---|---|
| [![Stromal UMAP with cell identity, donor, anatomy and C3 expression](Research%20Article/gate2_N3_travaglini_nabhan_lung_atlas_2020/figures/extended_v2/07_stromal_umap.png)](Research%20Article/gate2_N3_travaglini_nabhan_lung_atlas_2020/figures/extended_v2/07_stromal_umap.png) | [![Patient-level epithelial pseudobulk PCA, paired contrasts and programme heatmap](analysis/figures/rq/rq_a11_epithelial_programs.png)](analysis/figures/rq/rq_a11_epithelial_programs.png) |
| Variable-gene selection, PCA and neighborhood embedding of 5,033 stromal cells, with donor and anatomical structure visible. **Transcriptional neighborhoods**, without lineage inference. [Methods and data](Research%20Article/gate2_N3_travaglini_nabhan_lung_atlas_2020/FIGURES.md#figure-7-new-stromal-umap-with-technical-context). | Seventy patient–histology pseudobulks and 23 matched normal/LUAD pairs. PCA, within-patient contrasts and fixed-programme heatmaps retain the **patient as the comparison unit**; histology does not establish malignant-cell identity. [Methods and data](analysis/figures/rq/README.md#a11). |

| CUT&Tag · Histone signal tracks | Gene-set enrichment · Dot heatmaps |
|---|---|
| [![Three loci with histone-mark and H3-control tracks across induced alveolar states](RQ_Specified/A1_transitional_epithelial_state_distinction/figures/second_batch_verified/a1_histone_loci.png)](RQ_Specified/A1_transitional_epithelial_state_distinction/figures/second_batch_verified/a1_histone_loci.png) | [![Mouse and human Hallmark enrichment with intergene-correlation sensitivity](Research%20Article/gate2_N2_nabhan_2026/figures/followup_v1/Nb3_F08_hallmark_context.png)](Research%20Article/gate2_N2_nabhan_2026/figures/followup_v1/Nb3_F08_hallmark_context.png) |
| Native-assembly locus profiles retain H3 controls and both preparations per state. **One iPSC line**; CPM-scaled signal is descriptive and does not measure absolute occupancy. Linked results include promoter-window and alternate-TSS sensitivity. [Methods and data](RQ_Specified/A1_transitional_epithelial_state_distinction/figures/README.md#direct-histone-profiles-and-controls). | Rank-based testing and multiple-testing correction compare programmes across targets and species. **Intergene-correlation sensitivity** is displayed alongside enrichment; these exploratory RNA results do not measure pathway activity. [Methods and data](Research%20Article/gate2_N2_nabhan_2026/FIGURES.md#figure-8-hallmark-context-and-correlation-sensitivity). |

| Spatial transcriptomics · Tissue maps | Compass · Ranked metabolic-reaction scores |
|---|---|
| [![Whole-section spatial RNA maps for four genes in paired lung-lesion sections](Research%20Article/gate2_C3_yu_lee_choi_min_2026/figures/human_spatial_measured_maps.png)](Research%20Article/gate2_C3_yu_lee_choi_min_2026/figures/human_spatial_measured_maps.png) | [![Ranked correlations for 83 Compass-scored reaction directions, with PGAM highlighted](analysis/research/runs/wp_figures_v2/figure_5_compass_reactions.png)](analysis/research/runs/wp_figures_v2/figure_5_compass_reactions.png) |
| Barcode–coordinate checks, spot QC and shared per-gene scales locate RNA in tissue. This illustration shows **two sections from one patient**; mixed-cell spots do not identify direct cell contact. [Methods and data](Research%20Article/gate2_C3_yu_lee_choi_min_2026/trials/u5_spatial_context/REPORT.md). | Spearman correlations between **83 Compass-scored reaction directions** and the pathogenicity score of Th17n micropools. PGAM is highlighted. The figure shows RNA-derived model scores from a bounded version-and-input sensitivity analysis. [Methods and data](Research%20Article/gate2_W2_wagner_Th17_PGAM/FIGURES.md#figure-5-pgam-keeps-the-published-negative-sign-but-is-not-the-most-distinctive-reaction). |

[Ravel figure standard and four current galleries](docs/guides/FIGURE_STANDARD.md)

These figures show measured data and analyses derived from them, with source
reuse and interpretation limits retained. Complete galleries and current
research status remain in the
[article](Research%20Article/README.md) and [question](RQ_Specified/README.md) indexes.

## How it works

Findings can revise an earlier question, connect separate questions or close a
branch that the evidence does not support.

1. **Read the paper.** Examine its question, design and findings, and identify
   accessible data and source limitations.
2. **Reanalyse eligible data.** Reproduce accessible findings and test defined
   comparisons with suitable quality control, biological units and sensitivity checks.
3. **Develop a research question.** Connect published findings and repository
   observations through the [literature workflow](docs/governance/LITERATURE_WORKFLOW.md),
   and state the remaining gap.
4. **Investigate the question.** Plan it in the
   [paper package](Research%20Article/README.md) it came from, qualify inputs, and
   freeze a versioned contract before a new analysis. Retain prior outcome exposure
   and all results.
5. **Connect the evidence.** Compare phenotypes and measurements across studies.
   Check shared samples and gene sets before treating agreement as independent
   replication.
6. **Evaluate what changed.** Decide whether the evidence narrows an explanation,
   supports a description or prediction, limits generalization, or leaves the
   comparison unresolved. Comparisons that need new experiments stay proposed, with
   the missing measurements stated.

Completing an analysis can resolve a data limitation while the biological hypothesis
stays open. The [research architecture](docs/RESEARCH_ARCHITECTURE.md) explains the
evidence layers. The
[older remaining-work ledger](docs/history/planning/REMAINING_WORK.md) preserves dated
package decisions.

## How the research is organized

Paper packages own source context, study-specific analyses and new question work.
The question register owns stable A-series identities, and
[dossiers](docs/research_dossiers/README.md) hold the argument and proposed tests.
The research registry locates contracts, execution receipts and versioned outputs.
Registration or successful execution does not imply scientific acceptance.

## Datasets

The [single public-source register](docs/DATASETS.md) lists sources that were used,
inspected, rejected, pending or kept as references, each linked to its decision and
evidence. Reused cohorts do not become independent replication. Local raw caches are
ignored and are not supplied by a fresh clone.

## Try it yourself

Use a clone with full Git history and Python 3.12. The first command restores the
archived Choi outputs and verifies their hashes. The original raw datasets are not
required. A [reading-only checkout](REPRODUCIBILITY.md#documentation-only-checkout)
is also available.

```bash
python analysis/scripts/restore_published_outputs.py
python analysis/scripts/validate_repository.py
python -m unittest discover -s analysis/tests -q
```

These checks cover artifact consistency and selected numerical contracts, not every
scientific result. Scientific reruns need the inputs and run-specific instructions in
[REPRODUCIBILITY.md](REPRODUCIBILITY.md). Preserve completed evidence directories when
running a new version.

## Repository map

```text
RESEARCH_QUESTIONS.md       canonical biological questions and readiness
Research Article/           source studies, paper analyses, new questions and galleries
RQ_Specified/               earlier A-series plans, scripts and results
analysis/                   shared code, resources, corrections and figures
analysis/research/          question registry, contracts and execution receipts
docs/DATASETS.md            dataset roles, units and eligibility map
docs/portfolio_extensions/  grouped reviews, extension results and synthesis
docs/audits/                reviews, corrections and evidence checks
CLAIMS.md                   historical graded evidence register
PROGRESS.md                 current state and handoff
DEVELOPMENT.md              responsibility and decision history
AI_CONTEXT.md               working context for agents
```

The [structure contract](docs/guides/REPOSITORY_STRUCTURE.md) defines ownership and
identifier scope. [References](REFERENCES.md) and study reports give source citations.
[DEVELOPMENT.md](DEVELOPMENT.md) records AI assistance, responsibility and rejected or
revised proposals.

## Still open

Open requirements differ by question: independent replication, linked early and later
measurements, qualified source metadata or a direct functional endpoint. Age,
genotype, processing and cell mixtures can remain alternative explanations. Molecular
scores alone do not establish fate or causality.

## Licence

Code and original written material are copyright 2026 Xorca; no reuse licence
is granted. See [LICENSE](LICENSE). Source papers and public datasets retain
their respective authors' and publishers' rights.
