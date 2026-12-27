# Biological rationale of the original 25 waiting questions

27 December 2026 · [Waiting list](../../../RQ_Specified/WAITING_ON_DATA.md) · [Four paper packages](PAPERS.md) · [Search record](SEARCH.md)

**Decision following review.** Eighteen of the original 25 questions remain [waiting on data](../../../RQ_Specified/WAITING_ON_DATA.md). The owner restored [A1](#a1), [A18](#a18), [A27](#a27) and [A30](#a30) because each missing comparison could change a biological interpretation. [Seven questions](../../../RQ_Specified/Retired/README.md#literature-review-of-27-december-2026) remain retired from this review. [A45 and A46](PAPERS.md) bring the waiting list to 20.

## Original assessment

The table groups the original 25 by the kind of evidence they would need. The [retirement criteria](../../../RQ_Specified/Retired/README.md#retirement-criteria) address a separate decision about further work.

**Five questions warrant further biological discussion.** A12 and A22 predate the December paper discussions. A39, A40 and A43 arose in the newer packages. I would begin with A40. Two macrophage markers that often move together separate in an informative comparison. Whether this changes cargo handling in surviving cells is genuinely unresolved.

Among the older entries, A22 has a clearer biological rationale than its prediction results suggest. The broad model failed to transfer between plates. The narrower question about how epithelial identity affects fibroblast secretion survives that failure.

| Scope of the remaining question | Questions |
|---|---|
| Biological alternatives supported by a specific observation | [A12](#a12), [A22](#a22), [A39](#a39), [A40](#a40), [A43](#a43) |
| Plausible biology with a missing premise or a close published precedent | [A3](#a3), [A7](#a7), [A24](#a24), [A34](#a34), [A36](#a36), [A37](#a37), [A38](#a38), [A41](#a41), [A44](#a44) |
| Transfer, prediction, marker qualification, replication or attribution as currently defined | [A0](#a0), [A1](#a1), [A5](#a5), [A8](#a8), [A10](#a10), [A16](#a16), [A18](#a18), [A26](#a26), [A27](#a27), [A30](#a30) |
| Incorrect comparison in the registered rationale | [A42](#a42) |

**Literature overlap.** The closest cases of an earlier question already being answered are A16 for protein localization and plasticity, A18 for the two distance patterns and A26 for age, tissue and subset differences in repertoire diversity. A3, A5, A7, A27, A30, A37 and A39 also contain published observations that cannot serve as new hypotheses. I found no verified publication settling the full remaining comparison in any of the five above. That conclusion is limited by [search and access coverage](SEARCH.md). The subsequent decisions changed study priorities. All original registrations and evidence grades remain in place.

I read the article-local discussions before deciding what each entry added. The useful sequence was a finding in the paper, a comparison that could have challenged its interpretation, a result that changed the question, and an observation that would separate the remaining explanations. I asked what would still be uncertain if every barcode, sample key and numerical issue were resolved tomorrow. Recent work and earlier AI-assisted questions faced the same test.

## Biological comparisons

AT2 and AT1 refer to alveolar type 2 and type 1 epithelial cells, respectively. All recommendations concern the next scientific discussion. None establishes readiness for bench work.

<a id="a12"></a>

### A12 · Recipient dependence of the epithelial IL-1 response

[Dossier](../../research_dossiers/A12.md) · [Current evidence](../../../RQ_Specified/A12_recipient_context/README.md)

[Peng et al., Figs. 4D and 5E,K](https://doi.org/10.1016/j.ccell.2025.10.004) place inflammatory myeloid cells and intermediate epithelium in the same disease context. [Hu et al. (2026), Fig. 4a–f](https://doi.org/10.1038/s41591-026-04780-1) add inferred IL-1 interactions and spatial evidence in lung precancers. The latter makes an association with the inflammatory neighborhood less surprising. It does not identify the response of like epithelial cells at comparable exposure.

In the [paired analysis](../../../docs/roadmap_runs/2026-09-27-followthrough/A12_PILOT.md) of 12 patients, adding recipient information lowered epithelial prediction error from 0.4271 to 0.3244 but increased fibroblast error from 0.2098 to 0.2283. Epithelial prediction error fell for seven of the 12 patients. The [component analysis](../../../RQ_Specified/A12_recipient_context/reports/IL1_COMPONENTS_V1_RESULTS.md) found higher *IL1RAP* alongside lower *IL1R1*. The subsequent [nucleus-level comparison](../../../Research%20Article/ungated_peng_2026_spatial_omics/PUBLIC_DATA_RESULTS.md) is the reason to pursue the biology cautiously. More nuclei had detectable *IL1RAP*, while the signal among positive nuclei fell. The increase in joint *IL1R1* and *IL1RAP* detection shrank from 1.01 to 0.16 percentage points after a sequencing-depth check. Receptor activity remains unmeasured.

**Can two comparable epithelial populations respond differently to the same IL-1 exposure because their receptor and inhibitory contexts differ?** Within a patient, an IL-1-dependent response that tracks the receptor proteins after matching epithelial state would support that account. A signal restricted to a shift in cell fractions would favor composition. The TNF/NF-κB RNA score alone cannot adjudicate this. Reusing Peng's patients supplies no independent validation.

<a id="a22"></a>

### A22 · Epithelial identity and fibroblast secretion

[Dossier](../../research_dossiers/A22.md) · [Current evidence](../../../RQ_Specified/A22_epithelial_identity_niche_response/README.md)

[Nabhan et al. (2026), Fig. 4G and Fig. S9F–G](https://doi.org/10.1073/pnas.2606113123) reported loss of fibroblast chemokine RNA with epithelial *Nkx2-1* loss. In [Ravel's 672 wells](../../../RQ_Specified/A22_epithelial_identity_niche_response/reports/identity_amount_v2/RESULTS.md), a general AT2 score improved prediction by only 0.64% across held-out targets and worsened error by 35% across held-out plates. The small target advantage disappeared when the four *Nkx2-1* wells were left out. The focal observation is more credible than the general predictor.

**Does altered epithelial identity change what a surviving fibroblast secretes, even at comparable viable epithelial abundance?** A difference in a specified fibroblast-derived extracellular product per comparable fibroblast population across independent preparations would support altered communication. A difference explained by epithelial loss or fewer fibroblasts would favor an abundance effect. [La’ah et al., tumor-cell chemokine results](https://doi.org/10.1002/advs.202400370) show why assigning the producing cell matters. A bulk culture measurement could mix the two sources. The relevant product still needs to be identified.

<a id="a39"></a>

### A39 · Cellular origin of the gastric response

[Dossier](../../research_dossiers/A39.md) · [Current evidence](../../../Research%20Article/gate2_N2_nabhan_2026/README.md)

[Nabhan et al., Fig. 3G](https://doi.org/10.1073/pnas.2606113123) already identified gastric induction with *Becn1* loss. Ravel's [initial screen](../../../Research%20Article/gate2_N2_nabhan_2026/reports/DIALOGUE_RESULTS.md) found little change in the broad AT2-linked readout. In the [follow-up](../../../Research%20Article/gate2_N2_nabhan_2026/reports/PHASE57_RESULTS.md), *Becn1* and *Atg16l1* showed similar RNA changes for genes linked to accessibility loss in a separate *Nkx2-1* experiment (−0.179 and −0.162), yet their four-gene gastric contrasts were +2.600 and +0.323 log₂ units. These are RNA contrasts across wells. The chromatin observations came from a different comparison.

**Can a perturbed alveolar cell acquire gastric features while retaining alveolar identity, or do different populations explain the well average?** Joint expression in target-confirmed cells across independent preparations would support an intermediate state. Segregation would favor a population explanation. Even genuine coexpression cannot establish a stable fate switch. [Toth et al., Figs. 6–9](https://doi.org/10.1038/s41467-023-44184-0) examined *Nkx2-1* loss, a different perturbation. The [*Trp53* scoring discrepancy](../2026-12-27-question-rationale/README.md#a39) contributes no support to this question.

<a id="a40"></a>

### A40 · Cavity macrophage identity and cargo handling

[Dossier](../../research_dossiers/A40.md) · [Current evidence](../../../Research%20Article/gate3_2R_B2_pestal_2025/README.md)

[Pestal et al. (2025), Figs. 1–5](https://doi.org/10.1084/jem.20240379) distinguish KLF2-dependent cavity macrophage development from individual identity markers. [Rosas et al., Figs. 1B–C and 4A](https://doi.org/10.1126/science.1251414) already separated TIM-4 on recovered cells from population recovery. [Han et al. (2026), Figs. 1, 3 and 4](https://doi.org/10.1126/sciimmunol.aeg8653) identified distinct maturation routes. An altered mixture of those routes could change the average marker profile.

In [Pestal phase 1](../../../Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_RESULTS.md) and [phase 7](../../../Research%20Article/gate3_2R_B2_pestal_2025/EXTENSION_RESULTS.md), *Marco* rose in both *Gata6*-loss datasets while *Timd4* fell by unequal amounts. Both fell with retinoid blockade relative to stromal coculture. The [Roberts comparison](../../../Research%20Article/gate3_2R_B1_roberts_2017/RESULTS.md) linked *Marco* to cargo status across three other tissues. The transcript increase could follow uptake. [Roberts et al. (2017), Figs. 2 and 6–7](https://doi.org/10.1016/j.immuni.2017.10.006) also distinguish recognition of apoptotic material from the response to it.

**Among mature cavity macrophages of the same origin, does MARCO identify a difference in cargo handling when TIM-4 and identity diverge?** An association between the initial protein phenotype and subsequent uptake per surviving cell, reproduced across animals, would support functional separation. Disappearance within a maturation route would favor selection. RNA from recovered cells leaves both possibilities open. A claim that MARCO itself causes uptake would require separate evidence.

<a id="a43"></a>

### A43 · Persistence after SIRT3 expression returns to baseline

[Dossier](../../research_dossiers/A43.md) · [Current evidence](../../../Research%20Article/gate3_2R_C1_mu_2026/README.md)

[Mu et al. (2026), Fig. 8](https://doi.org/10.1038/s43587-026-01175-2) compared aged hematopoietic stem cells (HSCs) under continued donor conditions. In [Mu phase 3](../../../Research%20Article/gate3_2R_C1_mu_2026/DIALOGUE_RESULTS.md), only three of 16 inflammatory promoters retained concordant relative directions across two histone marks, accessibility and every single-library omission. *Ccl2* ranked higher, *Rela* and *Stat3* lower. At *Il6* the marks and accessibility diverged. Control equivalence for one histone series is unverified, and relative ranks do not measure absolute modification levels.

[Zeng et al. (2026), Figs. 1–3 and 5](https://doi.org/10.1038/s41586-026-10522-7) provide a recovery precedent in human HSCs. **Does a locus-specific state in comparable HSCs outlast elevated SIRT3 and accompany altered recall in their descendants?** Persistence after return to baseline would separate the state from continued expression. Persistence without changed recall would weaken the functional interpretation. Reversion would favor ongoing regulation. Serial transplantation under continued expression answers a different question. The three loci were chosen after examining the results.

## Biological questions that need a sharper premise

<a id="a3"></a>

### A3 · Macrophage history after recovery

[Dossier](../../research_dossiers/A3.md) · [Current evidence](../../../RQ_Specified/A3_macrophage_injury_history/README.md)

[Damani-Yokota et al. (2026), Figs. 3–4](https://doi.org/10.1038/s41586-026-11060-y) provide functional evidence of local training in nerve-associated lung macrophages. [Daniel et al. (2026), Figs. 1–4](https://doi.org/10.1073/pnas.2600693123) report persistent chromatin features after cytokine withdrawal in marrow-derived macrophages. The [six Ravel libraries](../../../RQ_Specified/A3_macrophage_injury_history/reports/RNA_CONTEXT_DISPLAY_V1_RESULTS.md) in [GSE247943](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE247943) belong to Daniel's [GSE247946 series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE247946). They cannot serve as independent support. *Egr2* and *Irf4* remained above control while other transcripts diverged. [Aegerter et al., Figs. 5–7](https://doi.org/10.1038/s41590-019-0568-x) make cell origin a serious alternative. The remaining question needs a particular retained feature and a later response within the same origin after tissue recovery. Prior stimulation can already be taken as a published premise.

<a id="a7"></a>

### A7 · Starting state and the consequences of CEBPA loss

[Dossier](../../research_dossiers/A7.md) · [Current evidence](../../../RQ_Specified/A7_cebpa_baseline_state_dependence/README.md)

[Hassan and Chen (2024), Figs. 3, 5 and 6](https://doi.org/10.1038/s41467-024-48632-3) showed that neonatal and mature alveolar type 2 (AT2) cells lose aspects of identity after *Cebpa* deletion, yet their capacity to re-express the progenitor marker SOX9 differs. Injury also changes the adult response. [Sawhney et al. (2025), Fig. 7h–l](https://doi.org/10.1038/s41467-025-64224-1) distinguished a defense-associated state from a repair-associated trajectory after *Cebpa* loss. Their separation is already published.

In the [epithelial panel analysis](../../../Research%20Article/epithelial_state_specificity/results/SUMMARY.md), the comparison changed with the reference population. Both the transitional label and the *Sftpc* reference were assigned after treatment. **Within a single age and injury setting, does a prospectively identifiable AT2 state modify the response, or does the perturbation itself create the groups that look different?** Within each independently established starting state, compare the change in subsequent AT2 identity and AT1 contribution against the corresponding control across animals. A different response by prior state would support differential susceptibility. Similar responses with different final proportions would favor a change in population mix. The analysis has not identified a susceptible population before treatment. Its principal contribution so far is a warning about using a post-treatment reference. I would hold the within-context hypothesis until an independent starting population is justified.

<a id="a24"></a>

### A24 · Stromal aging and the bladder barrier

[Dossier](../../research_dossiers/A24.md) · [Current evidence](../../../RQ_Specified/A24_bladder_stromal_urothelial_maintenance/README.md)

[Al-Naggar et al., Figs. 1–3](https://doi.org/10.1111/acel.14399) found senescence-associated features in differentiated umbrella cells even in young animals. [Meguro et al., aged bladder fibroblast study](https://doi.org/10.1038/s43587-024-00704-1) support a stromal effect in a tumor setting. In the [aging atlas](../../../Research%20Article/gate2_N4_nabhan_aging_atlas_2020/EXTENSION_RESULTS.md), *Lmnb1* detection moved in opposite directions in urothelial and mesenchymal compartments, with three mice per age. A tissue senescence score would obscure this difference. No particular aged stromal population has yet been connected to permeability in normal urothelium of comparable age. I would hold the barrier hypothesis until there is evidence for that link.

<a id="a34"></a>

### A34 · Treg movement and recovery

[Dossier](../../research_dossiers/A34.md) · [Current evidence](../../../RQ_Specified/A34_ezh2_ccr2_movement_fitness/README.md)

DuPage's decrease in *Ccr2* did not generalize to the [Wang comparison](../../../RQ_Specified/A34_ezh2_ccr2_movement_fitness/LITERATURE_CONTEXT.md). The latter point estimate was positive and changed sign with library omission. [Zhan et al., Figs. 5–6](https://doi.org/10.1038/s41423-018-0187-8) identify an inflammatory, accessory-cell-dependent fitness explanation. [Watanabe et al. (2024), Fig. 5](https://doi.org/10.1186/s12974-024-03144-1) compared migration across tissue contexts without the *Ezh2* contrast. Recovered Treg abundance can reflect either recruitment or survival. The first uncertainty is whether surface CCR2 actually differs between comparable cells in a specified setting. A general loss of CCR2-driven migration is a poor starting claim.

<a id="a36"></a>

### A36 · Early neuronal production and later survival

[Dossier](../../research_dossiers/A36.md) · [Current evidence](../../../RQ_Specified/A36_aged_il10_sustained_neuronal_output/README.md)

[Navarro Negredo et al. (2026), Fig. 6G–J](https://doi.org/10.1016/j.immuni.2026.01.016) already measured both progenitors and newborn EdU⁺NeuN⁺ cells. The [article review](../../../Research%20Article/gate3_12_navarro_negredo_2026/QUESTION_DEVELOPMENT_20261110.md) found no clear direct D25K advantage over wild-type IL-10 at the early marker endpoints. The [later analysis](../../../RQ_Specified/A36_aged_il10_sustained_neuronal_output/RESULTS.md) is mixed. A larger initial cohort and improved survival of the same cohort would have different implications. A later count by birth cohort in aged animals, interpreted against the initial cohort size, could separate them. This is a durability question. The early result is insufficient to favor a variant-specific survival mechanism.

<a id="a37"></a>

### A37 · Fibroblast recovery after epithelial RNA normalizes

[Dossier](../../research_dossiers/A37.md) · [Current evidence](../../../Research%20Article/gate2_N2_nabhan_2026/README.md)

[Phase 6](../../../Research%20Article/gate2_N2_nabhan_2026/reports/PHASE57_RESULTS.md) found that AT2 RNA approached the untreated value by day 42 while the resident fibroblast score remained lower at day 63 in [GSE264278](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264278). Each arm shared a capture. Dropping individual sample tags cannot remove arm–capture confounding.

**The literature already goes beyond a transcriptional association.** [Jones et al., August 2026 preprint, Figs. 1, 5f–g and 6](https://doi.org/10.64898/2026.08.17.745350) report persistent disruption of fibroblast identity after injury, increased AT2 proliferation with fibroblast LINC disruption and improved fibroblast identity at days 14–28. These observations make a general claim that fibroblast recovery supports regeneration redundant. The unresolved point is whether late AT2 renewal still lags in animals with apparently recovered AT2 RNA at late time points. Normal renewal would argue that the residual fibroblast score has little functional consequence at that time. The preprint's interventions and times do not provide that comparison.

<a id="a38"></a>

### A38 · Spatial position within a fibrotic lesion

[Dossier](../../research_dossiers/A38.md) · [Current evidence](../../../Research%20Article/gate2_N2_nabhan_2026/README.md)

[Vannan et al. (2025), Figs. 2–4](https://doi.org/10.1038/s41588-025-02080-x) describe spatial niches in the same material. [Phase 4](../../../Research%20Article/gate2_N2_nabhan_2026/reports/PHASE34_RESULTS.md) found lower surfactant RNA near *CTHRC1*-positive fibroblasts in 16 of 20 donors by relative distance. The median difference changed from −0.080 to −0.004 at a fixed radius and to −0.004 against any fibroblast. [Jaiswal et al. (2026), Fig. 4D–J](https://doi.org/10.1016/j.xgen.2025.101066) showed a combined inflammatory environment could induce an aberrant transition in human AT2 organoids. A common lesion environment is a credible explanation for both cell states. A specific neighbor effect would require variation in neighbor identity at comparable injury within donors. I would not infer feedback from the current spatial pattern.

<a id="a41"></a>

### A41 · Local regulation of macrophage differentiation

[Dossier](../../research_dossiers/A41.md) · [Current evidence](../../../Research%20Article/gate3_2R_B2_pestal_2025/README.md)

[Pestal et al., KLF4-deficient alveolar macrophages](https://doi.org/10.1084/jem.20240379) and [Dörr et al., Fig. 2A–D](https://doi.org/10.1126/sciimmunol.abj0140) motivated a shared pathway. [Phases 4 and 8](../../../Research%20Article/gate3_2R_B2_pestal_2025/EXTENSION_RESULTS.md) found almost no genome-wide agreement. *Perp*, *Cpne5* and *Car4* fell in both adult contrasts and already fell with embryonic *Cebpb* loss. Adult C/EBPβ peaks supported the first two start regions. [Bojcsuk et al. (2026), Figs. 2H and 4E](https://doi.org/10.1093/nar/gkag824) provide motif and expression context. These measures cannot establish KLF4 occupancy. Shared regulation requires evidence at the same element and developmental stage. A common shift in maturation could lower all three genes. This is a credible locus-level possibility with only one side of the binding evidence.

<a id="a44"></a>

### A44 · Inflammatory history in recipient marrow

[Dossier](../../research_dossiers/A44.md) · [Current evidence](../../../Research%20Article/gate3_2R_C1_mu_2026/README.md)

[Mu phase 5](../../../Research%20Article/gate3_2R_C1_mu_2026/DIALOGUE_RESULTS.md) separates old versus young source, preventive IL-1β blockade and donor SIRT3 status. [Mu et al., Figs. 4–6](https://doi.org/10.1038/s43587-026-01175-2) measure recipients at different times while donor effects may continue. [Zeng et al., Figs. 1–3 and 5](https://doi.org/10.1038/s41586-026-10522-7) establish inflammatory memory in a different HSC setting. [Ross et al., Figs. 2–4](https://doi.org/10.1038/s41586-024-07238-x) show why precursor composition matters. None of these identifies a durable change in a recipient's own HSCs following the mature-cell transfer. The missing premise is a host-derived effect after donor clearance and resolution. Until then, continued stimulation is sufficient to explain the observations. Prevention cannot be taken as reversal.

## Exclusions from the biological shortlist

The following entries remain useful as studies of measurement, replication or prediction. The reason for exclusion applies to the registered comparison. A biologically interesting idea suggested by a score would need evidence of its own.

<a id="a0"></a>

### A0 · Cross-tissue transfer

[Dossier](../../research_dossiers/A0.md) · [Current evidence](../../../RQ_Specified/Retired/A0_conserved_epithelial_transition_program/README.md)

The [frozen lung-to-intestine test](../../../RQ_Specified/Retired/A0_conserved_epithelial_transition_program/reports/PILOT_V1_RESULTS.md) gave the intended intermediate-versus-mature direction in one of three mice. [Strunz et al., lung injury trajectories](https://doi.org/10.1038/s41467-020-17358-3) and [Liang et al., November 2026 preprint, Fig. 7](https://doi.org/10.64898/2026.11.08.765110) support transitional states and cross-organ convergence. They do not validate this 50-gene ordering. The outstanding task is correspondence between states and transfer of the specified signature.

<a id="a1"></a>

### A1 · Regulatory prediction

[Dossier](../../research_dossiers/A1.md) · [Current evidence](../../../RQ_Specified/A1_transitional_epithelial_state_distinction/README.md)

[Lynch et al. (2026), published abstract](https://doi.org/10.1093/ajrcmb/aanag157) link AP-1, transitional chromatin and region-dependent AT1 differentiation. The [regional analysis](../../../RQ_Specified/A1_transitional_epithelial_state_distinction/reports/REGULATORY_FATE_REPORT.md) measures HOPX acquisition and includes preparation-sensitive histone comparisons. The unresolved comparison asks whether an early regulatory feature adds information beyond similar RNA for the same lineage's subsequent output. This is a prediction question until a specific regulatory alternative is distinguished.

<a id="a5"></a>

### A5 · Developmental RNA recurrence

[Dossier](../../research_dossiers/A5.md) · [Current evidence](../../../RQ_Specified/Retired/A5_developmental_programme_reuse/README.md)

[Ke et al. (2025), Figs. 1–5](https://doi.org/10.1016/j.devcel.2024.11.017) already connect morphogenesis and repair through transitional populations. Ravel's [member-level result](../../../RQ_Specified/Retired/A5_developmental_programme_reuse/reports/FEATURE_CONTEXT_DISPLAY_V1_RESULTS.md) is more specific. In the same 24 mice, six of seven junction or polarity candidates had positive mean contrasts while all four transport means were negative. The pending independent comparison currently needs a library-to-mouse key for [GSE303646](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE303646). [Liu et al. (2026), airway lineage results](https://doi.org/10.1038/s41586-026-11127-w) also show a CLDN4-positive intermediate on a different route. A functional seal preceding mature recovery would be an interesting separate question. Neither detection frequency nor a recovered key would demonstrate it.

<a id="a8"></a>

### A8 · Early maturation score

[Dossier](../../research_dossiers/A8.md) · [Current evidence](../../../RQ_Specified/Retired/A8_maturation_component_at1_contribution/README.md)

[Choi et al., Fig. 7](https://doi.org/10.1016/j.stem.2020.06.020) separated entry into transition from later maturation. In [Ravel's panel attribution](../../../RQ_Specified/Retired/A8_maturation_component_at1_contribution/reports/PANEL_ATTRIBUTION_V1_RESULTS.md), only 34 of 140 unit, seed and panel contrasts qualified. Some directions changed across technical seeds. Repeated seeds give no extra biological replication. The unresolved increment in forecasting subsequent mature AT1 contribution is useful for prediction, with no particular mechanism identified by the panel.

<a id="a10"></a>

### A10 · Organoid growth prediction

[Dossier](../../research_dossiers/A10.md) · [Current evidence](../../../RQ_Specified/Retired/A10_organoid_growth_outcome/README.md)

[Nabhan et al., Figs. 1–3](https://doi.org/10.1073/pnas.2606113123) measured organoid establishment and growth. The [same-screen model](../../../RQ_Specified/Retired/A10_organoid_growth_outcome/reports/FOLLOWUP_RESULTS.md) combines concurrent imaging and RNA, with negative held-out R² on three of four plates. Earlier measurements and independent preparations would establish whether the forecast transfers. They would leave the cause of growth unspecified.

<a id="a16"></a>

### A16 · CD177 attribution

[Dossier](../../research_dossiers/A16.md) · [Current evidence](../../../RQ_Specified/Retired/A16_cd177_state_attribution/README.md)

[England et al. (2025), Fig. 4A–D and Fig. S5A–M](https://doi.org/10.1016/j.stem.2025.01.011) already detected CD177 protein in mutant epithelial clones. Cells sorted by CD177 and ITGA2 generated organoids that again contained both marker states. The four starting fractions also gave similar mixtures of states in the authors’ follow-up. This directly weakens the idea that CD177 alone marks a stable branch.

[Matching](../../../RQ_Specified/Retired/A16_cd177_state_attribution/reports/STAGE1_RESULTS.md) reduced the four-gene contrasts from 1.256 to 0.410 and from 1.332 to 0.315 in two libraries, with residual imbalance. Protein localization in the paper does not establish the source of each transcript in those libraries. The surviving question needs a specific later response **within comparable starting states** that the published plasticity comparison did not test. Recovering another cross-sectional protein measurement would add little.

<a id="a18"></a>

### A18 · Neighboring wild-type clones

[Dossier](../../research_dossiers/A18.md) · [Current evidence](../../../RQ_Specified/A18_neighbor_wt_expansion_identity/README.md)

[England et al., Figs. 5G–J and 6E–F](https://doi.org/10.1016/j.stem.2025.01.011) already reported larger nearby wild-type clones without a corresponding distance gradient in loss of pro-Sftpc. The [pooled spatial comparison](../../audits/2026-09-28-england-paper-rqs/REPORT.md#a18-retain-as-a-conditional-mechanism-question) revisits the distinction. Restoring mouse and clone identities would improve the analysis of dependence. It would not establish two separate causal pathways. The descriptive finding belongs to the paper.

<a id="a26"></a>

### A26 · Age, organ and repertoire diversity

[Dossier](../../research_dossiers/A26.md) · [Current evidence](../../../RQ_Specified/Retired/A26_tissue_context_cd8_ageing/README.md)

[Shifrut et al.](https://doi.org/10.3389/fimmu.2013.00379) studied CD4 cells. The closer precedent is [Mark et al. (2022), Fig. 1A–E](https://doi.org/10.3389/fimmu.2022.939394), which already includes CD8 subsets, spleen and marrow, 12- and 52-week-old mice and diversity estimates at common depth. [Ravel's comparison](../../../Research%20Article/gate2_N4_nabhan_aging_atlas_2020/EXTENSION_RESULTS.md) lacks sufficient paired marrow CD8 coverage. Mark et al. also reported insufficient naïve marrow cells for TCR libraries, which limits comparisons across subsets. An older age range and a different concentration statistic could extend that measurement. They do not explain why the repertoires would differ.

<a id="a27"></a>

### A27 · Within-state clone concentration

[Dossier](../../research_dossiers/A27.md) · [Current evidence](../../../RQ_Specified/A27_cd8_repertoire_state_redistribution/README.md)

[Ahmed et al.](https://doi.org/10.4049/jimmunol.182.2.784) reported age-associated clonal shifts within naïve CD8 cells. [Mogilenko et al.](https://doi.org/10.1016/j.immuni.2020.11.005) described expanded GZMK-positive populations. [He et al. (2025), Fig. 3](https://doi.org/10.1073/pnas.2425992122) add age-stratified clonality. [Ravel's estimate](../../../RQ_Specified/A27_cd8_repertoire_state_redistribution/reports/SOURCE_CODE_CONCENTRATION_V1_RESULTS.md) varies with receptor eligibility and the construction of cell labels. The unresolved task is quantitative attribution of a known pattern. Neither clone survival nor selective expansion follows from repeated receptor keys alone.

<a id="a30"></a>

### A30 · Compartment-associated inflammatory RNA

[Dossier](../../research_dossiers/A30.md) · [Current evidence](../../../RQ_Specified/A30_csf_compartment_effector_state/README.md)

The [paper-local question](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/rq_derivation/Q3_csf_compartment.md) departs from [Wang, Wagner and colleagues, Fig. S4](https://doi.org/10.1016/j.celrep.2025.115799) by pairing compartments in the same [Schafflick dataset](https://doi.org/10.1038/s41467-019-14118-w). The [restricted comparison](../../portfolio_extensions/2026-10-07/g3_immune/A30_RESULTS.md) remained positive in six of seven donors, with as little as 3.9% CSF coverage in one. [Van Puijfelik et al. (2026), Figs. 2–3](https://doi.org/10.1016/j.ebiom.2026.106324) supply a specific candidate population already enriched in CSF. A stronger statistical adjustment cannot distinguish selective entry from acquisition of the state in CSF. The registered RNA comparison addresses association.

## Source discrepancy

<a id="a42"></a>

### A42 · Lung architecture and endurance after transfer

[Dossier](../../research_dossiers/A42.md) · [Current evidence](../../../Research%20Article/gate3_2R_C1_mu_2026/README.md)

**The registered summary pairs smaller airspaces with lower endurance. That pairing reverses the endurance direction in the comparison used to support it.** [Mu et al., Fig. 7a–f](https://doi.org/10.1038/s43587-026-01175-2) compare SIRT3-overexpressing (T3) and control (Cre) hematopoietic sources within each transferred lineage. Both source groups came from aged chimeras. The old-versus-young source contrast in Fig. 4 is a separate experiment.

| Young recipient group | Alveolar size, T3 / Cre | Treadmill time, T3 minus Cre |
|---|---:|---:|
| Myeloid transfer | 0.567 | +26.58 minutes |
| T-cell transfer | 0.982 | +1.32 minutes |

[Phase 1 and Phase 5](../../../Research%20Article/gate3_2R_C1_mu_2026/DIALOGUE_RESULTS.md) · [Lung summaries](../../../analysis/research/runs/mu26d_lung_v1/summaries.tsv) · [Transfer contrasts](../../../analysis/research/runs/mu2026_s3_v1/contrasts.tsv)

The paper places smaller airspaces alongside less age-associated enlargement. The data describe group differences at two weeks. Lung fields and treadmill results cannot be paired by recipient from these files. No common early injury, regeneration trajectory or production of mature epithelium was measured. The proposed repair deficit therefore lacks its stated premise. The [retirement record](../../../RQ_Specified/Retired/README.md#literature-review-of-27-december-2026) retains the original hypothesis and specifies the evidence needed to reopen it.
