# Nabhan et al. (2026) — Epithelial identity and fibroblast programs in alveolar organoids

<a id="nb3--nabhan-2026-alveolar-stem-cell-identity-and-the-fibroblast-niche"></a>

<a id="how-epithelial-identity-shapes-the-fibroblast-niche"></a>

## Published findings

```text
Mouse alveolar epithelial stem cells cultured with human lung fibroblasts
  ├─ Perturb 201 epithelial candidate genes and image the resulting organoids.
  │    Organoid number reports successful establishment. Organoid size reports
  │    subsequent growth. A perturbation can affect those two features differently.
  └─ Read mouse and human transcripts separately from the same organoid well.
       Epithelial Nkx2-1 loss → attenuation of AT2 identity in the mouse compartment
         └─ Human fibroblasts in that well lose part of their lung chemokine program.
            Spatial profiling in mouse lung relates altered epithelial identity to
            shifts in nearby fibroblast populations.

Implication: AT2 identity shapes the neighboring stroma. Species-resolved RNA links
             the two compartments, while a well average leaves the mediator unresolved.
```

The mixed-species organoid design distinguished mouse epithelial RNA from human fibroblast RNA in each well. After epithelial *Nkx2-1* perturbation, the fibroblasts expressed less of the lung-associated chemokine program. [Paper, Figs. 2 and 4](https://doi.org/10.1073/pnas.2606113123)

## Ravel analyses and results

Ravel recovered the direction of the lower AT2 and fibroblast chemokine markers across the tested analysis choices. Agreement with the authors’ full differential-expression results was better for the mouse compartment. The human table remains numerically unresolved, and bulk wells cannot distinguish changes within fibroblasts from changes in which fibroblasts were present. [Reproduction review](reports/REPRODUCTION_REVIEW.md) · [Marker follow-up](reports/FOLLOWUP_RESULTS.md)

<details>
<summary>Additional analysis results</summary>

<a id="findings-at-a-glance"></a>

### Evidence by biological question

| Biological topic | Current reading | Evidence / limit |
|---|---|---|
| Growth and source reconstruction | Imaging and selected source tables are recovered; DE agreement differs by species | Mouse S4 agrees broadly; numeric human S5 does not |
| NKX2.1 and niche response | Lower AT2 and fibroblast chemokine markers, higher wound markers retain direction under local sensitivities | Motivates A22; secretion, immune recruitment and causal mediator remain unmeasured |
| Transitional state | Different IFN/hypoxia-associated bulk responses | No demonstrated trajectories or productive versus arrested fate |
| ELOVL1 / ATP6V0E | Lower AT1-marker patterns persist; Wnt interpretation remains uncertain | Lipid/acidification mechanisms are candidates; no calibrated Wnt-independence test |
| SLC34A2 | Three transition markers rise with smaller identity attenuation than NKX21 | Motivates A23; phosphate mediation and temporal order remain open |
| Receptor function / E5 | External ERBB3 and EGFR knockdown show different inflammatory RNA responses under irradiation | Cultured-epithelial context; sparse AT2 markers preclude a normal AT2 renewal conclusion |

The [follow-up report](reports/FOLLOWUP_RESULTS.md) owns detailed numerical
interpretation. RNA programmes do not independently reproduce the paper's
functional experiments.

</details>

## Data and methods

Species separates the epithelial and fibroblast RNA in the same organoid wells. The reconstructed responses are bulk well measurements. [Experimental sources and units](DATASETS.md)

<details>
<summary>Experimental and computational methods</summary>

### Data and biological units

| Material | Available measurements | Unit and limitation |
|---|---|---|
| Mixed-species organoid screen | Imaging and 886 RNA libraries per species; 771 wells retained in the paired analysis | Species-separated **bulk** wells, not single cells. Preparation identities unresolved; target, guide and plate position confounded |
| Deposited S1–S7 | Design, imaging, source DE, components and marker definitions | Source-derived results remain separate from newly fitted results; S5 has internal sign conflicts |
| Spatial / cancer context | Public metadata and source descriptions | Treatment/animal/grid reconciliation and original DepMap release/cohort unresolved |
| External GSE306184 | 14 human epithelial libraries in seven groups; downloaded count tables | Two libraries per group do not establish two donors. Protocol fields conflict and uninjured knockdown groups are absent |

Source PDFs, supplementary workbooks and private annotation snapshots remain
in the ignored local data cache. Compact results, provenance and generated
figures are deposited here. Existing A10/A2 fits retain their original ownership.

### Analysis stages

Stages reuse the source screen; they are not independent replication cohorts.
The external E5 deposit is a different study with its own design limits.

| Order | What ran | Report / contract |
|---|---|---|
| Intake | Paper, supplementary data, annotations, joins and design inventory | [Source synthesis](SOURCE_SYNTHESIS.md); [historical intake](reports/INTAKE.md) |
| Reproduction | Imaging, species QC, 395 target DE fits, panels and source comparison | [Review](reports/REPRODUCTION_REVIEW.md); [v1 contract](config/Nb3_execution_v1.json) |
| Concordance audit | Internal S5 consistency, source directions and independent count XML checks | [Audit](reports/CONCORDANCE_AUDIT.md) |
| Initial extensions | Eight questions assessed with descriptive results and feasibility limits | [Extension review](reports/EXTENSION_REVIEW.md) |
| Follow-up | Marker/control/well/depth sensitivities, target-transcript checks and Hallmarks | [Results](reports/FOLLOWUP_RESULTS.md); [contract](config/Nb3_followup_v1.json) |
| RQ review | A22/A23 derivation and strict integration into earlier RQs | [Derivation](reports/RQ_DERIVATION.md); [integration review](reports/RQ_INTEGRATION_REVIEW.md) |
| External E5 | Metadata audit and four-contrast receptor/context pilot | [Results and candidate](reports/E5_EXTERNAL_FEASIBILITY.md); [contract](config/Nb3_E5_external_v1.json) |

</details>

## Interpretation and open questions

The chemokine-marker direction survives local sensitivity checks. The unresolved human differential-expression table and cell mixture within wells limit attribution to specific fibroblast states.

In [Phases 1 and 2](reports/DIALOGUE_RESULTS.md), the small within-AT2 association between interferon and transition markers weakened after removing IFITM3 in both human cohorts. The post-injury mouse data showed no consistent positive sample-level association between Krt5-labelled cell abundance and AT2 interferon RNA. In organoids, *Becn1* targeting increased gastric markers while the aggregate change across NKX2-1-linked genes was small. *Slc34a2* targeting gave a partial decrease in the AT2-linked group. These observations separate marker programs without measuring regenerative competence or reciprocal regulation. [Plan](DIALOGUE_ANALYSIS_PLAN.md) · [Literature and public sources](reports/DIALOGUE_LITERATURE.md)

[Phases 3 and 4](reports/PHASE34_RESULTS.md) examined the fibroblast response and a possible influence on nearby AT2 cells. The median CTHRC1 difference between higher and lower epithelial transition groups fell from +0.176 to +0.043 log₂ units after matching organoid count and size as well as coverage. In human lung tissue, 16 of 20 ILD donors had lower AT2 surfactant RNA in the nearest third of cells relative to CTHRC1-positive fibroblasts. A fixed 60 µm split gave little difference. Local injury and tissue structure could account for the association. The [mouse and budding questions](reports/PHASE34_RESULTS.md) still need reconciled block metadata and linked regional stains, respectively.

[Phases 5–7](reports/PHASE57_RESULTS.md) examined which features of alveolar identity change together. *Slc34a2* targeting gave a small additional RNA decrease in genes linked to loss of accessibility after *Nkx2-1* deletion. In mouse injury data, AT2 and transitional RNA recovered on different schedules and spatial associations varied by section. *Becn1* and *Atg16l1* had similar chromatin-linked contrasts despite very different gastric responses. Phosphate status, same-cell coexpression and spread to intact neighbors remain open.

<details>
<summary>Interpretation and related questions</summary>

<a id="questions-and-next-decisions"></a>

### Outstanding research questions

[A22](../../RQ_Specified/A22_epithelial_identity_niche_response/README.md)
asks whether epithelial identity maintains fibroblast chemokine competence
beyond epithelial amount.
[A23](../../RQ_Specified/A23_slc34a2_transition_homeostasis/README.md)
asks whether phosphate homeostasis constrains transition-associated stress.
Both remain proposed, without claim-grade promotion. Main owns A19–A21 for
Nb2/Fzd; the [ID correction](reports/RQ_ID_CORRECTION_2026-10-01.json) records
the relabelling.

The [candidate cards](CANDIDATE_HYPOTHESES.md) retain broader questions.
E5 now has a distinct epithelial-function candidate and public-data pilot.
Functional engagement, independent units, state/lineage linkage, secretion
and recipient outcomes remain decisive. The
[pre-RQ plan](reports/PRE_RQ_ANALYSIS_PLAN.md) identifies outstanding source,
spatial and cancer-data requirements. Study-specific results stay here;
question-specific execution belongs in `RQ_Specified/`.

</details>

## Figures and supporting documentation

| Study materials | Location |
|---|---|
| Data and design | [Sources and study design](DATASETS.md) |
| Computational methods | [Analysis code](scripts/) |
| Results | [Study results](reports/REPRODUCTION_REVIEW.md) |
| Figures | [Figures and captions](FIGURES.md) |

### Study context and analysis history

*Mapping the dialogue: Decoding alveolar stem–niche interactions.* Nabhan et al.,
PNAS 123, e2606113123. [Paper](https://doi.org/10.1073/pnas.2606113123).
Gate **2N, item 2**; stable roadmap paper **14**; analysis ID **Nb3**.
The owner completed reading and authorized reproduction and extensions.
The corrected folder label is `gate2_N2_nabhan_2026`.

**Updated 1 October 2026: partial reproduction, descriptive extensions and
follow-up complete.** Eleven original figures plus one external E5 pilot figure
are available. Two RQs are proposed as **A22/A23**; all eight annotated candidates
have explicit framings. Human S5 numeric reproduction remains unresolved.
Technical wells do not establish independent biological replication. Exact
embeddings, spatial interpretation and the paper's DepMap comparison remain
incomplete. The E5 pilot is a separate external analysis.

<a id="read-this-study"></a>

### Study overview and references

| To understand | Read |
|---|---|
| What was reproduced, what failed and what remains open | [Reproduction review](reports/REPRODUCTION_REVIEW.md); [S5 audit](reports/CONCORDANCE_AUDIT.md) |
| Results for the eight annotated extension questions | [Extension review](reports/EXTENSION_REVIEW.md); [completed follow-up](reports/FOLLOWUP_RESULTS.md) |
| Generated plots, units, source tables and captions | [Figure gallery](#figure-gallery); [all figures](FIGURES.md) |
| Hypotheses, rivals and decisive outcomes | [Eight candidate cards](CANDIDATE_HYPOTHESES.md); [A22/A23 derivation](reports/RQ_DERIVATION.md) |
| Contributions to earlier RQs after strict review | [Integration review](reports/RQ_INTEGRATION_REVIEW.md); [cross-article review](../../docs/audits/2026-10-01-cross-article-rq-review/README.md) |
| E5 public datasets, executed pilot and refined candidate | [External feasibility and results](reports/E5_EXTERNAL_FEASIBILITY.md) |
| Source paper, annotations and original plan | [Source synthesis](SOURCE_SYNTHESIS.md); [analysis plan](ANALYSIS_TRIAL_PLAN.md); [repository context](REPOSITORY_CONTEXT.md) |
| Data, environments, run order and verification | [Datasets](DATASETS.md); [execution guide](EXECUTION.md) |

<a id="figure-gallery"></a>

### Study figures

[**Figures 10–12**](FIGURES.md#figure-10-interferon-and-transition-markers-in-human-at2-cells) cover human AT2 coexpression, post-injury mouse samples and day-14 perturbations. [Three-page PDF](../../analysis/research/runs/nb3_gallery_v4/Nb3_phase1_2.pdf) · [Measured results](reports/DIALOGUE_RESULTS.md)

[**Figures 13–15**](FIGURES.md#figure-13-epithelial-transition-scores-and-fibroblast-rna) cover growth matching, AT2 RNA and composition within human lesions, and alternative distance definitions. [Three-page PDF](../../analysis/research/runs/nb3_gallery34_v1/Nb3_phase3_4.pdf) · [Results and limitations](reports/PHASE34_RESULTS.md)

[**Figures 16–19**](FIGURES.md#figure-16-chromatin-near-slc34a2-and-matched-gene-expression) cover the [Q6 chromatin comparison](reports/Q6_PLAN.md), [Q7 tissue recovery](reports/Q7_PLAN.md) and [Q1 autophagy comparison](reports/Q1_PLAN.md). [Four-page PDF](../../analysis/research/runs/nb3_gallery57_v1/Nb3_phase5_7.pdf) · [Results and coverage](reports/PHASE57_RESULTS.md)

[![AT2-linked gene contrasts and separate marker profiles](../../analysis/research/runs/nb3_gallery_v4/Nb3_F12_binding.png)](FIGURES.md#figure-12-nkx2-1-linked-expression-and-epithelial-markers)

The [complete gallery](FIGURES.md) gives every panel's unit, source table and
interpretation. PNG exports are 300 dpi, with PDF and SVG companions. The
[original 11-page atlas](figures/Nb3_complete_figure_atlas_v2.pdf) remains unchanged;
the [external E5 figure](figures/E5_external_v2/Nb3_F09_E5_external_pilot.pdf)
is a separate addition.

| Browse by biological question | Figures |
|---|---|
| [Growth and reconstruction](FIGURES.md#figure-1-imaging-reconstruction-across-focal-perturbations) | F01 imaging; F02 concordance; S01 QC |
| [Epithelial identity and niche response](FIGURES.md#figure-4-epithelial-identity-and-paired-fibroblast-responses) | F03 panels; F04 paired niche; F07 sensitivity; S03 depth/influence |
| [Transition, homeostasis and pathways](FIGURES.md#figure-5-candidate-state-patterns-and-component-activities) | F05 candidates; F08 Hallmarks; S02 source components |
| [Receptor context](FIGURES.md#figure-6-receptor-expression-and-growth-context) | F06 expression and growth |
| [External E5 epithelial-response pilot](FIGURES.md#figure-9-external-e5-epithelial-response-pilot) | F09 receptor response, inflammatory genes and AT2 coverage |

<a id="identifier-guide"></a>

### Study and analysis identifiers

| Label | Meaning |
|---|---|
| Nb3 | This Nabhan 2026 reproduction/extension package |
| Paper Figure / Table S1–S7 | Published source evidence |
| Nb3 F01–F09 / S01–S03 | Repository figures; F09 is the external E5 pilot |
| E1–E8 | Paper-local annotated candidates |
| A22/A23 | Proposed global RQs |

For commands and checks use the [execution guide](EXECUTION.md). Original runs,
frozen configurations and superseded figure exports are retained.

<a id="question-literature-and-visual-companions"></a>

### Related literature and hypotheses

- [A9: published premises, proposed increment and hypothesis schematic](../../docs/research_dossiers/literature_context_2026-10-03/A9.md)

<a id="additional-display-archive"></a>

### Supplementary figures

[Approved public-data portfolio figures](portfolio_figures_20261113/README.md) (13 November 2026). Existing results and inference limits are unchanged.
