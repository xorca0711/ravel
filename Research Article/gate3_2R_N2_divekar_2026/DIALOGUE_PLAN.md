# When does RNA methylation leave a lasting change in gene regulation?

**Planning record.** See [completed analyses and unresolved comparisons](DIALOGUE_RESULTS.md) and the [source decisions](DIALOGUE_EVIDENCE.md) for the subsequent execution. The proposed steps below preserve the original rationale.

[Article guide](README.md) · [Existing results](RESULTS.md) · [Source checks and literature](DIALOGUE_SOURCES.md) · [Figure gallery](FIGURES.md)

**25 December 2026 · Di26-P01 · Proposed exploratory extensions.** The numbered questions below are reading questions for this article. They carry no new registry identity. The figures and directions in Divekar, the earlier Ravel runs and the comparison literature were visible before planning. Only the repository review and public metadata checks have been performed for this proposal.

## Where to begin

First determine whether the machinery that helps establish silencing leaves a reproducible signature across the two CD55 screens. Then ask whether the selectivity seen at HERV-K is concentrated at particular repeat copies. In parallel, ask how well a short-term cytokine response in skin accounts for expression differences during recovery. A positive result in one system does not make the other dependent on the same pathway.

| Reading question | First informative comparison | What still requires different evidence |
|---|---|---|
| Q1. What does WTAP contribute at the promoter? | Phase 1. Compare early proximity and editor preference across the whole eligible screen. | An assembled writer with independently altered catalytic activity and matched promoter occupancy. |
| Q2. What determines how YTHDC1 interprets an RNA mark? | Phase 1. Evaluate YTHDC1 separately from the writers and common KRAB factors. | Reader-dependent recruitment of particular enzymes at the same promoter. |
| Q3. Does RNA select the DNA copy? | Phases 2–3. Ask whether individual copies stand out after accounting for technical and chromatin differences. | Tracing a transcript from its source to a recipient copy, or perturbing the source separately. |
| Q4. Does DNA methylation initiate HERV-K shutdown or stabilize it? | Phase 3. Compare DNA methylation with accessibility during normal capacitation. | Nascent transcription, RNA turnover and a time-resolved methylation perturbation in the same system. |
| Q5. Does HERV-K silencing help cells exit naïve pluripotency? | Phase 2. Compare linked gene responses across two clones against matched active elements. | A selective change to the element linked to a subsequent change in cell state. |
| Q6. Can the route into silencing affect reactivation? | Phase 4. Establish whether available restimulation records support a temporal comparison. | Matched initial silencing, editor clearance and the two writer fusions under the same challenge. |
| Q7. Can epidermal cells retain a history of inflammation? | Phase 5. Separate acute cytokine responses, residual tissue differences and past exposure. | A within-person exposure history, matched rechallenge and recovery, plus evidence for WTAP-dependent methylation. |

**Start Phases 1 and 5A independently.** Qualify the Phase 2 matrices at the same time. Reserve the larger genomic comparisons until usable coordinates and independent preparations are identified. Phase 4 can end as a source assessment. The skin analysis can proceed independently.

## Lessons from earlier extensions

- **Nabhan.** In [Phase 3](../gate2_N2_nabhan_2026/reports/PHASE34_RESULTS.md), matching well coverage alone left a CTHRC1 difference of +0.176 log₂ units. Including number and mean size left +0.043. Both the covariates and the eligible wells changed. In [Phases 5–7](../gate2_N2_nabhan_2026/reports/PHASE57_RESULTS.md), epithelial and stromal signals recovered on different schedules. For the new work, show results on common support and keep barrier and inflammatory outcomes separate.
- **Pestal.** The [four-phase analysis at revision 2876f0a0](https://github.com/xorca0711/ravel/blob/2876f0a0/Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_RESULTS.md) found PU.1 overlap at 28.3% of KLF2 windows versus 22.7% of matched controls. Selected macrophage markers agreed when broader transcriptional responses barely did. Apply both lessons here. Match genomic backgrounds and show the full eligible distribution alongside selected factors. That revision was separate from main at review.

## Phase 0 · Resolve which comparisons the sources can support

[Access log and sample checks](DIALOGUE_SOURCES.md) record the completed part. The 25 December NCBI and ENA searches did not recover public runs for PRJNA1477060. Keep the direct H9 replay open to a future release. Phase 1 can proceed from the corrected tables and the external studies can be assessed separately.

**First execution deliverable.** Make a per-study manifest with file versions, checksums, assay, build, units, group and culture or donor keys, missing arms, matrix scale, and reasons for exclusions. Compare matrix columns against the source sample records, including duplicate names and case changes. Identify technical subdivisions before counting preparations. Do not infer a shared individual across studies from matching sample numbers. If a join fails, retain a single-assay analysis with its narrower endpoint. The absence of a raw assay does not invalidate an existing published-panel observation.

## Phase 1 · Does early proximity identify factors with a reproducible CRISPRoff preference?

**Q1 and Q2 · First local analysis.** The [corrected screen](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen_factors.tsv) already reports positive CRISPRoff-minus-CRISPRi differences for WTAP and VIRMA in both libraries. METTL3 and YTHDC1 change sign. The [proximity tables](../../analysis/research/runs/n2_divekar_2026_supplement_v2/apex.tsv) list WTAP and VIRMA in both 24-hour arrangements and YTHDC1 in S3. The next comparison asks how exceptional that combination is across the released targets.

1. Join the [complete v2 scores](../../analysis/research/runs/n2_divekar_2026_supplement_v2/screen.tsv) by unambiguous gene label. Audit duplicates, blanks, clipped IDs and no-site labels. Retain each library's eligible denominator and the intersection. Do not recover pseudo-controls from blank entries.
2. Within each library display the two editor scores as well as their difference. For each APEX category (both early lists, only one, neither listed), report the fraction positive in both libraries and the distribution of within-library differences. Benchmark genes in both early lists against genes listed in just one. As a sensitivity check, compare genes with similar mean enrichment across editors and report how many remain. This adjustment reuses the scores, so keep the unadjusted comparison primary. Check whether one library or an extreme gene drives the contrast. The unfiltered proteomic detection universe is unknown.
3. Label WTAP, VIRMA, METTL3, YTHDC1, SETDB1 and TRIM28 independently of the result. Preserve the 48-hour METTL3 exception and S5 bait-label ambiguity. Do not score missing APEX entries as zero or treat K562 CD55 and HEK293T CLTA as paired samples.

**Decision and figure.** A two-library scatterplot and a denominator table show whether the pattern extends beyond the selected writers. An early-list difference that persists across controls justifies prioritizing candidates for follow-up. If it disappears, report the individual writer observations and deprioritize proximity as a general predictor. A gene is the descriptive unit here. Guide sets do not estimate culture variance. Neither protein binding nor catalytic independence follows from this comparison.

## Phase 2 · Do the same repeat copies and nearby genes respond in both clones?

**Q3 and Q5 · Strongest external molecular comparison.** Zhang et al. already report increased LTR5_Hs activity and effects on nearby genes after METTL3 loss. The proposed increment is to examine how concentrated and reproducible that association is, including under matched genomic backgrounds. This is a separate model from H9 repriming.

- **2A, RNA.** In [GSE274217](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274217), inspect the gene, repeat-family and repeat-locus CSVs first. Compare passage 2 without doxycycline with the with-doxycycline condition separately within each of the two expanded-potential stem-cell clones. Use passage 3 to examine persistence of the response under continued withdrawal. Verify counts versus normalized values and whether replicates represent independent cultures. Report each clone separately. Doxycycline withdrawal, passage and changes in cell state remain coupled to the perturbation.
- **2B, localization.** Separate HERVK internal sequences, LTR5_Hs, solitary LTRs and intact proviruses where annotations permit. Preserve ambiguous assignments. For each clone, plot the distribution of locus contributions to the family change and test whether the direction remains when the most influential locus is omitted. Compare loci selected in one clone with the corresponding loci in the other, reversing the roles as a sensitivity check. Use an explicitly defined eligible set and record dependence between nearby loci. A copy label alone does not certify uniquely assigned RNA.
- **2C, host genes.** Prefer independently defined contacts or declared candidate targets. Compare host RNA changes with genes near other active, callable LTRs matched on distance to a transcription start site, baseline host expression, baseline accessibility where available and mappability. Keep a separate proximity-only analysis. Count each gene once per comparison and show chromosome-block sensitivity. Report naïve-state and non-naïve genes separately using an external, fixed annotation. The available 4C is P2 only. Contacts selected in that condition are descriptive and cannot establish contact gain.
- **2D, rival.** In [GSE275948](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275948) compare wild type with and without inhibitor, then compare TFAP2C-deficient and wild-type cells under inhibitor. There is no untreated knockout in the listed arms. Keep the two contrasts separate. Treat MeRIP/input as regional enrichment only when its read assignments and inputs can be verified.

**Decision and figure.** Show clone-by-copy changes beside the matched host-gene contrast. Repeatable, selective coupling motivates individual-locus work. Broad shifts across matched controls favor a more general state change. A response driven by one clone, assignment rule or locus narrows the claim accordingly. Naïve and primed RNA samples carry different clone labels. No direct state-by-treatment effect, RNA guidance in cis or trans, or causal exit from the naïve state can be inferred.

## Phase 3 · Does remethylation coincide with loss of accessibility?

**Q3 and Q4 · Independent developmental comparison.** Use [GSE218512](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218512) to compare day 0 with day 10 in HNES1 and chemically reset H9-EOS separately. This measures normal capacitation. Keep later culture media and conventional H9 controls distinct.

- Use the PBAT methylated and total counts at shared callable CpGs and ATAC signal over the corresponding annotated windows, on one verified assembly. Check the coverage-file coordinate convention before intersecting. Use LTR5_Hs as the focus and report L1HS and LTR7 separately. Compare within-family results at similar starting methylation, CpG density, accessibility and mappability. Display exclusions, matched denominators and coverage sensitivity.
- Keep the culture or biological preparation as the unit. Collapse verified technical lanes. Aggregate genomic copies within preparation and report between-line agreement. Pair molecular layers only at the line–stage level unless a shared preparation is documented. Do not attach RNA from Phase 2 to these samples.

**Decision and figure.** Plot stage changes in methylation and accessibility, including copies with one change alone. Such cases would justify a closer look at the sequence of events. Concordance across two endpoints leaves order unresolved. The time points cannot distinguish initiation from stabilization or RNA synthesis from decay. If intervals cannot be aligned, report family-level results only. A direct Divekar extension needs the H9 sample key, comparable controls, time-resolved DNA calls and independent transcription or decay measurements.

## Phase 4 · What does an activating challenge reveal after silencing?

**Q6 · Conditional source check first.** Nuñez 2021 [reporter and clone evidence](../gate3_2R_N1_nunez_2021/RESULTS.md) measures persistence and spontaneous recovery. In Divekar Fig. 3, similar early repression under two fusions does not establish matched post-clearance baselines. A separate [primary T-cell study, Fig. 1b–c](https://www.nature.com/articles/s41587-025-02856-w) followed expression through restimulation.

- Inspect the flow source data for donor, target, arm, measurement times, stimulation dates, denominator and starting expression. If recoverable, show within-donor changes in percent positive around the first common stimulation for CD55 and CD81. Show absolute starting levels and any unstimulated comparison. If pre-challenge expression differs substantially, compare trajectories descriptively. If only group summaries exist, retain the published trajectory. Without an unstimulated arm, time and stimulation are inseparable.
- The deposited RNA and WGBS arms have different donor labels. Keep late target RNA and promoter methylation separate. Skip a generic molecular replay if it cannot inform the challenge comparison.

**Decision.** Distinguish a smaller initial response from faster return to silence only if early and later observations support both. Otherwise name the missing window. Standard CRISPRoff versus CRISPRi in T cells cannot establish how the two WTAP and METTL3–METTL14 fusions behave at CLTA. The original question remains open even if these curves are informative.

## Phase 5 · Does barrier-associated expression recover alongside inflammation?

**Q7 · Start 5A alongside Phase 1.** This is the bridge to inflammatory memory. Distinguish an acute epithelial response, a residual difference in tissue during treatment and a response to a subsequent challenge.

| Job | Comparison and unit | Decision |
|---|---|---|
| **5A. Acute response** | [GSE243634](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243634). Within each of two donors compare IL-4 plus IL-13 with control in 3D skin models. Retain each single cytokine as context. Display the nested stimulations, WTAP and FLG separately, KRT1 as a second differentiation readout and S100A9 and SERPINB3 as inflammatory context. Check expression and gene mapping first. | If FLG changes while WTAP RNA stays similar, the acute barrier response can occur without an obvious change in WTAP transcript abundance. Concordance suggests a shared response. Neither outcome measures writer activity or memory. |
| **5B. Tissue recovery** | [GSE130588](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130588). Audit the patient × site class × visit × arm table, probe specificity and missing visits. Estimate the change in each patient's lesional-minus-nonlesional expression gap from baseline to week 16. Compare those changes between dupilumab and placebo separately for each marker. Keep week 4 lesional trajectories separate. | Compare residual FLG and KRT1 gaps with inflammatory markers on the same patients. Check the two absolute tissue values, arm-specific loss to follow-up, skin composition and probe sensitivity. A shrinking gap could reflect change at either site. A nonlesional site need not have been never affected. |
| **5C. Cell source, only if informative** | For a persistent bulk signal, check whether the residual is compatible with cell composition or differences within keratinocyte strata. Require donor-linked comparable skin samples before donor-level summaries. The four [GSE162054](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE162054) records inspected represent healed AD only. | Without comparable controls and processing, retain a cell-source description or stop. Do not pool unmatched healthy donors across studies as a substitute for a within-person comparison. |

**Decision and figure.** Plot the acute donor profiles beside the patient-level recovery contrasts, without pooling scales. Persistent barrier differences alongside reduced inflammatory signals would motivate a history-dependent response test. Parallel recovery weakens the case for a residual baseline signal while leaving a later challenge open. Bulk RNA does not measure filaggrin protein, barrier function, DNA methylation or relapse. A direct comparison would follow keratinocytes from previously affected and never-affected sites within the same person under equivalent later stimulation. It would track recovery of filaggrin protein and barrier function after withdrawal and distinguish initial WTAP dependence from ongoing niche signals.

## Execution and reporting

Use [research governance](../../docs/RESEARCH_GOVERNANCE.md) for new versioned contracts, input hashes, exclusions, preflight, distinct run IDs and verified receipts. Keep existing v1/v2 outputs intact. Review matrix units and biological independence before choosing a model. Show estimates per biological unit and uncertainty only where justified. Keep screens exploratory and define any testing family before analysis.

For each completed comparison retain the source key, denominator or exclusions, a plotted data table, an independent arithmetic check and a short interpretation. Update the article's results and figure gallery with supported, mixed and unavailable outcomes. A missing input holds the dependent comparison only. No run, registration change or claim promotion is implied by this plan.
