# Documentation index

The [research registry](../analysis/research/registry.json) owns the question and
candidate inventory. The [article index](../Research%20Article/README.md) lists
paper packages, including sources outside the reading roadmap. Current owner
reports supply findings and next comparisons. Dated reviews describe their
original checkpoints.

## Current entry points

| Need | Start here |
|---|---|
| All public sources: used, screened/rejected, pending and reference-only | [Single source register](DATASETS.md) |
| Questions and current evidence | [Working priorities](../RQ_Specified/README.md), [waiting on data](../RQ_Specified/WAITING_ON_DATA.md), [retired questions](../RQ_Specified/Retired/README.md), [dossiers](research_dossiers/README.md), [registry](../analysis/research/registry.json) |
| Related biological topics | [Topic map](guides/RESEARCH_TOPICS.md) |
| Research articles, reading status and analyses | [Article index](../Research%20Article/README.md) |
| Current work and handoff | [PROGRESS](../PROGRESS.md), [agent entry point](../AI_CONTEXT.md) |
| Evidence grades and corrections | [Claim register](../CLAIMS.md), [generated claim summary](CLAIM_SUMMARY.md), [negative results](NEGATIVE_RESULTS.md) |
| Repository and source review | [December audit](audits/2026-12-26-repository-review/README.md), [numerical methods](methods/NUMERICAL_REVIEW.md), [reading checkout](../REPRODUCIBILITY.md#documentation-only-checkout) |
| Reproducing recorded work | [Reproducibility](../REPRODUCIBILITY.md), [analysis layout](../analysis/LAYOUT.md), [archive restoration](../analysis/research/published_outputs/choi_figure1_v1.json), [October checklist](audits/2026-10-07-repository-readiness/RETURN_CHECKLIST.md) |

## Documentation by purpose

| Purpose | Folder or guide | Status |
|---|---|---|
| Research rules and document ownership | [Governance](RESEARCH_GOVERNANCE.md), [structure](guides/REPOSITORY_STRUCTURE.md), [architecture](RESEARCH_ARCHITECTURE.md), [decision workflow](governance/AGENT_DECISION_WORKFLOW.md), [literature workflow](governance/LITERATURE_WORKFLOW.md) | Current repository-wide guidance |
| Source use and eligibility | [DATASETS.md](DATASETS.md) | One current list, with evidence links and dated storage snapshots |
| Methods, tools and teaching material | [methods](methods/README.md) | Reference methods separated from actual execution records |
| Earlier plans, reviews, source supplements and handoffs | [history by purpose](history/README.md) | Historical; superseded plans are not active work queues |
| Dated audits and validation | [audits](audits/) | Evidence and preservation records; original snapshots remain unchanged |
| Literature and question/source reviews | [waiting-list review](research_reviews/2026-12-27-waiting-literature/README.md), [research reviews](research_reviews/), [dossiers](research_dossiers/README.md) | Keep current owner evidence and dated review scope distinct |
| Recorded historical executions | [roadmap runs](roadmap_runs/), [portfolio extensions](portfolio_extensions/) | Preserve scripts, tables, results and unfavorable outcomes |
| Migration and task handoffs | [migrations](migrations/), [handoffs](handoffs/) | Dated transitions and ownership records |
| Measurement definitions and reusable templates | [measurement contracts](RQ_MEASUREMENT_CONTRACTS.md), [templates](templates/), [research pipeline](research_pipeline/) | Follow each document's scope; no automatic analysis authorization |
| Portfolio reading | [Representative summary](portfolio/PORTFOLIO_SUMMARY.md), [reading guide](PORTFOLIO.md) | Presentation of selected work; current collection indexes remain authoritative |

## November 2026 documentation migrations

The former source supplement is incorporated into `DATASETS.md` and archived.
Twenty existing documents now live under planning, reviews, source-inventory
history, method tools, background or workflows. Compatibility locators preserve
paths required by frozen evidence, contracts and generated reports. Existing
numerical evidence, current RQ dossiers and registered specifications stay in place.

The follow-up [top-level cleanup](audits/2026-11-08-docs-root-hygiene/README.md)
moves five current guides into [repository guides](guides/README.md),
[research workflows](governance/README.md) and [portfolio reading](portfolio/README.md).
Three unnecessary compatibility files are removed; `docs/` now has 17 top-level
Markdown files instead of 25. The cleanup record explains the concrete dependency
for each remaining root-level file.

[Consolidation and move audit](audits/2026-11-08-source-consolidation/README.md)
records coverage, destinations and link/preservation checks. The
[previous documentation index](history/reviews/DOCUMENTATION_INDEX_2026-11-08.md)
preserves the former detailed review list.

Downloaded full-text papers and publisher supplements remain outside Git.
Generated research-figure PDFs may be tracked with their provenance. The
[bibliography](../REFERENCES.md) and current article reports retain source citations.
