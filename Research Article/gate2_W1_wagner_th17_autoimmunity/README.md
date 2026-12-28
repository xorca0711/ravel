# Wagner et al. (2021) — Polyamine metabolism and Th17 cell differentiation

<a id="wagner-2021-th17-metabolism-and-autoimmunity"></a>

<a id="from-a-metabolic-prediction-to-a-t-cell-phenotype"></a>

## Published findings

```text
Single-cell profiles from pathogenic and nonpathogenic Th17 cultures
  ├─ Compass combines RNA with a metabolic network to rank feasible reactions.
  │  Reactions in arginine and polyamine metabolism distinguish the two Th17 programs.
  └─ Biochemical and perturbation assays test that prediction
       ├─ Ornithine is a precursor for putrescine and downstream polyamines.
       │  Perturbing the synthetic enzyme ODC1 or the catabolic enzyme SAT1 alters
       │  the balance of polyamines and reduces Th17 effector cytokine production.
       └─ Blocking polyamine synthesis shifts gene expression toward Foxp3-associated
          regulation. Autoimmune disease assays test the tissue consequence separately.

Implication: polyamine metabolism helps maintain the Th17 effector program. Cytokine
             and disease measurements supply evidence beyond the RNA-based flux prediction.
```

Biochemical measurements and polyamine-pathway perturbations connected predictions from Compass to cytokine production and T-cell gene expression. [Paper, Figs. 4–6](https://doi.org/10.1016/j.cell.2021.05.045)

<details>
<summary>Detailed published evidence</summary>

<a id="evidence-logic"></a>

### Experimental basis of the findings

```mermaid
flowchart LR
    R[RNA plus metabolic network] --> C[Compass potential-activity scores]
    C --> Q[Reaction-specific hypotheses]
    Q --> B[Separate biochemical and perturbation evidence]
    B --> T[T-cell RNA, chromatin and functional endpoints]
    T -. proposed transfer requires new evidence .-> L[Lung state and repair questions]
```

The proposed bridge is that a metabolic feature might distinguish regulatory
competence within a supported cell state. Its strongest rival is that RNA scores
track activation, growth, current exposure or population selection. A score
alone does not choose between these explanations. Independent functional and
history-linked measurements are missing for the lung bridge.

</details>

## Ravel analyses and results

Ravel revisited the culture RNA. After polyamine synthesis was inhibited with DFMO, the Th17 gene program shifted lower and the Treg program higher in two source experiments, including in the JMJD3-deficient condition. Whether individual cells acquired stable suppressive function remains open. [Animal-blocked RNA comparisons](MODEL_RESULTS.md)

## Data and methods

Ravel compared DFMO-treated and control cultures in two deposited mouse RNA series with animal-blocked models. [Experimental design and fitted contrasts](MODEL_RESULTS.md)

## Interpretation and open questions

The Th17-associated RNA program decreased and the Treg-associated program increased. Individual-cell conversion and lasting suppressive capacity require separate measurements.

<details>
<summary>Interpretation and related questions</summary>

<a id="current-decision"></a>

### Current interpretation

The executed evidence and all six branch dispositions are organized in the
[pre-RQ report](PRE_RQ_EVIDENCE.md). Stop before deriving new questions. Exact
manuscript concordance and held assay stages require the specified missing
sources or runtime; all branches remain available without ranking or acceptance.

Published figures, notes and tutorial outputs have already been viewed. Future
reanalysis is outcome-exposed. The first [frozen metadata contract](config/source_qualification_v1.json)
and [verified result](RESULTS.md) establish exact source membership. Later stages
require their own frozen code, input hashes, methods and qualified environment. [Governance](../../docs/RESEARCH_GOVERNANCE.md) and the
[literature workflow](../../docs/governance/LITERATURE_WORKFLOW.md) govern execution.
No global A identifier, claim grade, laboratory protocol or owner retain/reject
decision is created here. Private PI/placement planning remains outside Git.

</details>

## Figures and supporting documentation

| Study materials | Location |
|---|---|
| Data and design | [Sources and study design](DATASETS.md) |
| Computational methods | [Analysis code](scripts/) |
| Results | [Study results](MODEL_RESULTS.md) |
| Figures | [Figures and captions](FIGURES.md) |

### Study context and analysis history

**Later Wg-P06 context — 3 November 2026:** the [Yadav source/extension package](../gate2_W3_yadav_2025/README.md)
and [three-plan follow-up workspace](../../RQ_Specified/Yadav_followups_20261031/README.md)
now carry completed bounded source work and precise remaining substrate/routing
holds. Earlier P06 specification-only statements are historical. This does not
complete Wg R2/R4/R5 or make the separately registered [A32](../../RQ_Specified/Retired/A32_myeloid_arg1_matrix_epithelial_recovery/README.md)
epithelial question a Wagner reproduction.

**4 October 2026: six provisional derivation cards drafted and checked against
the recent merged framing standards. P03/P06 are biological hypotheses; P04 is a
model-discrimination companion with a directional gap; P05 is a predictive
companion proposed for A1; P01/P02 qualify measurements. No new canonical A ID or
human acceptance is recorded. R0/R1/R3 and eight formal plates remain unchanged;
R2/R4/R5 are held.**

Start with the [derived questions](rq_derivation/README.md),
[source grounding](rq_derivation/SOURCES_AND_GROUNDING.md) and
[scientific review packet](rq_derivation/REVIEW.md), with the
[current framing audit and remaining gaps](rq_derivation/FRAMING_AUDIT_2026-10-04.md).

Earlier evidence: the [pre-derivation review](pre_rq_review/README.md), its
[extension and RQ overlap map](pre_rq_review/EXTENSIONS_AND_OVERLAPS.md),
then the [pre-RQ evidence report](PRE_RQ_EVIDENCE.md) and
[source-aligned RNA results](MODEL_RESULTS.md).

Start with [current results](RESULTS.md), [figures and captions](FIGURES.md),
[initial bulk RNA findings](BULK_RESULTS.md),
[Figure 3 conditions and reaction-by-reaction differences](FIGURES.md#figure-3-which-reaction-scores-differ), the [six-branch precedent review](PRECEDENT_REVIEW.md)
and [finished/remaining jobs and handoff](HANDOFF_2026-10-04.md).

[Wagner et al., Cell 184, 4168-4185.e21 (2021)](https://doi.org/10.1016/j.cell.2021.05.045),
*Metabolic modeling of single Th17 cells reveals regulators of autoimmunity*.
This is stable reading-order paper **15**, Gate **2W**, in the owner-requested
folder `gate2_W1_wagner_th17_autoimmunity`. Analysis identifiers use **Wg**:
the existing Niethamer **W1** macrophage pseudobulk analysis is separate.

The paper connects transcriptome-constrained metabolic predictions to biochemical
measurements, polyamine perturbations, chromatin accessibility and autoimmune
phenotypes. The owner's Discussion and Result notes supply the starting argument,
especially the possible metabolism/chromatin/cell-identity connection. The
source supports that argument in its T-cell systems; applying it to lung
epithelial transitions requires a separately qualified comparison.

<a id="read-the-package"></a>

### Study overview and references

| Document | Purpose |
|---|---|
| [Evidence map](EVIDENCE_MAP.md) | What each main figure measures and what can be reproduced |
| [Note reconciliation](NOTE_RECONCILIATION.md) | Check source distinctions without replacing the owner's notes |
| [Source manifest](SOURCE_MANIFEST.md) | PDF, public sources, versions and access limits |
| [Datasets](DATASETS.md) | GEO families, intended subsets, units and unresolved joins |
| [Reproduction scope](REPRODUCTION_SCOPE.md) | Wg-R01: stages and completion criteria |
| [Execution plan](ANALYSIS_TRIAL_PLAN.md) | Dependencies, planned outputs and contract/runner handoff |
| [Branch register](BRANCH_REGISTER.md) | Six article-local hypotheses and enabling evidence |
| [Neighboring papers](REPOSITORY_CONTEXT.md) | Current evidence and context-transfer limits |
| [Literature context](LITERATURE_CONTEXT.md) | Precedents, contrary evidence and bounded search log |
| [Validation](VALIDATION.md) | Actual checks and outstanding limits |

<a id="additional-display-archive"></a>

### Supplementary figures

[Approved public-data portfolio figures](portfolio_figures_20261113/README.md) (13 November 2026). Existing results and inference limits are unchanged.
