# Ravel: Public Omics Reanalysis of Cellular States, Tissue Homeostasis and Disease

[![Repository checks](https://github.com/xorca0711/ravel/actions/workflows/repository-checks.yml/badge.svg)](https://github.com/xorca0711/ravel/actions/workflows/repository-checks.yml)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)

Ravel grew out of a question about lung repair after influenza. How do inflammatory
signals from immune and stromal cells shape the states that alveolar epithelial
cells enter after injury, and what determines whether those states lead to
functional repair or persistent remodelling?

The project uses critical reading of primary literature and reanalysis of public
data to investigate cell identity, signalling and function across tissues and
experimental contexts. Analyses include single-cell and bulk RNA
sequencing, RNA–chromatin comparisons, and accessible spatial, imaging,
perturbation and clonal measurements. Each study retains its own biological
units, measured endpoints and interpretation limits.

Each study starts with a published finding and a defined comparison. Positive,
mixed and unfavorable results can narrow the biological context, reveal a failed
generalization or identify a measurement needed to answer the next question.

**Research interests** · What a tissue keeps after inflammation resolves.
Epigenetic regulation, inflammatory memory and the persistence of
injury-associated cell states · how a retained state shapes the next response:
repair, pathological remodelling, or the decline that accumulates with age ·
the measurements that would tell those apart.

**Related interests** · Epithelial–immune–stromal crosstalk and spatial niches ·
metabolic regulation of immune and tissue function · cell fate and lineage
dynamics. The question began in lung repair after influenza and is not specific
to one organ.

A difference between disease and control is not by itself something retained.
Where the data allow, the repository separates persistence after recovery from
ongoing stimulation, shifts in cell composition and clonal selection.

## How the project developed

The question started in the lung. In a 2026 undergraduate project on repair after
influenza, injury-associated epithelial states were still present well after the
injury, which raised the question of why they remain and how they relate to
recovery.

Ravel began in August 2026 with the reanalysis of public lung atlases. On 9
September it became a reading sequence of eleven papers around one question: which
epithelial and immune-state programmes distinguish productive lung repair from
persistent dysplastic remodelling after inflammatory injury? The papers were grouped
into numbered gates. A gate says why a paper is being read. It is not a grade of
evidence.

The reading followed the question's own order: which states alveolar cells enter,
then what decides the outcome once they are in them, which brought in niche signals,
immune and stromal crosstalk, and metabolism. Reading those papers moved the
question. If a state can persist after the signal that produced it is gone, the
thing to ask is not which state a cell is in, but what a tissue keeps once
inflammation ends, and whether RNA returning to baseline means anything has
returned.

In the order they opened:

- **Gate 1 · Lung injury and repair.** Which states alveolar cells enter after
  injury, which niche signals guide them, and how new data map to a reference atlas.
- **Gate 2 · What shapes the outcome.** Split into three branches on 15 September:
  alveolar states in fibrosis and early tumours (2C), niche signals with human lung
  and mouse ageing atlases (2N), and metabolism in T cells and lung fibrosis (2W).
- **Gate 3 · Immune regulation.** In the plan from the start. 3A asks whether a
  cytokine's protective and inflammatory effects can be separated. 3B asks what
  keeps regulatory T cells stable and what follows when they change. Paused in
  September, its papers were analysed from late October. The two lung pilots first
  meant to open these branches remain unrun.
- **Gate 4 · One topic at a time.** Opened on 19 November on the question the
  earlier reading had raised, with epigenetic and inflammatory memory (4M) read
  across skin, gut and lung rather than in one organ: what a tissue retains after
  inflammation, and how that changes the response to a later challenge.
- **Gate 3, second round.** Nine papers added from 26 to 30 November, after Gate 4
  had opened, and from the same turn: having asked what an epithelium retains, the
  next question was where else a history is held. They cover macrophage identity,
  blood stem-cell ageing, heritable gene silencing, and how T and NK cells respond
  after prolonged stimulation.

The repository was renamed from `scRNA_seq` to Ravel on 7 October 2026
([migration record](docs/migrations/2026-10-07-ravel/README.md)), when the work was
no longer one assay but paper-driven reanalysis across tissues and measurement
types.

**Where it stands.** The [article index](Research%20Article/README.md) covers
38 papers, and the [question register](RESEARCH_QUESTIONS.md) holds 45 questions,
A0–A44. A0–A36 were developed in [RQ_Specified](RQ_Specified/README.md), which
keeps their homes, dossiers and illustrations. New questions are now developed
inside the paper packages, beside their results, and registered as package-held:
[A37–A44](RESEARCH_QUESTIONS.md#package-held-research-questions-a37a44), added on
27 December from the Nabhan 2026, Pestal 2025 and Mu 2026 rounds, keep a dossier
and the hypothesis hash the register pins, and their evidence stays in those three
packages rather than in a question home of its own. Each of the eight names a
measurement that does not exist yet.

**Recent work.** December's rounds took eight questions on alveolar repair from
[Nabhan 2026](Research%20Article/gate2_N2_nabhan_2026/README.md), eight on macrophage
identity from [Pestal 2025](Research%20Article/gate3_2R_B2_pestal_2025/README.md) and
seven on gene silencing from
[Divekar 2026](Research%20Article/gate3_2R_N2_divekar_2026/README.md), which was then
extended to paired skin samples. A fourth round took eight on blood stem-cell ageing
from [Mu 2026](Research%20Article/gate3_2R_C1_mu_2026/README.md): the lineage
difference in endurance after myeloid transfer also appeared in lung structure, and
the donor advantage held through secondary transplantation, while only three of
sixteen inflammatory promoters kept one direction across both histone marks and
accessibility through every single-library omission. The withdrawal and recovery
comparison with identified descendants that would settle persistence has not been
made. Each package states what is still unmeasured.

Dated work is in [PROGRESS.md](PROGRESS.md), and earlier decisions are in
[DEVELOPMENT.md](DEVELOPMENT.md).

## Start here

The [confirmed study priorities](RQ_Specified/README.md#working-priorities) carry four of 45 questions forward, leave 25 awaiting data and retire 16 from further analysis of the current material. The eight registered on 27 December 2026 each await a measurement that does not exist yet.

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

The research moves through six stages. Findings can revise an earlier question,
connect previously separate questions or close a branch that the evidence does
not support.

1. **Read the paper.** Examine its question, design, findings and unresolved issues;
   identify accessible data and source-specific limitations.
2. **Reanalyse eligible data.** Reproduce accessible findings and test defined
   comparisons with appropriate quality control, biological units and sensitivity checks.
3. **Develop a research question.** Connect published findings and repository
   observations through the [literature workflow](docs/governance/LITERATURE_WORKFLOW.md).
   State the remaining gap, informative comparison and interpretation limit.
4. **Investigate the question.** Develop its plan in the
   [paper package](Research%20Article/README.md) it came from, qualify inputs, and
   freeze a versioned contract before running a new analysis. Retain prior outcome
   exposure and all results.
5. **Connect the evidence.** Assess recurring phenotypes, complementary measurements
   and differences across studies. Check shared samples and gene sets before
   interpreting agreement as independent replication or biological convergence.
6. **Evaluate what changed.** Decide whether the evidence narrows an explanation,
   supports a description or prediction, limits generalization, or leaves the
   comparison unresolved. For confirmatory testing, define predictions and
   contrary outcomes in advance. Comparisons requiring new experiments remain
   proposed, with the missing measurements stated.

Different questions are at different stages. Completing an analysis can resolve a
measurement or data limitation while leaving the biological hypothesis open. The
[research architecture](docs/RESEARCH_ARCHITECTURE.md) explains the evidence layers,
while [current project state](PROGRESS.md), the [question homes](RQ_Specified/README.md)
and [article reports](Research%20Article/README.md) locate active dependencies.
The [older remaining-work ledger](docs/history/planning/REMAINING_WORK.md)
preserves dated grounding and package decisions.

## How the research is organized

Paper packages own source context, study-specific analyses and new question work.
The canonical question register owns stable A-series identities. The
[RQ_Specified](RQ_Specified/README.md) workspaces and
[dossiers](docs/research_dossiers/README.md) hold the evidence and proposed tests
developed for those questions.
The research registry locates prospective contracts, execution receipts and
versioned outputs. Registration or successful execution does not imply scientific
acceptance; dated reports preserve earlier results and corrections.

## Datasets

The [single public-source register](docs/DATASETS.md) lists sources used in
analyses, inspected or rejected for particular comparisons, pending qualification,
and retained as search leads or references. Each entry links its decision and
source evidence. Parent accessions and reused cohorts do not become independent
replication.

The same page links dated local-directory/file inventories. Local raw caches
are ignored and are not supplied by a fresh clone. Source use, accession mentions
and files present on one machine are distinct records.

## Try it yourself

Use a clone with full Git history and Python 3.12. The first command restores
the archived Choi outputs and verifies their hashes. The checks do not require
the original raw datasets. See the [verification guide](REPRODUCIBILITY.md)
for a [reading-only checkout](REPRODUCIBILITY.md#documentation-only-checkout)
or verification with a local archive.

```bash
python analysis/scripts/restore_published_outputs.py
python analysis/scripts/validate_repository.py
python -m unittest discover -s analysis/tests -q
```

These checks cover artifact consistency and selected numerical contracts;
they do not reproduce every scientific result. Scientific reruns require the
inputs, dependencies and run-specific instructions in
[REPRODUCIBILITY.md](REPRODUCIBILITY.md). Completed evidence directories should
be preserved when running a new version.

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
identifier scope. [References](REFERENCES.md) and study reports provide source
citations. [DEVELOPMENT.md](DEVELOPMENT.md) records AI assistance, responsibility
and rejected or revised proposals.

## Still open

Open requirements differ by question: independent biological replication,
linked early/later measurements, qualified source metadata or a direct functional
endpoint. Some repair comparisons lack a common functional outcome. Age,
genotype, processing and cell mixtures can remain alternative explanations.
Molecular scores alone do not establish fate or causality. Negative results,
stopped branches and corrections remain part of the evidence record.

## Licence

Code and original written material are copyright 2026 Xorca; no reuse licence
is granted. See [LICENSE](LICENSE). Source papers and public datasets retain
their respective authors' and publishers' rights.
