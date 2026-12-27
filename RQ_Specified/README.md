# Research question homes

**Earlier working area.** The A-series questions were developed here from September
to November 2026. The folders are kept as the record and still hold those results.
New question work happens in the [paper packages](../Research%20Article/README.md),
beside the analyses it comes from. The [question register](../RESEARCH_QUESTIONS.md)
remains the current list of question identities, because the paper packages cite
those IDs.

**A0–A36** each have a dedicated home here. The package-held entries **A37–A41**
do not: their evidence stays in the paper package that produced it. Folder presence
does not imply completed analysis, scientific acceptance or experimental readiness.
The [canonical register](../RESEARCH_QUESTIONS.md) owns identity; the
[registry](../analysis/research/registry.json) binds each home, context and figure.

[Working priorities](#working-priorities) · [Current findings by question](#current-questions) · [Biological topics](#browse-by-biological-topic) · [Scientific contributions](#browse-by-scientific-contribution)

## Reading order

Each question README starts with **Organizing Biological Q → Literature context &
visual hypothesis**, followed by current evidence, analysis records and next steps.
Read a current result or amendment before an older plan. The central scientific
dossier retains the full argument; paper-owned work and frozen runs stay at their
source locations. Local `scripts/`, `tables/`, `reports/` and `figures/` directories
exist only where the corresponding work exists.

[Question illustrations](SCHEMATIC_GALLERY.md) · [Searchable HTML gallery](SCHEMATIC_GALLERY.html) ·
[Measured-result figure index](FIGURES.md) · [Scientific dossiers](../docs/research_dossiers/README.md).

`schematics/` contains qualitative illustrations and prompts; `figures/` contains
measured-result figures where available. Shared or historical packages below are
supporting workspaces, not additional A-series identities.

## Browse by biological topic

The [shared topic map](../docs/guides/RESEARCH_TOPICS.md) covers every question and paper
package. Tags overlap and preserve one stable home per RQ; they describe scope,
not priority, evidence strength or execution status. The inventory below keeps
topic tags separate from the current finding.

[Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) · [Myeloid context](../docs/guides/RESEARCH_TOPICS.md#myeloid-context) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) · [Tissue ageing](../docs/guides/RESEARCH_TOPICS.md#tissue-ageing) · [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) · [Metabolism](../docs/guides/RESEARCH_TOPICS.md#metabolism) · [Growth/clones](../docs/guides/RESEARCH_TOPICS.md#growth-clonal-dynamics)

## Browse by scientific contribution

| What the reader can inspect | Examples and interpretation boundary |
|---|---|
| A result narrows a component or context | A5's mixed member contributions, A12's epithelial/fibroblast prediction contrast and A31's conditional partner context. None establishes protein activity or function. |
| A proposed generalization does not hold | A0's frozen cross-tissue transfer, A21's inconsistent cycling rationale and A22's failed general identity-predictor transport. The negative comparisons restrict those explanations, not every related biological possibility. |
| A model or measurement limit becomes explicit | A17's observation ambiguity, A25's mixed gain over flexible age and A11's feature-capacity control. Diagnostics can determine what a future comparison must resolve. |
| Separating contributions changes interpretation | A28's RNA arms, A30's observed-state/activation comparison and A27's receptor-eligibility sensitivity. These distinguish measured patterns without assigning unobserved functions. |
| A focused question remains open | A1's regulatory feature and A32's linked metabolic/matrix/epithelial outcomes. Existing context can motivate a comparison without pretending it has been performed. |

These examples are reading routes, not scientific acceptance grades. The
[4 November reasoning review](../docs/research_reviews/2026-11-04-portfolio-reasoning-restructure/README.md)
records staged owner-page review. An older plan or a missing functional endpoint
does not automatically create a new active analysis task.

## Working priorities

The confirmed agenda groups questions by what the existing evidence allows.
**Carried** includes two comparisons whose feasibility still needs review and
two completed studies worth discussing. **Waiting on data** identifies a
missing measurement or link. **Retired** applies to further analysis of the
current material. The last group identifies a measurement or comparison that
could reopen each question. The five package-held entries registered on 27 December are
all waiting on data. All 42 questions, evidence records and scientific assessments
remain in place.

| Carried question | Current evidence |
|---|---|
| [A6 · IPF macrophages](A6_ipf_macrophage_state_composition/README.md) | With few donors in some states, the contribution of population shifts remains difficult to separate from changes within a state. |
| [A11 · Lesion-associated RNA](A11_lesion_programme_addition/README.md) | In eight patient pairs, duplicating a baseline p53 feature gave slightly lower prediction error than adding the lesion feature. The association remains, but its distinct predictive value is uncertain. |
| [A17 · Clonal growth](A17_clonal_growth_persistence/README.md) | In simulations of the 11-mouse sampling schedule, variable detection could make persistent founder differences and reversible switching yield identical observed size distributions. |
| [A25 · Microglial ageing](A25_microglial_midlife_configuration/README.md) | Among nine male mice, only two were middle-aged. A model with an extra component improved on an endpoint mixture in both holdouts. Its performance against a flexible age model was mixed. |

<a id="all-33-current-questions"></a>
<a id="current-questions"></a>
## All 42 current questions


**A37–A41 are package-held.** Their evidence stays in the paper package that produced
it, so the home column names that package and the dossier column follows it with the
results report, in place of a question home of their own.

| ID | Biological question → what current evidence changes | Working priority · next comparison or missing evidence | Question home | Dossier and package | Topic tags |
|---|---|---|---|---|---|
| [A6](../RESEARCH_QUESTIONS.md#a6) | IPF macrophage change → composition and sparse donor/state support limit within-state interpretation; no reproducible effector has been selected. | **Carried** · Check donor coverage within the same macrophage states in both cohorts before comparing IPF and control donors. | [RQ home](A6_ipf_macrophage_state_composition/README.md) | [Dossier](../docs/research_dossiers/A6.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A6.md) | [Myeloid context](../docs/guides/RESEARCH_TOPICS.md#myeloid-context) |
| [A11](../RESEARCH_QUESTIONS.md#a11) | Lesion information beyond plasticity → positive association persists, but a duplicate-feature control undermines the claimed distinct predictive information. | **Carried** · Compare models of equal capacity in independent patients. The 23 discovery patients cannot serve as validation. | [RQ home](A11_lesion_programme_addition/README.md) | [Dossier](../docs/research_dossiers/A11.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A11.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Growth/clones](../docs/guides/RESEARCH_TOPICS.md#growth-clonal-dynamics) |
| [A17](../RESEARCH_QUESTIONS.md#a17) | Clonal growth persistence → unconstrained detection can make competing models observationally identical; empirical mechanism selection is not justified. | **Carried** · Retain the demonstration of indistinguishable models under variable detection. A fit to terminal sizes alone would not resolve them. | [RQ home](A17_clonal_growth_persistence/README.md) | [Dossier](../docs/research_dossiers/A17.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A17.md) | [Growth/clones](../docs/guides/RESEARCH_TOPICS.md#growth-clonal-dynamics) |
| [A25](../RESEARCH_QUESTIONS.md#a25) | Microglial midlife configuration → an extra component improves on endpoint mixture but has mixed gain over flexible age; a distinct state is not established. | **Carried** · Report the two middle-aged mouse holdouts separately. The added component improved on flexible age in one and did worse in the other. | [RQ home](A25_microglial_midlife_configuration/README.md) | [Dossier](../docs/research_dossiers/A25.md) · [Plan](A25_microglial_midlife_configuration/PLAN.md) | [Myeloid context](../docs/guides/RESEARCH_TOPICS.md#myeloid-context) · [Tissue ageing](../docs/guides/RESEARCH_TOPICS.md#tissue-ageing) |
| [A0](../RESEARCH_QUESTIONS.md#a0) | Cross-tissue epithelial conservation → frozen lung-to-intestine transfer failed; the boundary is the tested programme and state mapping. | **Waiting on data** · Independent correspondence between source and target epithelial states. | [RQ home](A0_conserved_epithelial_transition_program/README.md) | [Dossier](../docs/research_dossiers/A0.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A0.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) |
| [A1](../RESEARCH_QUESTIONS.md#a1) | Regulatory competence → source-specific histone features are described; no early-regulatory/later-output prediction has been tested. | **Waiting on data** · An early regulatory feature and RNA comparator linked to later output in the same lineage. | [RQ home](A1_transitional_epithelial_state_distinction/README.md) | [Dossier](../docs/research_dossiers/A1.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A1.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) |
| [A3](../RESEARCH_QUESTIONS.md#a3) | Macrophage exposure history → Egr2/Irf4 RNA remains above control after a pulse in a separate source; matched control timing and maintenance mechanism remain unresolved. | **Waiting on data** · Age- and origin-matched controls with verified timing of exposure and recovery. | [RQ home](A3_macrophage_injury_history/README.md) | [Dossier](../docs/research_dossiers/A3.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A3.md) | [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) · [Myeloid context](../docs/guides/RESEARCH_TOPICS.md#myeloid-context) · [Metabolism](../docs/guides/RESEARCH_TOPICS.md#metabolism) |
| [A5](../RESEARCH_QUESTIONS.md#a5) | Developmental reuse → a positive fixed component narrows to junction/polarity-associated RNA with mixed members; productive repair versus prolonged transition remains open. | **Waiting on data** · The GSE303646 barcode, library and mouse key for the external comparison. | [RQ home](A5_developmental_programme_reuse/README.md) | [Dossier](../docs/research_dossiers/A5.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A5.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) |
| [A7](../RESEARCH_QUESTIONS.md#a7) | CEBPA starting-state dependence → panel contrasts differ across contexts under a post-treatment RNA reference; a pre-intervention state interaction remains unestimated. | **Waiting on data** · Cell state measured before the intervention. | [RQ home](A7_cebpa_baseline_state_dependence/README.md) | [Dossier](../docs/research_dossiers/A7.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A7.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) |
| [A8](../RESEARCH_QUESTIONS.md#a8) | Maturation component and later AT1 output → member/depth sensitivity limits the small RNA panels; linked later output remains unmeasured. | **Waiting on data** · A defined early component and later mature AT1 output linked in the same animals. | [RQ home](A8_maturation_component_at1_contribution/README.md) | [Dossier](../docs/research_dossiers/A8.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A8.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) |
| [A10](../RESEARCH_QUESTIONS.md#a10) | Organoid growth prediction → a score block adds within-screen information, while absolute plate transfer is usually poor and measurements are concurrent. | **Waiting on data** · Early features and subsequent growth in independent organoid preparations. | [RQ home](A10_organoid_growth_outcome/README.md) | [Dossier](../docs/research_dossiers/A10.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A10.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Growth/clones](../docs/guides/RESEARCH_TOPICS.md#growth-clonal-dynamics) |
| [A12](../RESEARCH_QUESTIONS.md#a12) | Inflammatory recipient context → prediction improves in epithelium and worsens in fibroblasts; receptor/feedback composition remains an explanation to distinguish. | **Waiting on data** · A separate cohort with enough eligible paired measurements. | [RQ home](A12_recipient_context/README.md) | [Dossier](../docs/research_dossiers/A12.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A12.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A16](../RESEARCH_QUESTIONS.md#a16) | CD177 as a prospective marker → matching attenuates the RNA contrast; source attribution and later response are unresolved. | **Waiting on data** · Protein measurements attributable to a defined source population. | [RQ home](A16_cd177_state_attribution/README.md) | [Dossier](../docs/research_dossiers/A16.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A16.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) |
| [A18](../RESEARCH_QUESTIONS.md#a18) | Neighboring WT expansion versus identity → spatial descriptions separate the readouts, but missing mouse/clone linkage prevents assigning two causal channels. | **Waiting on data** · Mouse and clone identifiers linking expansion to cell identity. | [RQ home](A18_neighbor_wt_expansion_identity/README.md) | [Dossier](../docs/research_dossiers/A18.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A18.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) · [Growth/clones](../docs/guides/RESEARCH_TOPICS.md#growth-clonal-dynamics) |
| [A22](../RESEARCH_QUESTIONS.md#a22) | Epithelial identity and fibroblast output → the broad predictor fails plate transfer; focal NKX2-1 RNA findings motivate a separate extracellular-output question. | **Waiting on data** · A defined extracellular product and the amount of viable source tissue or cells. | [RQ home](A22_epithelial_identity_niche_response/README.md) | [Dossier](../docs/research_dossiers/A22.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A22.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A24](../RESEARCH_QUESTIONS.md#a24) | Bladder stromal ageing → opposing compartment RNA patterns restrict generic senescence interpretations; barrier function and a stromal mediator remain unmeasured. | **Waiting on data** · An identified normal bladder stromal population and a separate barrier endpoint. | [RQ home](A24_bladder_stromal_urothelial_maintenance/README.md) | [Dossier](../docs/research_dossiers/A24.md) · [Plan](A24_bladder_stromal_urothelial_maintenance/PLAN.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) · [Tissue ageing](../docs/guides/RESEARCH_TOPICS.md#tissue-ageing) |
| [A26](../RESEARCH_QUESTIONS.md#a26) | CD8 repertoire ageing across tissues → exact paired marrow/CD8 coverage is insufficient; this is an unestimated tissue contrast, not a negative biological effect. | **Waiting on data** · Paired organs with adequate CD8 cell and receptor coverage per animal. | [RQ home](A26_tissue_context_cd8_ageing/README.md) | [Dossier](../docs/research_dossiers/A26.md) · [Plan](A26_tissue_context_cd8_ageing/PLAN.md) | [Tissue ageing](../docs/guides/RESEARCH_TOPICS.md#tissue-ageing) · [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) |
| [A27](../RESEARCH_QUESTIONS.md#a27) | CD8 repertoire redistribution → nominal-state receptor concentration changes with eligibility rules; label construction and uneven mouse/state support limit the age interpretation. | **Waiting on data** · States defined independently of clone size and complete receptor recovery counts by animal and state. | [RQ home](A27_cd8_repertoire_state_redistribution/README.md) | [Dossier](../docs/research_dossiers/A27.md) · [Plan](A27_cd8_repertoire_state_redistribution/PLAN.md) | [Tissue ageing](../docs/guides/RESEARCH_TOPICS.md#tissue-ageing) · [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) |
| [A30](../RESEARCH_QUESTIONS.md#a30) | CSF-associated effector RNA → paired association remains in narrower observed-state support; activation exclusion, local induction and regulatory equivalence are not established. | **Waiting on data** · A verified cell barcode, library and donor key for the saved states. | [RQ home](A30_csf_compartment_effector_state/README.md) | [Dossier](../docs/research_dossiers/A30.md) | [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) |
| [A34](../RESEARCH_QUESTIONS.md#a34) | CCR2 movement and fitness → Wang limits transfer of receptor reduction; qualify protein and separate movement/recovery. | **Waiting on data** · CCR2 protein measurements and separate estimates of movement and recovery. | [RQ home](A34_ezh2_ccr2_movement_fitness/README.md) | [Dossier](../docs/research_dossiers/A34.md) · [Plan](A34_ezh2_ccr2_movement_fitness/PLAN.md) | [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) · [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A36](../RESEARCH_QUESTIONS.md#a36) | Transient D25K and later neuronal output → captured representation is mixed; later survival remains unestimated. | **Waiting on data** · Survival of the labeled cells through the later neuronal endpoint. | [RQ home](A36_aged_il10_sustained_neuronal_output/README.md) | [Dossier](../docs/research_dossiers/A36.md) · [Plan](A36_aged_il10_sustained_neuronal_output/PLAN.md) | [Ageing](../docs/guides/RESEARCH_TOPICS.md#tissue-ageing) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A2](../RESEARCH_QUESTIONS.md#a2) | AREG source and delivery → source/resource audits corrected attribution; the donor RNA association does not select effective delivery as the explanation. | **Retired** · Measure effective AREG delivery and the recipient response in the same system. | [RQ home](A2_areg_source_delivery/README.md) | [Dossier](../docs/research_dossiers/A2.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A2.md) | [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) |
| [A4](../RESEARCH_QUESTIONS.md#a4) | Wnt history and IL-1 response → present-state RNA cannot distinguish acquired responsiveness from selection of starting lineages. | **Retired** · Track the same starting lineages through Wnt exposure and a later IL-1 challenge. | [RQ home](A4_wnt_history_il1_response/README.md) | [Dossier](../docs/research_dossiers/A4.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A4.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A9](../RESEARCH_QUESTIONS.md#a9) | AREG recipient competence → EGFR/ERRFI1 RNA are lower in all 19 supported recipient-label pairs, with mixed family/feedback targets; receptor activity and effective inhibition remain unmeasured. | **Retired** · Compare recipient responses at comparable effective AREG input. | [RQ home](A9_areg_recipient_competence/README.md) | [Dossier](../docs/research_dossiers/A9.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A9.md) | [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) |
| [A13](../RESEARCH_QUESTIONS.md#a13) | Fibroblast contribution beyond macrophage IL1B → the tested pathway-proxy extension worsens prediction; no mediator was selected. | **Retired** · Measure a specific fibroblast product and its epithelial effect independently. | [RQ home](A13_fibroblast_beyond_macrophage_il1b/README.md) | [Dossier](../docs/research_dossiers/A13.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A13.md) | [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) · [Myeloid context](../docs/guides/RESEARCH_TOPICS.md#myeloid-context) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) |
| [A14](../RESEARCH_QUESTIONS.md#a14) | Recovery after exposure ends → the published withdrawal endpoint is identified; preparation-linked values and mature-output effects remain unavailable. | **Retired** · Verify exposure cessation and relate recovery time to mature output in identified preparations. | [RQ home](A14_withdrawal_recovery_and_reception/README.md) | [Dossier](../docs/research_dossiers/A14.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A14.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A15](../RESEARCH_QUESTIONS.md#a15) | Epithelial ITGB6 and TGF-beta activation → corrected perturbation RNA supports a matrix contrast, without measuring active ligand or excluding epithelial mediation. | **Retired** · Measure active and total TGF-β after epithelial ITGB6 perturbation. | [RQ home](A15_epithelial_integrin_tgfb_activation/README.md) | [Dossier](../docs/research_dossiers/A15.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A15.md) | [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) |
| [A19](../RESEARCH_QUESTIONS.md#a19) | Fzd input, maturation and reserve → culture-context RNA helps define starting state; receptor-specific withdrawal and joint mature-output/reserve effects remain untested. | **Retired** · Measure mature output and remaining reserve together after receptor-specific withdrawal. | [RQ home](A19_fzd_response_reversibility/README.md) | [Dossier](../docs/research_dossiers/A19.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A19.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A20](../RESEARCH_QUESTIONS.md#a20) | Fzd2 versus Fzd1 fibroblast support → expression/support context narrows the proposal; separate RNA and functional donors do not establish receptor-dependent support. | **Retired** · Compare Fzd2 and Fzd1 effects on the early pool and absolute later output. | [RQ home](A20_fibroblast_fzd_context/README.md) | [Dossier](../docs/research_dossiers/A20.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A20.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) |
| [A21](../RESEARCH_QUESTIONS.md#a21) | Fzd4 capillary biology → gCap expression is supported but the cycling rationale is inconsistent; maintenance, survival and lineage effects remain alternatives. | **Retired** · Measure Fzd4-dependent vascular function, survival and lineage output separately. | [RQ home](A21_fzd4_capillary_function/README.md) | [Dossier](../docs/research_dossiers/A21.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A21.md) | [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) |
| [A23](../RESEARCH_QUESTIONS.md#a23) | SLC34A2 and transition occupancy → the external marker result is unfavorable and increased-transporter RNA is unsupported; transport activity and entry versus exit remain unresolved. | **Retired** · Measure transport activity alongside rates of entry into and exit from the transitional state. | [RQ home](A23_slc34a2_transition_homeostasis/README.md) | [Dossier](../docs/research_dossiers/A23.md) · [Package](../docs/research_dossiers/packages_2026-10-03/A23.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Metabolism](../docs/guides/RESEARCH_TOPICS.md#metabolism) |
| [A28](../RESEARCH_QUESTIONS.md#a28) | Regulatory and inflammatory RNA arms → decomposition explains different composite-score changes across contexts; it does not demonstrate a functional switch. | **Retired** · Measure regulatory and inflammatory phenotypes alongside function in the same defined population. | [RQ home](A28_th17_arm_asymmetry/README.md) | [Dossier](../docs/research_dossiers/A28.md) | [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) · [Metabolism](../docs/guides/RESEARCH_TOPICS.md#metabolism) |
| [A29](../RESEARCH_QUESTIONS.md#a29) | PGAM-associated effector output → corrected RNA/metabolic-proxy results do not choose PEP signaling over demand or stress explanations. | **Retired** · Distinguish PEP signaling from metabolic demand and stress with direct metabolic and functional measurements. | [RQ home](A29_pgam_effector_mechanism/README.md) | [Dossier](../docs/research_dossiers/A29.md) | [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) · [Metabolism](../docs/guides/RESEARCH_TOPICS.md#metabolism) |
| [A31](../RESEARCH_QUESTIONS.md#a31) | GRIA1 fibroblast response → alveolar expression and heterogeneous partners nominate conditional RNA contexts, including CNIH3; acute function remains unmeasured. | **Retired** · Measure the acute fibroblast response and its dependence on GRIA1. | [RQ home](A31_gria1_fibroblast_response/README.md) | [Dossier](../docs/research_dossiers/A31.md) · [Plan](A31_gria1_fibroblast_response/PLAN.md) | [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) |
| [A32](../RESEARCH_QUESTIONS.md#a32) | Myeloid ARG1 and recovery → supported myeloid/matrix RNA contexts coexist with unsupported epithelial contrasts; matrix reduction cannot stand in for regeneration. | **Retired** · Relate source-specific ARG1 perturbation to both matrix and mature epithelial output. | [RQ home](A32_myeloid_arg1_matrix_epithelial_recovery/README.md) | [Dossier](../docs/research_dossiers/A32.md) · [Plan](A32_myeloid_arg1_matrix_epithelial_recovery/PLAN.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Myeloid context](../docs/guides/RESEARCH_TOPICS.md#myeloid-context) · [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) · [Metabolism](../docs/guides/RESEARCH_TOPICS.md#metabolism) |
| [A33](../RESEARCH_QUESTIONS.md#a33) | TIGIT-responsive AREG output → Wang separates basal RNA from evoked-output prediction; activation extension conditional. | **Retired** · Compare evoked AREG release under activation with basal RNA in the same source population. | [RQ home](A33_ezh2_tigit_areg_output/README.md) | [Dossier](../docs/research_dossiers/A33.md) · [Plan](A33_ezh2_tigit_areg_output/PLAN.md) | [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) · [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A35](../RESEARCH_QUESTIONS.md#a35) | IGFBP4 source and IGF response → Wang adds consistent RNA context; intact source protein precedes response/processing tests. | **Retired** · Establish whether the source produces intact IGFBP4 before testing processing or an IGF response. | [RQ home](A35_treg_igfbp4_source_igf_response/README.md) | [Dossier](../docs/research_dossiers/A35.md) · [Plan](A35_treg_igfbp4_source_igf_response/PLAN.md) | [Lymphocyte states](../docs/guides/RESEARCH_TOPICS.md#lymphocyte-states) · [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A37](../RESEARCH_QUESTIONS.md#a37) | Resident fibroblast recovery lag → AT2 RNA is back at untreated by day 42 while the resident score is still below it at day 63. | **Waiting on data** · Untreated, day-42, day-63 and LPS animals in one capture, with an AT2 function readout in the same animals. | [Paper package](../Research%20Article/gate2_N2_nabhan_2026/README.md) | [Dossier](../docs/research_dossiers/A37.md) · [Phases 5–7](../Research%20Article/gate2_N2_nabhan_2026/reports/PHASE57_RESULTS.md) | [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) · [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) |
| [A38](../RESEARCH_QUESTIONS.md#a38) | Proximity or lesion position → the near-far surfactant deficit survives donor omission and a label shuffle but vanishes at a fixed radius and against any fibroblast. | **Waiting on data** · An injury-severity measure independent of the panel's remodelling genes, or fields with graded fibroblast density at matched injury. | [Paper package](../Research%20Article/gate2_N2_nabhan_2026/README.md) | [Dossier](../docs/research_dossiers/A38.md) · [Phases 3–4](../Research%20Article/gate2_N2_nabhan_2026/reports/PHASE34_RESULTS.md) | [Stroma/vasculature](../docs/guides/RESEARCH_TOPICS.md#stroma-vasculature) · [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) |
| [A39](../RESEARCH_QUESTIONS.md#a39) | Gastric response in the same cells or two populations → Becn1 raises all four gastric markers while its chromatin-linked loss matches Atg16l1, whose gastric response is small. | **Waiting on data** · A per-cell readout of the same wells scoring gastric markers, alveolar markers and target engagement together. | [Paper package](../Research%20Article/gate2_N2_nabhan_2026/README.md) | [Dossier](../docs/research_dossiers/A39.md) · [Phases 5–7](../Research%20Article/gate2_N2_nabhan_2026/reports/PHASE57_RESULTS.md) | [Epithelial states](../docs/guides/RESEARCH_TOPICS.md#epithelial-states) · [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) |
| [A40](../RESEARCH_QUESTIONS.md#a40) | MARCO against TIM-4 → the two separate across Gata6 loss, culture and retinoid blockade, and MARCO alone tracks cargo status in three tissues. | **Waiting on data** · Uptake per surviving mature cell with MARCO and TIM-4 protein, before and after a defined cargo challenge. | [Pestal package](../Research%20Article/gate3_2R_B2_pestal_2025/README.md) | [Dossier](../docs/research_dossiers/A40.md) · [Phases 5–8](../Research%20Article/gate3_2R_B2_pestal_2025/EXTENSION_RESULTS.md) · [Roberts](../Research%20Article/gate3_2R_B1_roberts_2017/RESULTS.md) | [Myeloid context](../docs/guides/RESEARCH_TOPICS.md#myeloid-context) · [Recipient signaling](../docs/guides/RESEARCH_TOPICS.md#recipient-signaling) |
| [A41](../RESEARCH_QUESTIONS.md#a41) | KLF4 and C/EBPβ at shared elements → genome-wide agreement is near zero, yet three genes fall in all contrasts and local binding support differs between them. | **Waiting on data** · KLF4 occupancy in alveolar macrophages and a stage-matched early Klf4 loss. | [Pestal package](../Research%20Article/gate3_2R_B2_pestal_2025/README.md) | [Dossier](../docs/research_dossiers/A41.md) · [Phases 5–8](../Research%20Article/gate3_2R_B2_pestal_2025/EXTENSION_RESULTS.md) | [Myeloid context](../docs/guides/RESEARCH_TOPICS.md#myeloid-context) · [Regulatory context](../docs/guides/RESEARCH_TOPICS.md#regulatory-context) |

## Shared and historical source work

The [A5/A11 shared component workspace](A5_A11_shared_component_contract/README.md)
owns common list definitions and measurement contracts; each question keeps its
own unit, contrast and decision. [A12-S1](../RESEARCH_QUESTIONS.md#a12-s1) retains
its enabling source-identity scope. Nb4-P01–P09 and England extensions remain
article-local candidates, not additional global A identifiers.

The [Nb2 derivation](../Research%20Article/gate2_N1_nabhan_2023/RQ_DERIVATION.md)
provides A19–A21 context; the [Nb3 follow-up](../Research%20Article/gate2_N2_nabhan_2026/reports/FOLLOWUP_RESULTS.md)
provides A22/A23 context. Their question-folder summaries link later results.
The [Nb4 supplements](../docs/research_dossiers/packages_2026-10-03/NB4.md) retain
their article-owned plans and eligibility conditions.

The [Yadav follow-up package](Yadav_followups_20261031/README.md) retains Wg-P06/Yd1-P02 source history; A32 owns the registered joint question. No frozen source work is moved or relabelled.

## Article-local connections

These recently registered owners remain distinct from the canonical rows.
The registry retains all 42 article-local candidates, including older Nb4/Nb5/Wg/Wp
families. An ID is not acceptance or evidence of a completed mechanism.

| Owner | Current plan / relation to canonical questions |
|---|---|
| DY1-P01 — Gate 4M-04 source | [Damani–Yokota source reproduction](../Research%20Article/gate4M_04_damani_yokota_2026/README.md) |
| DY1-P02 | [RNA–ATAC interpretability](../Research%20Article/gate4M_04_damani_yokota_2026/rq_discordance/README.md); supporting measurement context for A3, with an A1 analogy |
| Yd1-P01 | [Yadav source package](../Research%20Article/gate2_W3_yadav_2025/README.md); substrate/routing follow-ups retain Wg-P06 ownership |
| Yd1-P02 → proposed A32 | [Historical source plan](Yadav_followups_20261031/RQ3_MATRIX_AND_REPAIR.md) → [A32 development](A32_myeloid_arg1_matrix_epithelial_recovery/README.md); earlier runs retain Yd1-P02 ownership |
| Nn26-P01 — Gate 3-12 source | [Navarro aged-brain IL-10 reproduction](../Research%20Article/gate3_12_navarro_negredo_2026/CANDIDATE.md); source/animal results and qualified pooled-RNA description, distinct from Sx10/A25/A26/A27 |
| Sx10-P01 — Gate 3A, paper 7 | [Saxton IL-10 source and extensions](../Research%20Article/gate3_07_saxton_2021_il10/README.md) |
| Sx22-P01 | [Saxton source reassessment](../Research%20Article/gate3_08_saxton_2021_il22/reassessment_v1/README.md); [recipient/persistence connections](../Research%20Article/gate3_08_saxton_2021_il22/reassessment_v1/RQ_CONNECTIONS.md) |
| Pg1-P01 — ungated source | [Peng pathology/ROI and sample qualification](../Research%20Article/ungated_peng_2026_spatial_omics/PLAN.md); [existing-RQ connections](../Research%20Article/ungated_peng_2026_spatial_omics/RQ_CONNECTIONS.md) |
| Arz1-P01 — Gate 4M-05 source | [Arozamena paired measurements](../Research%20Article/gate4M_05_arozamena_2026/README.md); [A1/A14/A8 connections and limits](../Research%20Article/gate4M_05_arozamena_2026/RQ_CONNECTIONS.md) |

[Scope and overlap assessment](../docs/audits/2026-11-02-navigation-hygiene/RQ_ASSESSMENT.md)
records why one new A-series comparison is registered while other owners remain
article-local. Data holds do not prevent proposed registration; overlapping or
source-reproduction scope does not require a duplicate canonical ID.

## Maintenance

Update the owning README, local literature context and registry together when a current entrypoint changes. Preserve unfavorable results, original artwork and frozen evidence. The [migration record](../docs/audits/2026-11-03-rq-structure/README.md) identifies the seven new homes and preserved source paths.

## Question development through 3 November 2026

The [3 November review](../docs/audits/2026-11-03-rq-evidence-trajectory/README.md)
compared the first registered wording of A0–A32 with the available results.
It distinguished narrower explanations, informative limits and unresolved
comparisons. The [follow-up plan](../docs/audits/2026-11-03-rq-evidence-trajectory/CUT_OR_FILL_PLAN.md),
[technical ledger](../docs/audits/2026-11-03-rq-evidence-trajectory/TECHNICAL_STATUS.md)
and [source review](../docs/audits/2026-11-03-article-rq-screening/README.md)
record the evidence available at that checkpoint. A33–A36 were registered
later. A37–A41 were registered on 27 December 2026 as package-held entries.
All 42 questions retain their identities and decisions.

## Literature-informed screens — 3 November 2026

[Six-job ledger](../docs/research_reviews/2026-11-03-primary-candidate-literature/EXECUTION_LEDGER.md): A5 named-feature and A3/DY1 reference screens are executed; A12/Lin and A32/Speth have exact source-value/access holds. A31 and Wg-P06 retain the prior functional/linkage requirements. Original hypotheses and all earlier evidence remain authoritative.

## DuPage-derived question development — 7 November 2026

The [article derivation record](../Research%20Article/gate3_09_dupage_2015/rq_derivation/README.md) records the A33–A35 overlap scan, literature correction and archived Figure 4. The source paper owns this shared record; only A33–A35 add new question homes. Measured screening figures remain in the article gallery.

## Navarro-derived later-output question — 10 November 2026

[A36](A36_aged_il10_sustained_neuronal_output/README.md) owns the transient-exposure/later-neuronal-output comparison and its qualified upstream screen. [Plan](A36_aged_il10_sustained_neuronal_output/PLAN.md) · [Results](A36_aged_il10_sustained_neuronal_output/RESULTS.md). Owner-authorized registration is not scientific acceptance.
