# A33: literature context

Current synthesis: 12 November 2026; underlying review: 7 November, with a [bounded Wang-informed refresh](../../../Research%20Article/gate3_10_wang_2018_ezh2/RQ_FOLLOWUP_REVIEW_20261112.md). Source revisions: original review `4ae13c0`, Wang evidence `5f8caee`; refreshed integration base `30a4a7b`. Search queries, exact locators, versions and access limits are recorded in the refresh; this is not an exhaustive novelty assessment. [Question](README.md) · [Dossier](../../../docs/research_dossiers/A33.md).

## Published starting point

| Primary source | Exact locator / measured context | Relevance to this question | Access and limit |
|---|---|---|---|
| [DuPage 2015](https://doi.org/10.1016/j.immuni.2015.01.007) | Figure 6A–F: sorted Foxp3-positive Treg RNA and external regulatory context; Figures 5 and 7: lineage/functional observations | Motivates the Ezh2/state problem; source RNA is not an activation intervention. | Earlier local full-text/source read; exact replay remains adapted. |
| [Panetti 2025](https://doi.org/10.1038/s41590-025-02300-w) | Figures 5–6, Extended Data 8; activation/priming and Blimp-1-related AREG output | Published premise for the output assay. Broader T-cell deletion does not establish Treg-restricted PRDM1 mediation here. | Full primary Results and relevant Methods read previously; reusable same-day audit. |
| [Peeters 2024](https://doi.org/10.1016/j.celrep.2024.114724) | Figure 7F–G, S7H and RNA-seq STAR Methods | EZH2 gain/TIGIT already has precedent; fresh protein and cultured RNA are different endpoints. | Primary XML/Methods inspected; selected rlog deposit qualified. |

Publication versions, source identity and detailed read/access history are recorded in the [article source audit](../../../Research%20Article/gate3_09_dupage_2015/candidates/SOURCE_QUALIFICATION.md) and [refresh record](../../../Research%20Article/gate3_09_dupage_2015/rq_derivation/README.md#search-record). No absent search hit establishes novelty or absence of a correction.

**27 December 2026.** [Panetti et al. (2025)](https://doi.org/10.1038/s41590-025-02300-w) link
TIGIT and TCR signals to AREG induction in primed Tregs (Figs. 5–6).
[Arpaia et al. (2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4603556/)
found that IL-18 or IL-33 could elicit AREG secretion without TCR engagement
(Fig. 6A). This makes the stimulus central to A33. Basal RNA alone gives no
estimate of the extra release attributable to TIGIT engagement.
[Comparison of the two contexts](../../../docs/research_reviews/2026-12-27-question-rationale/README.md#a33).

## Repository observation

Wang adds lower Tigit and Prdm1 but higher Areg RNA after four days of culture. All three directions persist in the recorded strict-control and library-omission checks. Each omission retained the normalization factors from the full set of libraries. This strengthens the reason to separate basal abundance from the TIGIT-evoked AREG response; it neither confirms nor falsifies the registered smaller-response prediction. [Wang table](../../../analysis/research/runs/wang18_s4_context_v1/context_directions.tsv) · [Interpretation](../../../Research%20Article/gate3_10_wang_2018_ezh2/BIOLOGICAL_INTERPRETATION_V1.md).

Wang uses four deficient and five deposited-control libraries, with a four-library +/+ sensitivity. Mouse/pool and processing assignments remain unresolved, and the supplement disagrees with deposited control labels. The five-gene panel was outcome-exposed. Its different source scales permit descriptive direction checks, not a pooled effect, population inference or independent biological replication.

Lower Tigit and Prdm1 RNA in DuPage KO-low Tregs motivates an output-response question. The follow-up makes that question more specific: the two transcripts reverse direction between fresh and cultured EZH2-gain samples, while Areg does not follow their cultured decrease. No AREG secretion or response deficit has yet been measured.

[DuPage coding screen](../../../Research%20Article/gate3_09_dupage_2015/TARGET_SCREEN_RESULT.md) · [executed gain-context follow-up](../../../Research%20Article/gate3_09_dupage_2015/CANDIDATE_ANALYSIS_RESULT_V1.md). The [question-page table](README.md#evidence-analyses-and-next-steps) shows candidate-specific values and unfavorable anchors. DuPage values are differences of mean log2(FPKM + 1), from 11 retained libraries; Peeters values are mean published rlog differences, from 12 libraries (three/group) in an author-selected matrix. These are different units and populations, not comparable effect magnitudes. Animals/pools and pairing remain unverified. Library-omission stability is not a confidence interval or independent replication.

## Does the evidence warrant the narrowing?

**Rationale verdict: a context-dependent RNA lead supporting an output-response question.** The gene directions and the published TIGIT mechanism justify asking about evoked AREG, but do not establish that the Ezh2-deficient cells have lost this function. The unfavorable Areg sensitivity and the gain-context discordance remain part of the rationale. PRDM1 is a conditional mediation question, not an independently validated second target.

All original DuPage outcomes and relevant published narratives were exposed. The selected Peeters candidate run was frozen for its descriptive comparison, but that later freeze does not erase earlier exposure. Shared-source reanalysis is not independent replication, and unlike alleles/states do not identify a causal inverse-response model.

## What this question could add

The neighboring-paper review adds an optional comparison of AREG responsiveness and conventional-T-cell suppression in aliquots from the same Treg preparations. Their relationship under Ezh2 loss remains unmeasured; AREG alone is not tissue repair. The primary response hypothesis is unchanged. The [12 November neighboring-paper pass](../../../Research%20Article/gate3_10_wang_2018_ezh2/RQ_FOLLOWUP_REVIEW_20261112.md#neighboring-article-flow-and-revisited-gaps) records DuPage/Peeters/Wang/Panetti, Zhang, Saxton and Yadav flows, the earlier Bockman lead and source-access limits; the later full-main-paper review below supersedes that access state. Published premises remain separate from this proposed comparison.

The 12 November refresh rechecked Panetti Figures 5d–e, 6h–l and Extended Data 8 against the proposed activation-context extension. Activation dependence itself is published; whether it modifies the Ezh2 genotype difference in evoked output remains untested. Access remains the reused full primary review plus refreshed indexed Results/legends, not a new full supplement read. [Search/version/access record](../../../Research%20Article/gate3_10_wang_2018_ezh2/RQ_FOLLOWUP_REVIEW_20261112.md#bounded-literature-refresh).

A context/boundary test of whether Ezh2 loss changes a receptor-evoked output, rather than another expression association. This can be informative even if the published TIGIT mechanism is reproduced. PRDM1 is a conditional mediator question, not a second independently selected target.

A2 and A9 concern epithelial AREG delivery and fibroblast recipient competence. A33 concerns receptor-evoked output from Tregs under Ezh2 perturbation, with no recipient-repair claim. A12 concerns IL-1 recipient context, not this source response.

## Public-source qualification, 12 November 2026

Panetti Figure 6h measures cellular AREG induction with transport/shedding inhibitors, not extracellular release. Public evidence qualifies a stimulation comparison; the Ezh2-conditioned extracellular response remains unmeasured. See [Panetti Figures 6h–i and stimulation Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC12571903/). The [technical audit](../../../Research%20Article/gate3_10_wang_2018_ezh2/public_gap_followup_20261112/G1_SOURCE_AUDIT_V1.md) records versions, searches, sample crosswalks and access boundaries. The [review and revised sequence](../../../Research%20Article/gate3_10_wang_2018_ezh2/PUBLIC_GAP_REVIEW_20261112.md) retain useful published precedents while holding only unsupported comparisons. Wang S4D resolves an acute established-Treg model precedent, not actual implementation or paired RNA/protein/recovery measurements. Bockman's [completed full-main-paper read](../../../Research%20Article/gate3_10_wang_2018_ezh2/BOCKMAN_FULL_READ_20261112.md) supersedes the earlier abstract-only tumor lead without creating a result for this RQ.

## Current hypothesis and rival

Under a common, demonstrably responsive activation context, Ezh2-deficient murine Tregs have a smaller TIGIT-engagement-minus-control AREG release response than matched genetic controls. This is an output-response hypothesis; it does not assert PRDM1 mediation or tissue repair.

Different activation history, receptor availability, cell selection or loss, and accessory/Fc effects can alter the response. A response deficit does not alone identify PRDM1 mediation.

## What the comparison would teach

First qualify surface TIGIT and a responsive AREG release assay under a common activation context. In matched aliquots, retain basal/reagent-control output, the engagement-minus-control response and absolute viable lineage recovery. Estimate the genotype difference between those two within-preparation responses. A higher basal output can coexist with a smaller inducible increment; neither should be hidden by reporting only fold induction or a final-cell-normalized value. Accessory/Fc effects and source attribution remain assay requirements. See the plan for the conditional activation-context extension; PRDM1 mediation and recipient repair require separate evidence. The [conditional extension](PLAN.md#conditional-extension) is a proposed comparison, not a result or a new RQ.

The immediate decision is whether the engagement-minus-control AREG response differs between genotypes under a common responsive activation context. A retained response would narrow the interpretation toward context or expression differences; an output deficit would justify asking whether receptor availability, general cell fitness or PRDM1 contributes. Measuring a genotype response effect does not require proving the entire pathway first.

A smaller KO response with comparable recovery supports an output deficit in the qualified assay. A comparable response weakens that prediction without negating the RNA result. A deficit tracking broad activation failure or cell loss leaves a general fitness account. If neither control responds, the assay cannot test the genotype prediction.

Common TCR/co-stimulation; TIGIT engagement versus matched reagent control in aliquots from Ezh2-deficient and matched-control preparations. Estimate the genotype difference in engagement-minus-control AREG release, retaining the two simple responses and baseline output.

Secreted AREG, assay background, absolute viable recovery and supportive TIGIT/Blimp-1 protein measurements. AREG per viable cell and total recovered output answer different questions; report both when interpretable.

Independent mice/preparations define units, with nested aliquots/wells. Model availability, actual alleles/control, tissue, timing, variance and precision are unresolved. Registration does not authorize or imply a new numerical run, laboratory execution, or a target-mediated causal claim.

## Reading the registered illustration

The existing illustration still depicts the unexecuted comparison. Wang adds RNA context, not measured receptor/protein amounts or functional outcomes; the working hypothesis and versioned artwork are unchanged.

The upper inset is the published activation-dependent premise. The two Tregs depict a proposed genotype comparison, not measured receptor amounts or equal output. The central double-headed arrow denotes comparison only. AREG dots and cell counts are qualitative; PRDM1 mediation and recipient repair remain untested. Anatomical, cell and protein glyphs are illustrative, not measured counts or molecular structures. The drawing cannot resolve the source and functional uncertainties described above.

## Hypothesis schematic

![A33: proposed biological comparison](schematics/A33_gpt_matte_v1.png)

GPT-generated matte illustration, 8 November 2026. The upper inset is the published activation-dependent premise. The two Tregs depict a proposed genotype comparison, not measured receptor amounts or equal output. The central double-headed arrow denotes comparison only. AREG dots and cell counts are qualitative; PRDM1 mediation and recipient repair remain untested. [Editorial review](../../../Research%20Article/gate3_09_dupage_2015/rq_derivation/FIGURE_REVIEW_20261108.md) · [Selected prompt](schematics/A33_gpt_matte_v1.prompt.txt). The initial vector comparison is retained as source history.

## Next literature check

The [7 November query/access record](../../../Research%20Article/gate3_09_dupage_2015/rq_derivation/README.md#search-record) distinguishes completed reads from uninspected leads and incomplete methods. The 12 November refresh qualifies the conditional extensions; refresh again when the actual model, perturbation or endpoint changes. Before executable design, retrieve the closest remaining methods/supplement needed for that exact comparison; source-wide absence or experimental readiness is not established by partial access.
