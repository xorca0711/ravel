# Current project state

## 2026-12-27 — Owner review of the waiting list

The owner returned A1, A18, A27 and A30 to [Waiting on data](RQ_Specified/WAITING_ON_DATA.md#questions-with-an-unresolved-premise).
The 47 questions now comprise [4 working priorities](RQ_Specified/README.md),
20 awaiting data and [23 retired questions](RQ_Specified/Retired/README.md).
The [criteria](RQ_Specified/Retired/README.md#retirement-criteria) distinguish
a missing biological comparison from a check that would only refine a measurement.
The 16 original retirements and seven further retirements stand. All registered
hypotheses and evidence grades remain unchanged.

The four folders returned to their original paths. The [file map](analysis/research/path_migrations.json)
retains every prior entry. The [restoration check](docs/RESEARCH_GOVERNANCE.md#return-of-a-retired-question)
verified all 400 preserved files, including 12 original Markdown snapshots,
with automatic line-ending conversion both enabled and disabled. The repository,
claim and migration checks passed locally. The Windows symlink test remains
unavailable. No biological analyses were rerun or external settings changed.

Before integration, review the [return rules](analysis/lib/path_migrations.py),
[base comparison](analysis/lib/research_governance.py) and [regression tests](analysis/tests/test_path_migrations.py)
in [PR #214](https://github.com/xorca0711/ravel/pull/214) alongside both CI results.
The pull request remains open for review.

## 2026-12-27 — Question registration and initial retirement review

[Pestal Q5](docs/research_dossiers/A45.md) and [Divekar Q7](docs/research_dossiers/A46.md)
are registered as A45 and A46. Both [await data](RQ_Specified/WAITING_ON_DATA.md).
The [four working priorities](RQ_Specified/README.md) remain unchanged.
The [retirement record](RQ_Specified/Retired/README.md) separates the 16 earlier
owner decisions from ten measurement, replication or attribution questions
and A42, whose injury premise rests on a misread comparison. The register
at this checkpoint contained 47 questions, with 4 working, 16 waiting and 27 retired.

The [review](docs/research_reviews/2026-12-27-waiting-literature/README.md) covers the
original 25 waiting questions. Figures and results remain in their source
packages. The [migration record](analysis/research/path_migrations.json) preserves
the historical references. A0 checks the original report and A16 verifies its
evidence in a temporary copy of the recorded layout.

Initial checks identified a stale claim manifest, two A0 report references,
broken links and eight missing contract documents. The corrected references
preserve the original hashes. Local checkout checks covered 789 migrations
and six historical snapshots with both line-ending settings. All 45 prior
hypotheses and 342 claim records retain their content. The numerical audit
still reproduces its 45 arithmetic checks. The storage check initially failed
because the dated inventory lacked the Mu promoter table and three later
Divekar references. The [inventory update](docs/audits/2026-12-26-repository-review/README.md#storage-and-access)
distinguishes the 56 current files from the original 55. No biological analyses
were rerun.

Independent review began with the [initial eleven retirement decisions](https://github.com/xorca0711/ravel/blob/ae29e9dd3f3f3c91cbc0bc0013c796ef5f693c90/RQ_Specified/Retired/README.md#literature-review-of-27-december-2026)
and the [two paper discussions](docs/research_reviews/2026-12-27-waiting-literature/PAPERS.md).
Check the A42 correction against Fig. 7 and the distinction between receptor
activity and receptor RNA in A45. In A46 the two cohorts remain separate.
The [historical links at that revision](https://github.com/xorca0711/ravel/blob/ae29e9dd3f3f3c91cbc0bc0013c796ef5f693c90/RQ_Specified/Retired/README.md#historical-records) gave
direct routes for eight original links in six frozen paper documents.
The Windows symlink test remains unavailable. No claim grade or external
setting changed.

## 2026-12-27 — Literature review of the waiting questions

The [literature review](docs/research_reviews/2026-12-27-waiting-literature/README.md) covers all 25 waiting questions.
[Four paper discussions](docs/research_reviews/2026-12-27-waiting-literature/PAPERS.md) trace additional possibilities.
This review preceded registration of A45 and A46 and the subsequent priority changes.

[Mu Fig. 7](docs/research_reviews/2026-12-27-waiting-literature/README.md#a42) compares T3 and Cre sources within
each lineage. The earlier A42 summary reversed the endurance direction.
The later retirement decision preserves the original hypothesis. A3 uses
a subseries of Daniel et al.’s study. The A37 timing question remains open.
[A16](docs/research_reviews/2026-12-27-waiting-literature/README.md#a16)
already has published protein localization and plasticity results. A separate
prospective response would need a biological rationale of its own.

At the review checkpoint five comparisons warranted discussion. The waiting
list was unchanged and all 45 hypotheses matched their recorded hashes.
The repository and governance checks passed. The Windows host skipped the
symlink privilege test. No analyses were rerun or external settings changed.

## 2026-12-27 — Question folders and biological rationale

[Working priorities](RQ_Specified/README.md) now lists the four carried questions.
[Waiting on data](RQ_Specified/WAITING_ON_DATA.md) covers 25, including the eight
pages for A37–A44. The 16 [retired folders](RQ_Specified/Retired/README.md) retain
their identifiers, evidence and reopening criteria. The [rationale review](docs/research_reviews/2026-12-27-question-rationale/README.md)
covers all 45 and compares five with the literature. No priority, hypothesis
or claim grade changed.

The first migration check exposed missing A31/A32 source references and
different line-ending conventions in the legacy and migration hashes.
The [file map](analysis/research/path_migrations.json) preserves the original
references and exact bytes. The first Windows checkout also changed one
archived A31 specification. After pinning its line endings, 612 files matched
their expected hashes with automatic conversion both on and off. The check
against main `db2ee82c` passed. The [A23 check](analysis/scripts/verify_retired_a23.py)
runs the unchanged verifier in a temporary copy of its recorded layout.
Review the relocation checks and CI entry point before integration.
The *Trp53* scoring difference in [A39](docs/research_reviews/2026-12-27-question-rationale/README.md#a39)
remains unresolved. No external settings changed.


## 2026-12-27 — Question homes for the package-held entries A37–A44

Each package-held question now has a home in
[RQ_Specified](RQ_Specified/README.md#all-45-current-questions) beside the A0–A36 homes, at the
owner's request. Each home is a pointer page: it carries the question, a table saying where the
evidence lives, a link to the dossier that holds the pinned working hypothesis, and the
measurement that would settle the question. It carries no numbers, tables or figures, so the
paper package stays the only copy of the evidence and nothing in the home can drift from it.
The working hypothesis is linked rather than repeated, because a second copy would drift from
the hash the registry pins and a reworded one fails the governance check by design.

The registry is unchanged: the entries stay package-held, each guide still names the paper
package as its entry point, and no check was loosened or added. Nothing in the governance code
knows about these folders; the repository validator checks their links and anchors like any
other page.

Three statements that were already stale were corrected with this pass: the topic map and
AI_CONTEXT said 37 question homes, and the dossier index said all 37 homes carry a literature
context and a visual hypothesis, which is true of A0–A36 and not of the eight new homes. No
analysis, claim, number or question ID changed.

## 2026-12-27 — Package-held questions A42–A44

Three questions from the December Mu 2026 round are
[registered](RESEARCH_QUESTIONS.md#package-held-research-questions-a37a44) as package-held
entries, bringing the register to 45 questions, A0–A44: A42 asks whether the lung difference
after myeloid transfer comes from less injury or poorer repair, A43 whether the promoter state
at *Ccl2*, *Rela* and *Stat3* outlasts SIRT3 expression, and A44 whether a transferred exposure
leaves a trace in the recipient's own marrow. Their evidence stays in the Mu 2026 package, so
each keeps a dossier and its hypothesis hash but carries no question home, literature file or
illustration. A43 and A44 both sit next to A3 and are worded to stay apart from it and from
each other: A3 concerns a tissue macrophage population in an animal that was itself injured,
A43 a sorted stem-cell state against withdrawal of its driver, A44 a previously unexposed host.
No question in A0–A41 concerns blood stem cells. Five further candidates from the same round
were screened out, the clone-selection question because the marrow difference falls from −0.533
to −0.317 once sequencing depth is balanced. The five A37–A41 status lines, which read
"Home · Dossier · Literature" with no links for entries that have neither a home nor a
literature file, now link to the dossier and the package. Registration is not acceptance, and
all three await a measurement that does not exist yet.

## 2026-12-27 — Project history in the root README

The [root README](README.md#how-the-project-developed) now explains how the reading
gates developed, what each covers and where the work stands. It also states the
revised research interests. The [article index](Research%20Article/README.md) opens
with the same gate order. [RQ_Specified](RQ_Specified/README.md) is marked as the
earlier working area. The question register stays canonical, and new question work
happens in the paper packages.

Dates and counts come from the repository record. The reasoning given for Gate 4,
the second round of Gate 3 and the October rename is wording the owner agreed on
27 December. Earlier records did not state it. The "Where it stands" paragraph is
now written against the merged register: 38 papers and 42 questions, A0–A41, with
A37–A41 package-held in the Nabhan 2026 and Pestal 2025 packages. "Recent work" now
also names the Mu 2026 round, from that package's own results.
The [structure guide](docs/guides/REPOSITORY_STRUCTURE.md) now
gives the question inventory to the register, a one-sentence correction the owner
approved on 27 December.
No file moved. No analysis, claim, number or question ID changed.

## 2026-12-27 — Four-gallery review and Pestal S6

[Updated S6](analysis/research/runs/pe25_standard_s6_v2/Pe25_S06.pdf) groups WT and KO libraries and labels each value on one sequential scale. The renderer checked all 48 labels and the unchanged first 17 pages. The [current index](analysis/research/runs/ravel_d_audit_v2/page_index.tsv) verifies the four books. Local Git could not resolve GitHub, so publication uses the GitHub connector with matching file trees and distinct commit IDs. Review alongside [the Divekar comparison](https://github.com/xorca0711/ravel/pull/208). Before extending the palette to older galleries, check the measurement unit, scale and preserved figure records. No external settings changed.

## 2026-12-27 — Ravel D figure standard

[Style and galleries](docs/guides/FIGURE_STANDARD.md) · [Mu](Research%20Article/gate3_2R_C1_mu_2026/FIGURES.md) · [Nabhan](Research%20Article/gate2_N2_nabhan_2026/FIGURES.md) · [Pestal](Research%20Article/gate3_2R_B2_pestal_2025/FIGURES.md) · [Divekar](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_FIGURES.md)

D is the default for new figures. The four galleries cover 78 pages with individual PDF, SVG and PNG exports. All three new display receipts verified. The [display audit](analysis/research/runs/ravel_d_audit_v1/page_index.tsv) matched all 78 pages. The first integration check caught an unbound test and Windows line-ending drift in the Divekar checkout. The audit now binds the tests and LF attributes preserve the original Git bytes. Earlier evidence and interpretations remain in place. The original Mu SEMs apply only to the 90 checked groups. For the next figure, name the unit, confirm pairing and choose the summary before rendering. Animal-level precision for technical libraries still requires sample provenance. No external settings changed.

## 2026-12-27 — Mu figure comparison

[Alternate gallery](Research%20Article/gate3_2R_C1_mu_2026/FIGURES_SEM.md) preserves the original Ravel edition. All 90 displayed group means and SEMs matched the publisher summaries. S1 and S2 show existing omission ranges separately. The navy and rose choice applies only here. Before interpreting SEM as between-animal precision, obtain preparation and donor identifiers. No external settings changed.

## 2026-12-27 — Mu transfer and promoter comparisons

[Five-phase results](Research%20Article/gate3_2R_C1_mu_2026/DIALOGUE_RESULTS.md) · [Nine publication figures](Research%20Article/gate3_2R_C1_mu_2026/FIGURES.md). The lineage difference extends to relative alveolar size. Donor contribution remained higher after secondary transfer. Only three panel promoters retained directional agreement in all three assays on library omission. Marrow comparisons depended on depth. Compressed reads exceeded local storage, so raw alignment and calibrated occupancy remain open. Next seek mouse-linked barcode annotations and post-withdrawal descendant recall before testing persistence. Source estimates and gallery receipts remain descriptive. No external settings changed.
## 2026-12-27 — WTAP and inflammatory memory

[Biological reassessment](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_MECHANISM.md) · [Primary studies and search record](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_MECHANISM_SOURCES.md)

Numerical extensions paused. The closest skin precedent is a meeting abstract on METTL3. Whether WTAP acts during the first AD flare to alter later barrier repair remains open. Next revisit the timing question when fuller skin evidence separates initial injury, recovery and recall. No new analysis, registered question or claim promotion. During review Git could not resolve github.com. The GitHub connector verified that main 16ce49e7 and integrated 8d6df869 had identical files. The earlier numerical history needs its original commit IDs preserved when Git transport returns.

## 2026-12-27 — Divekar Phase 10, skin state identity and barrier recovery

[Results](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_TEN.md) · [Source decisions](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_TEN_PLAN.md) · [Figures 22–23](analysis/research/runs/dv26_tenplates_v1/Di26_phase10.pdf)

Exploratory parts of 10A–D ran. The broader marker contrast retained the six-donor WTAP direction despite different mixtures of cells. None of nine treated specimens supported the state contrast. Immune RNA was detectable, stromal support was sensitive to marker requirements, and mouse ATAC reference frequencies depended on width. Clinical counts bound the disconnect between global improvement and documented barrier normalization. The initial skin run failed on float32 summation. Version 2 used exact counts and retained the checks.

Next seek paired human biopsies through local clearance with independently validated granular states, local inflammation, barrier tests and follow-up. WTAP-dependent memory and recurrence remain unestimated. Git transport could not resolve github.com during publication. The connector verified that merged main 16ce49e7 has the same files as integrated 8d6df869. Retry the scoped Git push after connectivity returns. No scientific promotion.

## 2026-12-27 — Divekar 8D and 9B, response to injury and local relapse

[Results and refined hypothesis](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_RECALL.md) · [Design and sources](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_RECALL_PLAN.md) · [Figures 20–21](analysis/research/runs/dv26_recallplates_v1/Di26_recall.pdf)

The 8D mouse comparison reused Naik libraries. Wtap RNA rose after wounding in both groups. The response contrast was sensitive to baseline choice despite a day 30 ATAC rank difference. The human 9B clinical comparison used 22 evaluable outcomes, with only 15 people represented in same-treatment, same-sex cubital-fossa comparisons. No ExL-linked expression matrix was verified. Direct server access had DNS failures. The GitHub comparison showed no file differences between available integration base 0e92d653 and main 2435aa29.

Next obtain authorized ExL-linked counts and cell annotations for a descriptive recurrence analysis. Test human persistence separately using paired former lesions and uninvolved sites through recovery, then a matched challenge with functional barrier measurements. No scientific promotion or independent replication.

## 2026-12-27 — Divekar Phase 9, skin differentiation and relapse

[Results and receipts](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_NINE.md) · [Source qualification](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_RELAPSE.md) · [Figures 17–19](analysis/research/runs/dv26_nineplates_v2/Di26_Phase9.pdf)

9A and 9C ran with follow-up sensitivity checks. The relative granular WTAP contrast agreed across six donors. KC5 itself showed little median change in the four with shared depth. Fixed and relative position gave different superficial FLG directions. S100A9 remained higher throughout. The spatial scale assumption and a clipped figure label stopped initial runs. Versioned corrections retained those histories.

9B recovered clinical follow-up identifiers, but the planned EGA deposit and matching expression key remain unverified. Obtain authorized sample-linked counts before estimating relapse risk. Verify independent state mapping and histological segmentation before translating RNA into cell function. Phase 8D still needs recovery, rechallenge, activity and barrier measurements.

The GitHub connector verified merged PR #204 at 2435aa29. CLI DNS failure left origin/main at 93c4bce7. Incorporated the verified PR head 0e92d653 into this local branch and used it as the integration base. No remote settings or claim grades changed.

## 2026-12-27 — Package-held questions A37–A41

Five questions from the December Nabhan 2026 and Pestal 2025 rounds are
[registered](RESEARCH_QUESTIONS.md#package-held-research-questions-a37a44) as the first
package-held entries: A37 resident fibroblast recovery, A38 proximity against lesion
position, A39 the Becn1 gastric response, A40 MARCO against TIM-4, A41 KLF4 and C/EBPβ at
shared elements. Their evidence stays in the paper package that produced it, so each keeps a
dossier and its hypothesis hash but carries no question home, literature file or
illustration. A0–A36 are unchanged, illustration requirement included. Fifteen further
candidates from the same rounds were screened out; the nearest miss was the Roberts 60 h
withdrawal question, which has no replication. Registration is not acceptance, and all five
await a measurement that does not exist yet.

## 2026-12-27 — Question index and working priorities

The owner confirmed the 4 / 17 / 16 verdicts on 27 December 2026.
The [index](RQ_Specified/README.md#working-priorities) separates four questions
for study, 17 awaiting data and 16 retired from further
analysis of the current material. The last group includes the missing
experimental comparison. A17 and A25 already have results. A6 lacks verified
donor support by state, and A11 requires patients independent of discovery.
Review these editorial priorities separately from scientific status. No
question, owner decision, grade or evidence path changed.

## 2026-12-27 — Independent review of the restructuring

The [question matrix and arithmetic checks](docs/audits/2026-12-26-repository-review/README.md#numerical-evidence)
now accompany the audit. All 45 calculations matched. Five scripts read large
files, including one that also writes its own input. The 26 files with no
downstream use found remain available. A script writing a similarly named
PDF elsewhere had been counted as a consumer.

[Pestal](Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_RESULTS.md)
now gives both RNA direction counts by reference and the changing pair counts
in the PU.1 comparison. The [p-value review](docs/audits/2026-12-27-pvalue-labels/README.md#independent-comparison-with-the-retained-results)
distinguishes checked sources from text comparisons. All 342 claim records
retain their prior status. The 26 whitespace warnings came from stored CRLF
in three files. Local attributes preserve their bytes.

Next, review the corrections against main before integration. Questions and
session assistance remain separate review items. No source analysis, claim
decision or GitHub setting changed. The outstanding private series and
unavailable intervals remain unresolved.

## 2026-12-27 — Numerical guidance and session checks

The [session guide](docs/governance/CODEX_SESSION_ASSISTANCE.md#numerical-guidance-and-automatic-validation)
documents the measurement guidance and bounded Stop check. Validation adds
an advisory message. Only a changed research document can trigger the existing
synthesis reminder. A slow checkout still requires the full validator outside
the hook. On Windows the first Stop timed out after 14.2 seconds and the next
unchanged turn took 1.9 seconds. Full validation passed separately, as did all
30 session tests. Review the skill and hook before integration. No research
contract, claim, validator or hook configuration changed.

## 2026-12-26 — Documentation and evidence review

[Audit and scope](docs/audits/2026-12-26-repository-review/README.md) · [Source register](docs/DATASETS.md#article-source-updates) · [Numerical checks](docs/methods/NUMERICAL_REVIEW.md) · [Reading checkout](REPRODUCIBILITY.md#documentation-only-checkout)

The article inventory and topic map cover 38 studies alongside the 37 question homes.
A2 now links the interpretation correction directly. A22 identifies the excluded
wells. A33–A35 identify the normalization used in the Wang omission checks.
Restoration and file checks preserved the original evidence. A Windows path
comparison caused five session test failures. The test now compares the resolved
path and all 25 session tests pass. Windows line-ending conversion also
caused archive verification failures. Explicit LF rules cover 180 paths whose
stored bytes match their hashes. The rules leave the scientific files unchanged.

Next, independently review the source dispositions, numerical qualifications and
historical cross-references against main before integration. Ten links in frozen
records retain their old paths. Four older GEO series returned private access
notices. No research execution, claim grade or remote setting changed.

**Corrections, 27 December 2026.** The [audit](docs/audits/2026-12-26-repository-review/README.md)
now separates files that another run needs from files bound only to their own
record, and includes a script for its reference and storage figures. The Pestal
pages point from the original distal difference to the Phase 5 follow-up.

Decided by the owner: question folders and large outputs stay where they are.
Still open: the question labels, the reasoning-skill section and the Stop hook.
P-values on results pages linked from the README, and in the study reports those
pages link to, now say whether they are nominal or adjusted. The
[record](docs/audits/2026-12-27-pvalue-labels/README.md) lists the hash-bound reports
that could not be edited. Intervals for effects that lack them remain open. The numerical review tables were missing at this checkpoint.

## 2026-12-26 — WTAP across skin cohorts

[Phase 8A–C and earlier work merged in PR #203](https://github.com/xorca0711/ravel/pull/203) · [Follow-up comparison and execution records](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_TAN.md) · [Figure 16](analysis/research/runs/dv26_tanplot_v1/Di26_F16.pdf)

Reusing Tan’s whole-skin data, WTAP RNA was higher in lesions in 22/27 donors after visit matching. In the Phase 8A atlas, cell weighting reversed the sign for detection frequency while RNA abundance stayed lower. GSE147424 library labels lack a verified donor key. After an archive delay, all nine relevant libraries were recovered and checked individually. The cross-cohort explanation remains incomplete.

Next compare KC4 and KC5 in donors eligible for both, checking depth and donor sensitivity. Verify site histories, patient links, expression and follow-up in the proposed relapse study before analysis. Phase 8D still lacks a matched challenge after recovery and a barrier endpoint. No remote settings or claim grades changed.

## 2026-12-26 — Divekar skin extension, Phases 8A–C

[Results and execution records](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_SKIN.md) · [Skin report](analysis/research/runs/dv26_adplates_v1/Divekar_skin.pdf) · [15 figures](analysis/research/runs/dv26_adplates_v1/Divekar_figures.pdf)

All three comparisons ran. WTAP RNA fell in lesional keratinocytes in 8/10 donors, even as S100A9 and SERPINB3 generally rose. Shared states retained most cells but lost much of the FLG signal. Six spatial pairs and 12 repeat-visit participants offered weak support for WTAP tracking regional inflammation or clinical changes. Two contradictory visits and one missing severity score were excluded. Tan et al. used the same longitudinal source.

The next source requirement for 8D is documented healing, matched rechallenge and barrier function with evidence of local WTAP activity. None of the qualified cohorts supports that estimate. No remote settings or claim grades changed.

## Earlier project records

The entries below retain the original findings, decisions and open work at each
checkpoint. For later amendments, see the [question findings](RQ_Specified/README.md#current-questions)
and [article inventory](Research%20Article/README.md#studies-with-ravel-analyses).

<details>
<summary>December 2026 · Divekar, Pestal, Nabhan and NK-cell studies</summary>

## 2026-12-26 — Divekar chromatin and skin follow-up

[Phase review](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_FOLLOWUP.md) · [Eleven figures](analysis/research/runs/dv26_publication_v1/Divekar_figures.pdf) · [Integrated report](analysis/research/runs/dv26_publication_v1/Divekar_integrated_report.pdf) · [Source audit](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_AUDIT.md)

Phases 6 and 7 ran in parallel. H3K27ac changes accompanied accessibility changes across remethylating LTR5_Hs intervals. The cross-study RNA ranking transferred weakly. Seven intervals rose in both lines with sparse methylation coverage. All eleven figures now use the minimal article format.

Phase 8 is a metadata assessment. The first spatial check stopped at missing AD_4_NL. The amended audit verified all 19 available archives and retained six complete processed pairs. Next qualify the remaining GSE204762 single-cell files, then compare donor-matched lesional and nonlesional compartments under a new contract. No qualified source connects prior-site recovery with rechallenge and epithelial WTAP activity. Local analysis only. No claim grades, permissions or remote settings changed.

## 2026-12-25 — Divekar dialogue extension

The [seven questions and results](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_RESULTS.md) now have a [archived print report](analysis/research/runs/dv26_gallery_v2/Divekar_extension_report.pdf) and [execution ledger](Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_EVIDENCE.md). The LTR5_Hs response recurred across expanded-potential groups. Tighter host matching attenuated the association. Normal capacitation showed heterogeneous methylation and accessibility changes. Skin studies separated acute, treatment and cell-source evidence. Nine receipts verified, including both print editions. Governance, arithmetic and unit checks passed with one skipped test. No claim grades or external settings changed.

Direct H9 reanalysis still needs a public release and key for PRJNA1477060. Phase 4 ended at source qualification because Fig. 1 lacks matched donor profiles. Reopen the direct memory comparisons only with a documented challenge and matched pre-stimulus measurements. No current evidence establishes WTAP-mediated inflammatory memory.

## 2026-12-26 — Pestal Phases 5–8

[Eight questions and twelve figures](Research%20Article/gate3_2R_B2_pestal_2025/README.md) · [Estimates, amendments and receipts](Research%20Article/gate3_2R_B2_pestal_2025/EXTENSION_RESULTS.md). Accessibility matching attenuated distal PU.1 overlap, with a reversal in 35 Tang pairs and +2.94 points in 136 Lavin pairs. Injury references gave mixed origin differences. *Marco* diverged between genetic and pharmacological comparisons. Three selected adult decreases were present at E18 after Cebpb loss. Five receipts verified, including the post hoc ATAC check. Phase 7 v1 stopped on missing probe IDs and Phase 8 v1 on scaffold annotations. Both v2 runs retain the failures. The first CI checkout lacked two derived tables because their names matched raw-data ignore rules. Both tables are now explicitly tracked at their recorded hashes.

**Wording correction, 27 December 2026.** "Attenuated" is too strong for these
pairs. The distal PU.1 excess has not been shown to survive accessibility
matching, and these two strictest sets are too small to show how much of it
accessibility explains. The [wider matched set](Research%20Article/gate3_2R_B2_pestal_2025/EXTENSION_RESULTS.md)
of 1,072 Lavin pairs gave +4.29 points. The entry above is kept as written.

Next obtain stage-matched Klf4 loss before ordering lung factors and direct mature-cell uptake before inferring clearance. Recipient pairing and cell fate remain unverified. No claim grade or external settings changed.

## 2026-12-26 — Pestal question development and source review

The [Pestal guide](Research%20Article/gate3_2R_B2_pestal_2025/README.md) now traces eight questions through six measured figures and four proposed models. The [extension review](Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_EXTENSIONS.md) identifies resting ATAC and early versus recovery AM cohorts as the most direct challenges to the current interpretation. Next qualify reciprocal mm10–mm9 placement of existing pairs before an accessibility comparison. The early lung gates differ by Siglec-F and recipient pairing needs confirmation. No new biological estimates, claim changes or external configuration changes.

## 2026-12-25 — Pestal and Roberts follow-up

[Four exploratory comparisons and six figures](Research%20Article/gate3_2R_B2_pestal_2025/README.md) connect the eight questions to clearance genes, individual lung libraries, PU.1 occupancy and C/EBPβ loss. [Results and checks](Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_SOURCES.md) retain the initial empty origin join, the failed rank check and the correction to 11,121 complete effect pairs. All final numerical checks passed. No grade or portfolio decision changed. The next biological evidence needed for Q6 is origin and deletion status within residual AMs and the functional consequence of altering KLF2 in that setting. No external compute configuration changed.

## 2026-12-24 — Pestal discussion questions

The [eight-question feasibility review](Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_FEASIBILITY.md) maps existing transfer, binding and lung results to possible extensions. No analyses or grades changed. The next local step is a descriptive contract comparing seven clearance and inflammatory-response genes across the corrected Roberts withdrawal tables and Pestal acquisition and overexpression contrasts. The lung follow-up requires restoring four H5 files and the matching transcript map. External comparison cohorts still need sample qualification.

## 2026-12-23 — Nabhan article guide

The [Nabhan 2026 README](Research%20Article/gate2_N2_nabhan_2026/README.md) now connects the eight reading questions to the seven exploratory phases, summarizes the biological comparisons and links Figures 1–19 and S1–S3. Figures 12, 16, 17 and 19 appear inline. This documentation update preserves the existing analyses, claim grades and source limitations. The next evidence needed for the budding question is AT1 and AT2 staining linked to bud and lumen boundaries within the same organoid.

## 2026-12-23 — Nabhan Phases 5–7

- Completed [Q6 chromatin, Q7 recovery and Q1 comparator analyses](Research%20Article/gate2_N2_nabhan_2026/reports/PHASE57_RESULTS.md) locally and added [Figures 16–19](Research%20Article/gate2_N2_nabhan_2026/FIGURES.md#figure-16-chromatin-near-slc34a2-and-matched-gene-expression). The selective *Slc34a2* shift was small. Epithelial and stromal recovery diverged. *Becn1* had a larger gastric response than the other selected autophagy targets.
- The first time-course exclusion rule left too few epithelial cells. Preserved v1 and recorded v2 with competing lineage scores after exposure. Six checks covered 583 values. Research gate and targeted tests passed. No cloud settings changed.
- Next evidence needed before mechanistic interpretation includes a validated AT2 phosphate readout, genotype-resolved spatial neighbors and comparable editing evidence for the autophagy targets. Secondary human sources were screened only. No independent human replication or claim decision.

## 2026-12-22 — Nabhan Phases 3 and 4

[Results and decision limits](Research%20Article/gate2_N2_nabhan_2026/reports/PHASE34_RESULTS.md) · [Figures 13–15](Research%20Article/gate2_N2_nabhan_2026/FIGURES.md#figure-13-epithelial-transition-scores-and-fibroblast-rna) · [PDF](analysis/research/runs/nb3_gallery34_v1/Nb3_phase3_4.pdf)

Q4 used 259 technical pairs. The CTHRC1 difference fell from +0.176 to +0.043 log₂ units under joint morphology matching. *Becn1* and *Nkx2-1* lacked matched support. In Q7, 16 of 20 ILD donors showed lower AT2 surfactant RNA near CTHRC1-positive fibroblasts. The median was −0.080 for within-field thirds and −0.004 with a fixed 60 µm split. These observations leave the direction of any niche interaction open. The mouse comparison needs reconciled treatment, timing, animal and region keys for GSE307128. Q8 needs linked bud and lumen masks and regional staining.

The initial spatial key writer failed before its first table. The failed receipt remains in the execution worktree. The versioned correction and successful runs are registered. All 36 numerical readbacks passed, and the three PDF pages passed text color, overlap and visual checks. The local suites ran 185 analysis tests with one skip and 25 hook tests. Source, claim and archive checks passed. The clean scientific snapshot c7f3f165 passed the research gate against origin/main at a14b4c13. Repository validation passed. No claim grade changed.

## 2026-12-22 — Nabhan Phases 1 and 2

[Results by question](Research%20Article/gate2_N2_nabhan_2026/reports/DIALOGUE_RESULTS.md) · [Figures 10–12](Research%20Article/gate2_N2_nabhan_2026/FIGURES.md#figure-10-interferon-and-transition-markers-in-human-at2-cells) · [Three-page PDF](analysis/research/runs/nb3_gallery_v4/Nb3_phase1_2.pdf)

Nb3-D1 and D2 are exploratory. Human IFN and transition RNA covaried weakly and depended on IFITM3. Neither human AT2 series detected SPRR1A in analysed cells. Day-42 mouse conclusions depended on RNA aggregation. Gastric-marker induction with *Becn1* targeting diverged from the broader *Nkx2-1* pattern. *Slc34a2* showed a partial AT2-linked decrease. No phase 3 or 4 execution, personal outreach, claim promotion or change to earlier evidence.

The stopped keys v1 attempt exposed an underscore versus hyphen in GSM3489196. The amendment and mouse supplement resolved the source keys. Removing two reporter features reconciled all annotated mouse totals. Independent numerical checks agreed. Gallery v4 restores the shared data palette, keeps the black serif typography and preserves the numerical summaries of v1 through v3. All pages passed visual and PDF text-boundary review. Next scientific step, if pursued, is the separate Phase 3 within-plate growth-overlap audit. The human S5 discrepancy and GSE307128 treatment map remain unresolved. No remote settings changed.

The clean LF results checkout passed research governance against origin/main at a14b4c13 and 22,771 repository checks. The initial 10 registered run receipts verified, as did the 66 output hashes. The v4 render receipt and its 12 outputs also verified. The palette update passed 22,775 repository checks, PDF text and overlap inspection, editable SVG checks and byte comparison of both numerical tables. The analysis suite ran 185 tests with one skip. All 25 hook tests passed, along with the Python source, claim and archive checks. An earlier check of the live execution worktree saw new files before registration and the retained failed inventory receipt. That attempt stays in the execution worktree. The results branch includes the versioned correction and successful evidence. No original archive bytes were changed.

## 2026-12-22 — Proposed Nabhan epithelial and niche comparisons

The [Nb3 plan](Research%20Article/gate2_N2_nabhan_2026/DIALOGUE_ANALYSIS_PLAN.md) maps eight questions to prior results and public data. The [source review](Research%20Article/gate2_N2_nabhan_2026/reports/DIALOGUE_LITERATURE.md) connects an existing Reyfman cell annotation export to the Fig. S6 source. First qualify the subject, library and barcode join under a metadata contract. Keep the failed A13 triad screen, S5 discrepancy and unresolved mouse spatial treatment map intact. No new biological analysis, claim change or RQ registration.

The 62 local links in the two proposal documents resolved. Repository unit, claim and listed archive checks passed, with a short temporary path for hook tests. On this Windows checkout the full governance and repository checks reported historical byte, migration and link errors. All 40 flagged migration destinations matched the frozen hashes after CRLF normalization. The 10 broken historical links resolve through the migration map against Git blobs. Neither full local check passed. Base CI passed at `a14b4c13`. Validate the proposed changes in an LF checkout before integration. No migration or frozen artifact was edited.

## 2026-12-01 — Direct NK accessibility during acute receptor stimulation

The [Jo paper README](Research%20Article/gate3_2R_R1_jo_2026/README.md#figures-and-supporting-documentation) now previews the six-panel donor-resolved ATAC figure and links the image to the full gallery.

The [NK gallery](Research%20Article/gate3_2R_R1_jo_2026/FIGURES.md) now brings the earlier RNA and methylation figures together with two fragment-based ATAC panels. In the Rückert comparison, both donors had increased insertion density in all six *PDCD1* windows in IL-15 alone, and one of six with added IL-12/18. The source contains 12-hour measurements. The test does not link those windows to later recovery. The five numerical TSVs matched across local and cloud runs. The independent cloud readback agreed on all 144 counts, 72 paired differences and 26 motif matches. The donor-resolved 150-bp display preserves the 50-bp source counts and shows how many bins were empty at either resolution. A donor- and condition-keyed withdrawal series would allow the persistence comparison. [Measured results and limitations](Research%20Article/ungated_merino_2019/ATAC_RESULTS.md) · [Jo calcium feedback and interventions](Research%20Article/gate3_2R_R1_jo_2026/README.md#published-findings)

## 2026-12-01 — NK-cell response during stimulation and after withdrawal

The [literature and public-data scan](Research%20Article/gate3_2R_R1_jo_2026/LITERATURE_CONTEXT.md) identified 18 shared methylation probes in the Schlums NK-subset matrix and a human *ITPKB* row in five paired day-10 Myers donor cultures. The [completed Schlums comparison](Research%20Article/ungated_merino_2019/SCHLUMS_COMPARISON.md) matched the Merino direction at all six *PDCD1*, five of eight *LAG3* and two of four *TIGIT* sites. Every site retained its direction when each Schlums donor was omitted. Local and cloud tables matched byte for byte. The Myers RNA comparison remains prospective. Post-withdrawal chromatin linked to killing during ITPKB inhibition remains unmeasured in these sources.

The [Jo phase plan](Research%20Article/gate3_2R_R1_jo_2026/ANALYSIS_PHASES.md) and [Merino package](Research%20Article/ungated_merino_2019/README.md) now include the cloud measurements and figures from the existing NK session. At 22 hours, mouse *Itpkb* averaged 69.793 TPM higher with ionomycin. At day seven, human *PDCD1* and *TIGIT* promoter summaries were lower by 3.745 and 4.545 methylation percentage points in seven anti-NKG2C/isotype donor pairs. The *LAG3* shift was smaller and every promoter contained opposing CpG directions. Independent source reads reproduced the Jo arm means and all three complete-CpG Merino summaries. [Jo values and receipt](Research%20Article/gate3_2R_R1_jo_2026/IONOMYCIN_RESULTS.md) · [Merino values, background and readback](Research%20Article/ungated_merino_2019/PROMOTER_RESULTS.md)

The [15-library source audit](analysis/research/runs/jo26_public_source_labels_v1/sample_keys.tsv) and the original [cloud crosswalk](analysis/research/runs/jo26_geo_join_v1/sample_join.tsv) are retained. Jo’s separate 48-hour RNA comparison requires an authoritative treatment manifest, and its human lysis comparison requires numeric arm-linked donor measurements. [Schmid](Research%20Article/ungated_schmid_2026/README.md) owns the time-matched withdrawal question. Day-17 donor-keyed measurements would reopen the corresponding functional or accessibility comparison. No linked experiment yet tests whether retained chromatin predicts recovery of killing under ITPKB inhibition.

The integrated cloud revision is `dcd8b608`. The three measured figures are inline in the owning paper READMEs. All five NK contracts passed input preflight and all five receipts verified in the Windows worktree after pinning LF line endings on their scripts and contracts. The cloud EPIC B4 annotation and the public GEO annotation independently gave the same complete-target-probe summaries.

The local Windows checkout reported historical archive-link and Git lookup failures. Forty migration destinations differed only in working-tree line endings. The NK file-format rules live under the paper and run directories to preserve the original root attributes referenced by historical Weft receipts. [Integration and clean-checkout CI](https://github.com/xorca0711/ravel/pull/197/checks)

</details>

<details>
<summary>13–29 November · Second-round papers and inflammatory memory</summary>

## 2026-11-29 — Four second-round paper packages integrated

The Nuñez, Divekar, Mann and Ma READMEs now use the five sections in the [article package structure](Research%20Article/README.md#article-package-structure), matching all 31 other individual-paper READMEs. The published diagrams use concept branches and a biological implication, as in [Nagaraja](Research%20Article/gate4M_02_nagaraja_2026/README.md#published-findings) and [Cardoso–Lee](Research%20Article/gate2_05_cardoso_2026/README.md#published-findings). Each figures section displays a measured result with links to its values, script and receipt.

[PR #194](https://github.com/xorca0711/ravel/pull/194) integrated the packages with 22 receipts, 67 recorded outputs and 19 inline gallery figures. The [Divekar correction](Research%20Article/gate3_2R_N2_divekar_2026/RESULTS.md) and [Ma source-table audit](Research%20Article/gate3_2R_M2_ma_2025/EVIDENCE.md#local-integration-check) document the earlier integration fixes.

## 2026-11-29 — Nuñez and Mann second-round pipelines

All four frozen source contracts ran sequentially and verified. Each paper README links its assay-specific source table and execution receipt.

The [S1 code and input specification](docs/handoffs/2026-11-29-nunez-mann/S1_INPUTS.md) implement each paper’s first biological comparison. Four registered drafts preserve the measurement, units and required sources to qualify before a biological execution.

The independent [cloud replay and source qualification](docs/handoffs/2026-11-29-nunez-mann/README.md#cloud-verification-and-next-available-measurements) matched all four original inventories, verified all receipts and passed the four draft preflights and five synthetic regression tests. Each paper has a documented next input or assay-specific hold.

The owner completed the four readings. Each [paper pipeline](docs/handoffs/2026-11-29-nunez-mann/README.md) now specifies its primary biological comparison, source and unit requirements, alternative explanations, inline figure deliverables and literature context. Public source inventories distinguish Nuñez RNA from long-term flow, Divekar screens from the unresolved public EM-seq listing, Mann protein evidence from human RNA references, and Ma chromatin pools from bulk or single-cell RNA. Numerical replay depends on qualifying the measurements for each comparison.

## 2026-11-26 — Inline galleries for the four second-round papers

The [four paper galleries](Research%20Article/README.md#gate-3-second-round) display 16 figures inline, including full-page previews of Mu’s four original PDFs. Each paper README now opens with the biological question and its implications. [Mu](Research%20Article/gate3_2R_C1_mu_2026/README.md) asks whether aging blood formation can carry inflammatory effects to distant tissues.

The [Pestal gallery](Research%20Article/gate3_2R_B2_pestal_2025/FIGURES.md) replaces two featured composites with plots calculated from 13 deposited Kallisto RNA libraries. All 129 plotted values were checked against the deposited estimated counts. Deficient donor cells recovered after cavity transfer acquired some markers, including *Timd4*, with lower day-7 *Timd4* values than WT. Resident abundance and donor representation remain published flow observations pending animal-level events or counts. [Results and count matrices](Research%20Article/gate3_2R_B2_pestal_2025/RESULTS.md)

## 2026-11-26 — Barton and Chen second-round packages

The [four paper packages](Research%20Article/README.md#gate-3-second-round) bring together the completed comparisons, original figures, measured source tables and generating scripts. The four study heads contain 29 verified successful run receipts. The compilation check now reproduces Song’s archived v1 syntax error and verifies the six failure records by hash. It compiles the v2 script used for the completed runs alongside the other repository sources. [PR #192](https://github.com/xorca0711/ravel/pull/192) contains the packages for review.

## 2026-11-21 — DuPage extension and fifth inflammatory-memory reading

[Navarro Negredo](Research%20Article/gate3_12_navarro_negredo_2026/README.md) is Gate 3-12 in the DuPage branch, with its Saxton IL-10 cross-reference. [Arozamena](Research%20Article/gate4M_05_arozamena_2026/README.md) is Gate 4M-05, awaiting the owner’s full read. The [article roadmap](Research%20Article/README.md) separates that reading status from the existing deposited-data analyses. The former Damani–Yokota folder was removed after [archiving its two navigation notes](docs/migrations/2026-11-21-gate4m/README.md).

## 2026-11-21 — Gate 4M paper consolidation and roadmap review

[PR #189](https://github.com/xorca0711/ravel/pull/189) updates the [article index](Research%20Article/README.md), consolidates the Nagaraja stage records and gallery under [4M-02](Research%20Article/gate4M_02_nagaraja_2026/README.md), and moves the Damani–Yokota package to [4M-04](Research%20Article/gate4M_04_damani_yokota_2026/README.md). The [migration record](docs/migrations/2026-11-21-gate4m/README.md) accounts for both inventories. Owner review of the hash-verified second move is pending.

## 2026-11-21 — Nagaraja Gate 4M paper package

The [paper overview](Research%20Article/gate4M_02_nagaraja_2026/README.md) and [14-figure gallery](Research%20Article/gate4M_02_nagaraja_2026/FIGURES.md) bring the paper reproduction, 63-locus binding comparison and independent colon-array result into the Gate 4M reading sequence. The chr13 flanking CpG is a candidate marker of prior colitis. Its role in accessibility, paired TF occupancy and adenoma growth remains open. The [stage index](Research%20Article/gate4M_02_nagaraja_2026/ANALYSIS_RECORDS.md) links the separate assay records. The package is ready for PR review.

## 2026-11-21 — Eight saline-only CpG markers, technical closeout

Technical review covered all eight probes in five fragments, the mouse-level data and all omission ranges at `5d9a42e`. Among six same-direction estimates, only the chr13 flanking CpG cg31603876_BC21 kept a shared loss after every mouse omission; the smallest epithelial loss was 0.36 percentage points. All five joint gains changed sign under an epithelial mouse omission. Day-14 isolated epithelium and day-23 whole colon came from separate cohorts and DSS regimens. [Technical closeout](Research%20Article/gate4M_02_nagaraja_2026/jun_foxp1/saline_markers/NUMERICAL_RESULTS.md#technical-closeout) · [Reviewed figure PDF](analysis/research/runs/ng26_saline_marker_figure_v1/saline_markers.pdf) · [Full numerical comparison](analysis/research/runs/ng26_saline_markers_v1/site_comparison.tsv). Local work is complete at marker-screen scope. Biological target acceptance remains undecided.

## 2026-11-21 — Eight saline-only CpG markers, Step 1

The [specimen checkpoint](Research%20Article/gate4M_02_nagaraja_2026/jun_foxp1/saline_markers/CHECKPOINT.md) confirms 3 + 3 saline mice in GSE283386 (day-14 isolated epithelium) and 3 + 3 Nagaraja vehicle mice (day-23 recovered whole-colon sections). All eight flanking sites have their original same-strand native specimen values and external availability. The [prospective comparison](Research%20Article/gate4M_02_nagaraja_2026/jun_foxp1/saline_markers/DESIGN.md) fixes within-study percentage-point differences, exact ties, baseline ranges and individual mouse omissions. Await owner review before calculating any external effect.

## 2026-11-21 — Nagaraja JUN–FOXP1 external qualification and local closeout

Following owner review of Stage 3 at `61397c1`, the final [qualification](Research%20Article/gate4M_02_nagaraja_2026/jun_foxp1/external/QUALIFICATION.md) found all four barcode-matched SELEX starting libraries in PRJEB20112. The native 12-base motif had 0–2 reads per library; the shorter CpG–AP1 context had 25–116. The independent colon array measures eight exact flanking dyads, with three usable mice per arm and zero scored-motif probes. Both candidates support limited comparisons. Neither tests late methylation-dependent co-binding. The package is ready for final owner review. No external effect estimates were run.

## 2026-11-21 — Nagaraja JUN–FOXP1 Stage 3 association

The owner reviewed Stage 2 at `d1e3735`. Both Stage 3 comparisons froze at `324cb87`. The primary 63-locus day-102 binding–ATAC partial rank correlation was −0.015; day 50 was −0.370 (paired fold −0.121). Whole-amplicon binding–methylation coefficients differed between P4 organoids (+0.133) and tissue vehicle (−0.248). Day-102 tissue methylation and ATAC differences had little alignment (−0.007). The separate figure-only correction restores the lower legends from saved results. [Results, figures and sensitivity tables](Research%20Article/gate4M_02_nagaraja_2026/jun_foxp1/stage3/RESULTS.md). Next decision is owner review before external qualification of the isolated-factor libraries or colon array. No external measurements or matched individuals entered Stage 3.

## 2026-11-21 — Nagaraja JUN–FOXP1 Stage 2 measurements

Stage 1 at `e995c8f` completed receipt, repository and base-aware validation and received owner review. Stage 2 froze the contrasts and later association checks at `8c83d4e`. All 63 paired raw footprints increased. The AP1 + Fox class had the larger median absolute increment and the AP1-only class had the larger median ratio. Native ATAC and methylation differences had both signs. Day 79 supplies two individual recovered mice, and only one scored motif has a CpG. Next decision is owner review of the [per-locus measurements and figure](Research%20Article/gate4M_02_nagaraja_2026/jun_foxp1/stage2/MEASUREMENTS.md) before any [frozen cross-locus association](Research%20Article/gate4M_02_nagaraja_2026/jun_foxp1/stage2/DESIGN.md). No external candidates assessed.

## 2026-11-21 — Nagaraja JUN–FOXP1 Stage 1 qualification

The [eligibility ledger](Research%20Article/gate4M_02_nagaraja_2026/jun_foxp1/stage1/ELIGIBILITY.md) matches all 63 binding loci, qualifies all 18 methylation tracks and reads both native ATAC exports in full. Regional methylation qualifies across the panel and one scored motif contains a CpG. Native epithelial comparisons qualify at days 50 (2 recovered/2 controls) and 102 (4/2). Day 79 has two resolved recovered donors and conflicting control accessions across the two technical pools and their shared map. Next decision is owner review of the runnable contrasts. Association work, external candidates and publication remain outside Stage 1.

## 2026-11-20 — Nagaraja JUN–FOXP1 and methylation source review

The [follow-up scan](Research%20Article/gate4M_02_nagaraja_2026/post_s5/JUN_FOXP1_DEPOSIT_SCAN.md) identifies methylated/control binding data for each isolated factor and the FOS-free protein-pair comparison at 63 known intervals. An independent colonic methylation array covers five amplicons and zero scored motifs. Next, qualify native CpG and late-ATAC coverage at the exact 63 intervals before estimating an association. Direct late colonic occupancy and direction of dependence remain unresolved.

## 2026-11-20 — Nagaraja S6 final local synthesis

The [S6 synthesis](Research%20Article/gate4M_02_nagaraja_2026/SYNTHESIS.md) closes Ng26-P01 from the existing receipts after owner review of the pre-S6 checkpoint at `3b7f008`. It distinguishes mouse FOS counts, released ATAC and RNA fits, clone-score replays, donor-line attenuation, locus-dependent methylation and early adenoma burden. The [ten-figure gallery](Research%20Article/gate4M_02_nagaraja_2026/FIGURES.md) links figures to source tables. Original per-mouse ATAC threshold fractions, independent organoid state labels, a maintenance-to-lesion lineage link and a matched external intestinal comparison remain unavailable. [Stage decisions and evidence needed](Research%20Article/gate4M_02_nagaraja_2026/ANALYSIS_PLAN.md)

## 2026-11-20 — Nagaraja post-S5 checkpoint for owner review

Fos was the only one of 50 tested reporters that met both published thresholds. Its clone variance deficit fell from +.294 in Table 4 to +.081 in the exclusive within-line comparison. Direction persisted in 6/6 donor omissions, 58/64 half-clone draws and 64/64 three-quarter draws. No full-panel conditional discovery remained. The [checkpoint](Research%20Article/gate4M_02_nagaraja_2026/post_s5/RESULTS.md), [maintenance assessment](Research%20Article/gate4M_02_nagaraja_2026/post_s5/MAINTENANCE.md) and [receipt](analysis/research/runs/ng26_post_s5_v1/receipt.json) retain every tested and held family. S6 awaits owner review. Carrier identity, independent cell-state adjustment and linkage to individual tumours remain unresolved.

## 2026-11-20 — Nagaraja S5 donor-line conditional shuffle

On 3,572 exclusive cells in 121 clones, the [S5 analysis](Research%20Article/gate4M_02_nagaraja_2026/s5/RESULTS.md) gives observed-minus-null Fos variances of −.2182 globally, −.0846 within donor line and −.0863 within line plus Hnf4g bands. All line omissions preserved a negative estimate. The within-line result falls inside its empirical null. RNA-pool evidence supports partial cell matching but supplies no linked independent differentiation labels. The [S5 receipt](analysis/research/runs/ng26_s5_v1/receipt.json) preserves the opportunity counts, size and line sensitivities, and figure. S5 stops for owner review before the separate prospective checkpoint.

## 2026-11-20 — Nagaraja S4 adenoma burden and P20

The [S4 checkpoint](Research%20Article/gate4M_02_nagaraja_2026/s4/RESULTS.md) joins all nine gross mouse records. Recovered minus control was −0.6 gross lesions per mouse and +27.38 points in the fraction over 1 mm. In 17 separate microscopic mice, the tumour area fraction increased by .303 points. Both Fig. 4e medians and the two plotted Fig. 4j high-P20 fractions reproduce. ED9h lacks assessed area per mouse, Fig. 4l lacks lesion-to-mouse keys and the spatial series has one section per history. [S4 receipt](analysis/research/runs/ng26_s4_v1/receipt.json) · [Figures](Research%20Article/gate4M_02_nagaraja_2026/FIGURES.md#s4--adenoma-burden-and-spatial-p20). S3 source bytes were registered under a [separate archive receipt](analysis/research/runs/ng26_s3_sources_v1/receipt.json) and passed integration validation. Stopped at S4 for owner review.

## 2026-11-20 — Nagaraja S3 drug, binding and methylation readback

The [S3 checkpoint](Research%20Article/gate4M_02_nagaraja_2026/s3/RESULTS.md) separates the 24-hour EdU and 20-day washout diameter readouts, reproduces the 63-locus named-protein Table 6 summaries and reports methylation in six organoid and twelve whole-colon libraries. Recovered inhibitor minus control vehicle was −14.33 points at *Dcaf5* and −1.72 at *Rbm27*. The exact ED6d target/background sets, Fig. 2o joint input, EdU test specification and organoid/well nesting remain unresolved. [S3 receipt](analysis/research/runs/ng26_s3_v1/receipt.json) · [Tissue amendment receipt](analysis/research/runs/ng26_s3_ed6_v1/receipt.json). Integrated the current paper index and stopped for S3 owner review.

## 2026-11-20 — Nagaraja S2 organoid clone replay

The [S2 checkpoint](Research%20Article/gate4M_02_nagaraja_2026/s2/RESULTS.md) reproduces all 295 defined observed variances in Table 4. With unambiguous cells only, the adjusted P for Fos shifts from .0025 to .300. The colitis-minus-control mouse-line contrast stays positive after every donor omission, with overlap in two of nine cross-history comparisons. The published Fig. 2i draws 74 control and 49 colitis points, agreeing with the five-cell cutoff and reported high fractions. Its P = .038 remains unresolved. Fig. 2j remains an author fit. [Figures and source values](Research%20Article/gate4M_02_nagaraja_2026/FIGURES.md#s2--organoid-clones-and-the-six-mouse-lines) · [Replay receipt](analysis/research/runs/ng26_s2_v1/receipt.json) · [Point-audit receipt](analysis/research/runs/ng26_s2_fig2i_audit_v1/receipt.json). Stopped at S2 for owner review.

## 2026-11-19 — Nagaraja S1 recovery readback

The [S1 figure and results](Research%20Article/gate4M_02_nagaraja_2026/s1/RESULTS.md) give a mouse-weighted early-recovery FOS/CD44 difference of +16.42 percentage points (three mice per group), nine author-summary Fos motif deltas, and the released RNA injury-gene union. Of 260 injury-up genes, 19 still met the up threshold at recovery; 141 lacked adjusted P values and 15 were absent. The published 246-gene set, exact Fig. 1i fraction and extended chromatin curve remain unresolved. The [current figure](Research%20Article/gate4M_02_nagaraja_2026/FIGURES.md) uses a separately verified rendering with stage colors, a continuous motif scale and black text. Both [S0 source qualification](Research%20Article/gate4M_02_nagaraja_2026/s0/CHECKPOINT.md) and S1 are locally preserved. Await review before the proposed S2 organoid clone-dispersion replay.

## 2026-11-19 — Paper folders and published findings

The [Gate 4M sequence](Research%20Article/README.md#gate-4-topic-centered-reading) now has three paper folders, starting with Naik, followed by Nagaraja and Cowley. The [ungated Damani–Yokota package](Research%20Article/gate4M_04_damani_yokota_2026/README.md) contains both article-local questions and the evidence formerly filed under Gate 2. Across the two physical moves, 242 tracked files were relocated and 217 historical references received exact SHA-256 mappings. One Naik script used explicitly attributed CRLF checkout bytes in its frozen contract. The migration test checks the originating Git attributes as well as the destination hash.

All 27 paper entries now open with a source-linked diagram distinguishing the study design, observed biological relationships and key implication. The Nagaraja and Cowley entries identify published materials and the existing shared-source comparison. Repository validation passed 20,833 checks, all 217 staged archive hashes matched, and the base-aware research gate passed against `9323967`. The next integration step is owner review of the path migration and its checkout-byte validation.

## 2026-11-19 — Article package structure and Gate 4 thematic reading

Reorganized the [current paper packages](Research%20Article/README.md#article-package-structure) around published scientific diagrams, Ravel results, study methods, interpretation, and a common index of source data, code, results and figures. The folder-wide review covered 666 tracked Markdown files and revised headings or terminology in 206 supporting documents. All 25 overview diagrams, package-resource links and 1,561 pre-existing heading or anchor targets in the revised Markdown passed the structural check. Repository validation passed 20,815 checks. Historical analysis locations remain available. [Gate 4M](Research%20Article/README.md#gate-4-topic-centered-reading) starts topic-centered reading with the selected papers by Nagaraja, Naik and Cowley. Naik's original package also contains the existing comparison based on Cowley's distal-region classes. Topic selection does not change study completion or scientific evidence grades.

## 2026-11-19 — Study findings at the start of each article README

Revised the 25 current paper entries in the [article index](Research%20Article/README.md). Each opening pairs a published finding and figure or source passage with a measured Ravel result and its biological limit. [Cardoso](Research%20Article/gate2_05_cardoso_2026/README.md) leads with the spatial cascade, [Murthy](Research%20Article/ungated_murthy_2022/README.md) with two possible epithelial fates, and [Peng](Research%20Article/ungated_peng_2026_spatial_omics/README.md) with the difference between cell neighborhoods and adjacent tissue spots. The Damani–Yokota opening is in its current ungated entry. All numerical results come from existing reports.

Checked all 25 opening-to-paper references and local result links. Repository validation, the provenance check against main, the evidence verifiers and the analysis tests passed. The session-hook tests failed on Windows path handling and passed on Ubuntu, the CI platform. The branch is ready for editorial review.

## 2026-11-19 — Naik mouse skin distal chromatin extension

Under `Nk17-P01`, the [source scan](Research%20Article/gate4M_01_naik_2017/DISTAL_SKIN_SOURCE_SCAN_20261119.md) located Cowley’s Memory and Resolved coordinates and traced selection, accession reuse and eligible recovery pools. The [24-month comparison](Research%20Article/gate4M_01_naik_2017/distal_m24_outcome_v1/RESULTS_V1.md) found a +0.117 fragment-CPM difference between the two class changes in two post-IMQ and two age-matched control pools. After balancing acute induction and width it was +0.121 CPM. With [day-6 accessibility ranks from all four original vehicle-control libraries](Research%20Article/gate4M_01_naik_2017/distal_m24_baseline_v1/RESULTS_V1.md), it was +0.116 CPM on shared support. The coordinator reviewed the source qualification, registered metadata verification, frozen designs, measured results and figure.

The [paper overview](Research%20Article/gate4M_01_naik_2017/README.md) and [figure gallery](Research%20Article/gate4M_01_naik_2017/FIGURES.md) link the completed comparison. The original Naik coordinate universe, animal-level pairing, cell-state composition and individual-cell persistence remain unresolved. A genome-wide comparison based solely on acute peak selection would need a distinct question and comparator. The reviewed extension is published for review in [PR #185](https://github.com/xorca0711/ravel/pull/185) from `codex/naik-skin-distal`.

The full-branch Git whitespace check flags 6,300 final tabs in the receipt-bound baseline interval table. Each tab delimits an empty final error field on a successfully read interval. The figure gallery and the five documentation edits pass their link and whitespace checks.

## 2026-11-19 — Naik paper overview and figure gallery

The [Naik overview](Research%20Article/gate4M_01_naik_2017/README.md) now opens with the epidermal-memory question and presents measured comparisons in biological order. The [figure gallery](Research%20Article/gate4M_01_naik_2017/FIGURES.md) collects all 24 current figures with PDF exports. The [article index](Research%20Article/README.md#figure-galleries) links the completed synthesis and gallery.

The next decision for `Nk17-P01` is whether published distal-region definitions and biologically comparable recovery samples support a chromatin comparison. The overview specifies the literature and deposit checks before numerical work. The original domains, absolute ATAC scale and animal-to-library mapping remain unresolved.

## 2026-11-19 — Naik S6/S7 final synthesis and local preservation

Owner `Nk17-P01`; active worktree `.worktrees/naik-memory-plan-20261117`, branch
`codex/naik-memory-plan-20261117`. GitHub CLI identity is verified `xorca0711`;
effective author/committer is Xorca <dreamtree071@gmail.com>. Main was freshly
fetched at `d0429d0`; unrelated root work remains untouched. Local stage review
is authorized; it does not constitute human scientific acceptance.

[Final S6/S7 synthesis](Research%20Article/gate4M_01_naik_2017/S6_SYNTHESIS_V3.md)
records the original S0–S6 disposition separately from completed justified
S6A–C/S7 extensions. The bounded staged assignment is complete with an informative
response-estimand comparison, preserved mixed outcomes and precise unresolved
routes. This progressed beyond copying panels while remaining exposed shared-
source analysis; no new mechanism, independent biological replication, human
claim acceptance or conclusion that all future biology is exhausted.
Pre-execution S6 v2 and all historical/frozen evidence remain unchanged.

[S7 actual results](Research%20Article/gate4M_01_naik_2017/S7_RESULTS_V1.md)
executed from frozen setup `a7be7f8` in `naik2017_s7_hamdan_response_v1`.
All 64,253 source genes are exported (35,259/35,034 eligible per donor). Primary
P-positive/A-negative fractions are 36.29%/31.80%; no-raw-zero strata retain the
distinction at 45.50%/37.45% of their P-positive rows. Both normalizations, all
joint sign tables/denominators, constituent responses and unfavorable records
remain. No phenotype join, patient-population, kinetics or mechanism claim.

15,807,848 independent checks passed (maximum scaled error 7.06527e-15), plus
receipt integrity and actual six-panel figure inspection. Ten expected outputs
and the receipt are registered. Runtime 519.572 seconds; main/verifier peaks
376.570/177.273 MiB, within declared bounds. No failed scientific attempt occurred.
The frozen setup passed fourteen constructed tests, 3,578 independent fixture
checks, preflight, research gate and 20,416 repository checks. A missing source-
map execution binding was corrected by the existing S6A pattern before freeze;
no validator/method change. The coordinator read the complete actual report, all
four donor/method combinations and raw-zero strata, source/factors, receipt/
verification/resources, and inspected all six actual panels without revision.
Final research gate against freshly fetched main `d0429d0`, all 20,462 repository
checks (including links), receipt integrity and whitespace passed. Full outputs
and final synthesis are retained by this local preservation change; Git history
and the final delivery identify the commit.

[S6C D180](Research%20Article/gate4M_01_naik_2017/S6C_RESULTS_V1.md)
and its separate failed-launch archive are reviewed/preserved at `3c60839`.
Successful frozen setup `7563cdf` produced the exact S3 universe in retry1:
median abs D180 2.166919 pp versus D30 1.995151 and D6 3.067122; 45.55% shrink
from D30 and 47.92% reverse sign. All 7,009,534 independent checks, 296 exact
interval readbacks, receipt integrity and both actual figures/report passed.
Runtime 489.156 seconds; reader peak 146.102 MiB; 24 files total 24,800,451 bytes.
The initial WSL path-access failure occurred before signal reading, is archived
byte-for-byte under its separate governed metadata receipt, and remains failed.
The approved retry changed no scientific code/input or safeguard. Result gate
against main `d0429d0`, 20,389 repository checks and whitespace passed.

[S6B D6 QC](Research%20Article/gate4M_01_naik_2017/S6B_RESULTS_V1.md)
is reviewed/preserved at `ba5afa4`: the specific S4 baseline marker pattern is
not repeated; sex/confounding/RNA–ATAC pairing remain unresolved. All twenty rows,
191,370 checks and figure are retained. [S6A](Research%20Article/gate4M_01_naik_2017/S6A_RESULTS_V1.md)
is reviewed/preserved at `ccc91cd`: all six panels and 27,894 checks remain;
EDF6g biological mapping is held for exact workbook/final-PDF/summary conflicts,
without relabeling/refitting. Earlier frozen S5F/S5M/S3/S4B/S4/S2/S1M evidence,
failures and negative/mixed results remain in the linked
[stage record](Research%20Article/gate4M_01_naik_2017/STAGE_STATUS.md).

Delivery scope is complete: checked S7 outputs and final synthesis are preserved
locally with the reverified `xorca0711` CLI and Xorca author/committer attribution.
The final handback supplies commit/base/checks and precise limits. No scientific
work remains in the authorized bounded comparison.
No extra score, pathway, cohort, scratch digitization, RNA-to-function model or
global RQ is opened. A1/Arz1 ownership and all RQs remain. Original-domain,
source-label, pool/animal and phenotype/culture/time joins are specifically held;
qualified descriptive work is not erased. No biological rerun for documentation.
The owner subsequently requested publication for review. [PR #183](https://github.com/xorca0711/ravel/pull/183)
includes the biological rationale, the S7 interpretation and the full figure gallery.
Its initial Linux checks identified a checkout line-ending difference in the frozen
S5M plotting script and two Markdown links to ignored local acquisition records.
A file-specific Git attribute restores the script's recorded hash. The recovery
note retains the acquisition filenames, sizes and hashes as local provenance.

## 2026-11-13 — Approved portfolio figure archive

Archived 31 approved public-data displays (70 image/vector/support assets) across 12 article galleries for the Nabhan, Saxton, DuPage and Wagner preparation. Nine frozen metadata imports preserve exact bytes; no biological analyses were rerun. G-SURF microscopy and personal outreach documents remain private. Peeters supporting values and portable local-run records are included with their not-yet-integrated status explicit. See [archive overview](docs/PORTFOLIO_FIGURE_ARCHIVE_20261113.md). All nine receipts, 178 analysis tests (one skipped), 25 session tests, compilation, claim/evidence checks, repository validation and the full research gate passed. Windows checkout-only byte/path issues were resolved without scientific edits; locked public outputs were restored from a verified local copy. Uploaded in [PR #182](https://github.com/xorca0711/ravel/pull/182); review and merge remain pending.


</details>

<details>
<summary>11–12 November · Wang, Treg questions and documentation</summary>

## A33–A35 public gaps reviewed; tumor extension revised — 12 November 2026

The [public-gap review](Research%20Article/gate3_10_wang_2018_ezh2/PUBLIC_GAP_REVIEW_20261112.md)
separates resolved model/assay precedents from unmeasured functional contrasts.
The existing technical analysis chat completed the
[source audit](Research%20Article/gate3_10_wang_2018_ezh2/public_gap_followup_20261112/G1_SOURCE_AUDIT_V1.md):
Wang S4D supplies an inducible-loss engagement precedent; Panetti's key AREG
endpoint is cellular staining; Loyher qualifies CCR2 detection with specific
ligand binding; Bonfiglio supplies broader CD4 movement context; Bilbao supplies
native-IGF recipient competence. None supplies the required joint Ezh2 response
and biological-unit crosswalk for a new A33–A35 numerical estimate. Partial
sources remain useful within their stated scope; no generic atlas rerun followed.

Updated all three dossiers, plans, literature contexts and illustrated
entrypoint prose, retaining hypotheses and figures. A33 now explicitly qualifies
extracellular AREG separately from cellular induction. A34 validates receptor
detection and considers general movement competence before CCR2 attribution.
A35 retains intact Treg-derived protein before endogenous IGFBP4 contribution;
native-ligand competence alone does not supply that source or effect.

Read Bockman's full 34-page author manuscript and visually inspected all main
figures. The [full-read record and revised extension](Research%20Article/gate3_10_wang_2018_ezh2/BOCKMAN_FULL_READ_20261112.md)
correct the earlier broad cDC2-dependence shorthand: either cDC subtype can
support treated-tumor control; CD8 contribution differs at the distal site.
The extension adds a defined EZH2 intervention/DC-functional comparison with
viable Treg recovery, not rediscovery of local depletion or CD4 involvement.
Wang's own depletion comparison is retained as prior art. Main-paper access was
recovered through Undermind and NCBI EFetch; seven supplements and cross-paper
animal linkage remain unresolved. Raw reading files are ignored and hash-bound
in the read record; no raw numerical experiment was reconstructed.

Next steps: source-specific engagement and assay qualification in the revised
plans; a new numerical contract only for a qualified, decision-relevant source.
Actual model access, assay performance, biological-unit variance and precision
remain experimental prerequisites. A33–A35 functional comparisons and the tumor
extension are unexecuted. S1–S5/F1–F3 dispositions remain unchanged; F3 is a
measurement specification. No hypothesis/claim promotion, new RQ, author contact
or experimental scheduling occurred.

Working branch: `codex/wang-ezh2-execution-20261112`, scoped worktree
`.worktrees/wang-ezh2-execution-20261112`; numerical execution and F3
specification ended at `5f8caee`. GitHub CLI verified as
`xorca0711`; refreshed `origin/main` was `30a4a7b`. Parent pending edits and
all frozen contracts/results were preserved. Undermind's verified
`dreamtree071@gmail.com` account now has a literature workspace for public PDF
retrieval; no external scientific result was published. Verification: repository validation passed 19,677 checks (including the complete gallery); the research gate
passed against freshly fetched `origin/main` (`30a4a7b`); whitespace checks
passed. A targeted preservation check confirmed unchanged contracts, receipts,
figure provenance and A33–A35 working hypotheses. The technical chat's bounded
read-only review found no decision-changing G1 integration error or blanket
source hold. These checks do not confer biological acceptance. The [Wang figure gallery](Research%20Article/gate3_10_wang_2018_ezh2/FIGURES.md)
embeds all four generated analysis figures at their unchanged run paths, and
the article index now links it. Gallery completeness and the research gate
passed against `30a4a7b`.

At the owner's request, committed the interpretation, A33–A35 plans and complete
gallery as `53e5dd5`, pushed the analysis branch, and opened
[PR #181](https://github.com/xorca0711/ravel/pull/181) against `main`. The PR links
the gallery and records source/functional limits. All introduced commits were
audited for Xorca author and committer attribution to the verified GitHub
identity. No merge was requested or performed; GitHub CI/review is separate
from the local checks above.

## Wang public-data follow-up complete and reviewed — 12 November 2026

The [biological interpretation](Research%20Article/gate3_10_wang_2018_ezh2/BIOLOGICAL_INTERPRETATION_V1.md)
separates published findings from the robustness/context evidence added here.
Wang narrows A33's RNA-to-output interpretation and A34's transferability,
and adds a consistent RNA context for A35 source/protein qualification.
Their functional comparisons remain unexecuted. All S1–S5/F1–F3 stages have
recorded dispositions; S5 is synthesis and F3 is a reviewed specification.
No hypothesis, acceptance state or frozen analysis changed. Main was refreshed
and remains `30a4a7b`.

The user selected public data plus an analysis-ready measurement plan. The
[F3 specification](Research%20Article/gate3_10_wang_2018_ezh2/F3_MEASUREMENT_PLAN_V1.md)
defines a two-group day-four comparison of absolute viable lineage recovery,
current FOXP3 state and matched total-lineage and FOXP3-positive Il10 RNA.
It records biological units, nested wells, stable joins, denominator and
assay checks, estimands, informative outcomes and prerequisites to freeze.
The [literature addendum](Research%20Article/gate3_10_wang_2018_ezh2/F3_LITERATURE_ADDENDUM_20261112.md)
incorporates the coordinating agent's dated pass and preserves read limits.

The [stage record](Research%20Article/gate3_10_wang_2018_ezh2/FOLLOWUP_STATUS_20261112.md)
records passed F1/F2 checkpoints and the F3 agent specification review at
`5f8caee`, against refreshed integration base `30a4a7b`. No blocking issue
was found for the selected public-data and measurement-plan scope. The assessed
public data do not link recovery and state-resolved RNA. Future work needs
qualified genotype/control and lineage measurements, linked counts and RNA,
design support and justified precision. Original source recovery, exact replay
and functional reconstruction retain separate input holds. This was
documentation only. The author request remains unsent and scientific acceptance
is unassessed. Final review documentation passed repository validation
(19,428 checks) and whitespace checks; no biological analysis was rerun.

## Historical checkpoint: Wang F2 ranking sensitivity — 12 November 2026

The supervising agent passed the [F1 documentary source checkpoint](Research%20Article/gate3_10_wang_2018_ezh2/F2_METHOD_V1.md#f1-review-checkpoint)
at `9d9d241`. The governed [F2 result and figure](Research%20Article/gate3_10_wang_2018_ezh2/F2_RESULTS_V1.md)
use the verified GSEA v3.0 Signal2Noise formula on the original normalized-count
scale. TNF/NF-κB, inflammatory response, proliferation and apoptosis Hallmarks
retain their directions under pooled and +/+ controls and every one-library
omission. Glycolysis, heme metabolism and WNT/β-catenin signaling reverse
relative to S3. The full table preserves every set and omission.

The independent calculation matched 950 F2 scores and all primary leading
edges. F2 strengthens the descriptive inflammatory pattern and leaves the
viable-recovery and state-composition measurement decision intact. Population
inference, exact S3 replay and functional reconstruction remain held. F2 is
ready for checkpoint review. No F3, author contact or external settings change
occurred. Scientific acceptance remains unassessed.

## Historical checkpoint: Wang F1 source follow-up — 12 November 2026

The [F1 audit](Research%20Article/gate3_10_wang_2018_ezh2/F1_SOURCE_AUDIT_20261112.md)
recovered the original S3B Signal2Noise label and confirmed the shared
submission's sample identifiers. SRA original filenames expose the
`DuPage_667` prefix for a facility-manifest lookup. Public records leave
mouse/pool nesting, processing blocks, the S3C control-label discrepancy
and exact panel inputs unresolved. The deposited-library description
remains supported. Population inference, exact replay and functional
reconstruction are held.

The [author request draft](Research%20Article/gate3_10_wang_2018_ezh2/F1_AUTHOR_REQUEST_DRAFT.md)
specifies the sample sheet and panel files needed to reassess eligibility.
No contact, external settings change, raw-read download, numerical rerun
or F2 work occurred. The next checkpoint is review of F1 and a decision
on seeking the original records. Source-state and viable-recovery
measurements remain separate needs. Refreshed integration base `30a4a7b`.

## Wang EZH2/Treg execution reviewed — 12 November 2026

The [execution review](Research%20Article/gate3_10_wang_2018_ezh2/REVIEW_20261112.md)
found no blocking issue within the declared descriptive scope at `e1c3750`,
against refreshed main `30a4a7b`. A separate calculation matched all nine library
totals/size factors and 154 anchor/context contrasts; the source, scripts and
three figures were reviewed. Frozen analyses remain unchanged. The source-driven
amendments and closure of the optional human branch are justified. Stronger
inference still needs the source crosswalk or linked recovery/state measurements;
within-state conditioning alone would not identify a direct genotype effect.
Repository validation and whitespace checks passed. No new numerical study,
external setting change or acceptance decision was made.

[Results, figures, tables and receipts](Research%20Article/gate3_10_wang_2018_ezh2/RESULTS_V1.md)
cover the source review, S1–S4 execution and S5 integration. GSE114298 supplies
nine libraries (four fl/fl, four +/+ and one fl/+). Supplement S3C labels all
controls fl/+. The source does not identify mouse/pool relationships or processing
blocks. The adapted day-four contrast recovered lower Il10/Tgfb1, higher Il2 and
positive inflammatory ranks. Cell-cycle ranks were lower and apoptosis ranks higher.
The exposed five-gene mouse panel found reciprocal Igfbp4 RNA directions and fragile
Ccr2 transfer. Existing functional findings retain their original scopes.

Exact replay needs the authors' panel crosswalk, normalization and GSEA ranking/ID
mapping. Population inference needs verified mouse/pool and batch records. A
follow-up within recovered Treg states would need linked absolute viable recovery
and state measurements. Per-animal FCS and tumor trajectories with cohort
crosswalks were not located. The human tissue branch was closed because it cannot
resolve this cultured genotype contrast. Scientific acceptance remains unassessed.

Execution moved to the scoped `codex/wang-ezh2-execution-20261112` worktree on
refreshed main `907a29c`, carrying the planning changes forward. The completed
branch was then merged with main `30a4a7b`, preserving the freeze commits. The original
planning tree and root edits were preserved. GitHub resolved both commit roles to
`xorca0711`. The inherited p001 receipt now verifies locally after restoring the
exact ignored outputs from the original checkout by recorded SHA-256. No
publication or external setting change occurred.

## Wang technical execution authorized — 12 November 2026

The owner requested a separate technical chat to execute the Wang plan and adjust
follow-up stages using preceding results. The handoff starts with the existing
uncommitted paper package in this isolated worktree; original-root edits remain
preserved. GitHub CLI identity is verified as `xorca0711`. Refreshed remote main
is now `907a29c`, newer than this worktree's `e7e6823`; the execution chat must
reconcile the latest base before substantive edits and retain the planning work.

Authorized scope is source recovery/qualification, governed execution of supported
stages, prospective amendments where results justify them, and documented
interpretation/figures. Existing acceptance boundaries remain. Later stages are
conditional on informative comparisons, not a requirement to obtain positive
results. This chat has run no new analysis. The execution chat owns the next
source/eligibility record, contract freezes and results; no external setting or
publication action is part of this dispatch.

## Wang 2018 interpretation and stepwise plan — 11 November 2026

Reviewed the owner's supplied Notion parent, Results and Discussion pages and
the stored Wang main paper; inspected relevant Peeters text and reused current
Dp1/Zhang source reviews and results. A bounded primary-literature scan adds
Goswami's existing checkpoint-combination precedent and Hou's effector-cell/timing
boundary. Private note ancestry and personal planning are not copied into the repo.

The new [Wang package](Research%20Article/gate3_10_wang_2018_ezh2/README.md)
separates abundance, lineage-marker stability, cytokine capacity and tumor outcomes.
Its [plan](Research%20Article/gate3_10_wang_2018_ezh2/ANALYSIS_PLAN.md) proceeds
from source/unit qualification to day-4 RNA reproduction and sensitivity, with
conditional context comparison and functional follow-up. Figure 7's contribution
beyond the tested depletion comparator is retained as published evidence; the
incomplete inflammatory RNA response and acute/developmental differences remain.
The [literature record](Research%20Article/gate3_10_wang_2018_ezh2/LITERATURE_CONTEXT.md)
distinguishes completed reads, reused reviews and remaining access gaps.

Planning is complete. Next: recover the Wang supplement and qualify GSE114298
counts, sample/control identities, pooling and blocks before freezing S1–S3
contracts. No numerical analysis, new RQ, acceptance decision, Notion edit or
publication occurred; existing RQs and the separate D1 gate are preserved.
Work remains on the isolated Wang branch based on refreshed main `e7e6823`;
the original checkout's unrelated edits remain untouched. No external settings
changed. The prior missing p001 archived output remains outside this task.
Repository validation passes 19,272 checks and the final diff is documentation
only. The base-aware provenance check reports exactly the previously identified
missing p001 descriptive-summary.json; no new error is reported. Prior passing
tests and archive checks remain applicable because numerical/code content did
not change. The three new planning documents and index/progress edits are local,
uncommitted and unpublished.

## Wang 2018 reading and source-fit check — 11 November 2026

Owner completed *Targeting EZH2 Reprograms Intratumoral Regulatory T Cells to
Enhance Cancer Immunity* and asked whether its expression-data availability fits
Ravel. This is a reading/source assessment, with no new numerical result or RQ.
The [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6094952/) reports its own RNA
data in GSE114298 (Data and Software Availability; Figures S3B–S3C).
[GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE114298) lists four
Ezh2-deficient and five WT biological replicates of mouse Tregs activated for
four days with anti-CD3/CD28 and IL-2, a processed count file and raw reads in SRA.
These are bulk in-vitro transcriptomes, not a single-cell intratumoral perturbation
atlas. Figure 2D–E separately reuses human expression data from De Simone and
Plitas. Search date: 11 November 2026; exact-title plus RNA/GEO search, followed
by accession verification against indexed primary article and GEO records.
Direct NCBI page opens returned browser challenges; input files were not downloaded
or audited, so sample independence, pairing, pooling and batch remain unqualified.

Ravel's paper-driven scope includes this functional/epigenetic study. Its published
tumor experiments motivate whether Ezh2 loss changes activated Treg RNA; the
deposited comparison can support a bounded reproduction of that RNA contrast.
The experimental preparation is the reported replicate; mouse linkage still
requires source qualification. Culture-state/selection differences are relevant
alternatives to uniform within-cell reprogramming. RNA alone cannot establish
tumor specificity, suppressive function or cancer control. Existing
[Dp1 results](Research%20Article/gate3_09_dupage_2015/CANDIDATE_ANALYSIS_RESULT_V1.md)
already show context-dependent RNA signs, making context fidelity material;
the Wang dataset has not been analyzed here or established as independent validation.
The assessment supports retaining the paper's biological relevance, without a
human claim-acceptance decision. Reading status is updated; the historical D1
gate is preserved. A separate analysis would first qualify samples/counts and
specify the source-reproduction scope through the existing contract workflow.

Documentation uses refreshed main `e7e6823` in an isolated worktree; the original
checkout's PROGRESS edits are preserved. GitHub CLI identity verified as
`xorca0711`. No external settings changed and no publication was requested.
Repository validation passes 19,255 checks; claim bindings, saved Nb1/A16 evidence,
175 analysis tests (two existing skips) and compilation pass. The first test
attempt hit sandbox temporary-folder permissions; the unrestricted rerun passed.
The provenance check exposed checkout line-ending differences. Registered files
were restored using committed bytes or the line-ending representation matching
their existing recorded hashes; no historical content or expected hash was revised.
Rechecking all 219 contracts and 198 receipts narrowed the failures to a Wg
contract line ending (subsequently corrected and its receipt verified) and an
existing incomplete archive: the p001_figure1_v1_f001_d56ee41e13cd4327 receipt
requires descriptive-summary.json, absent from this fresh checkout and the base
Git tree. The full provenance gate therefore is not green. Recovery of that
unrelated archived output remains outside this reading task. The scientific
assessment is complete; no biological rerun is needed. The final content diff
contains only this progress note and the article-index reading/source update.

## Compass figure selected for the methods panel — 12 November 2026

Compared source-table LIANA and labelled PAGA network previews at README
size. Following the owner's preference, the sixth slot uses the existing
[Compass plot](Research%20Article/gate2_W2_wagner_Th17_PGAM/FIGURES.md#figure-5-pgam-keeps-the-published-negative-sign-but-is-not-the-most-distinctive-reaction)
from the paper package renderer. The first five previews retain their
existing order. Network drafts are outside the repository diff. No numerical
analysis or figure regeneration is required.
Repository validation, the six-preview check and the base-aware provenance
gate passed against `907a29c`.

## Current documentation reconciled — 12 November 2026

Reviewed GitHub main `e7e6823` and based this documentation change on the
published README-keyword commit `107ba77`. The README now connects the
original inflammatory lung repair question to Ravel's broader study scope.
The registry contains 37 questions and 42 article-local candidates. The topic
map covers all 37 question homes and 23 paper packages, including Zhang; both
schematic galleries reflect A36. Current indexes use a stable question anchor.

The article index and roadmap distinguish owner reading, executed paper
analyses and the separate Niethamer/S1 and D1 eligibility holds. Wang 2018's
reading is documented; its dedicated analysis remains unrun on this baseline.
The separate Wang worktree carries its developing paper package. Historical
queues remain dated, and frozen evidence and compatibility locators remain
available. This documentation review starts no biological rerun.
Repository validation (19,274 checks), topic and gallery coverage checks, and
the base-aware provenance gate against `e7e6823` passed. The cleanup is local
on `codex/current-docs-hygiene-20261112`.

</details>

<details>
<summary>8–10 November · Navarro, IL-10 and later neuronal output</summary>

## Zhang paper README made explicit — 10 November 2026

The owner requested visible screening/analysis details and a format consistent
with previously read papers. Compared the DuPage 2015 and Saxton IL-10
entrypoints, then reorganized the [Zhang README](Research%20Article/gate3_11_zhang_2026_nk/README.md)
around biological purpose, input/units/comparisons, the executed S0–S5 ledger,
contrast counts, all six measured figures with captions/table links, biological
interpretation, remaining work and provenance. The README explicitly distinguishes
source-selected panel/ranking checks from a new target-discovery screen, which
was not run. The local literature-context navigation now points to the measured
gallery and biological interpretation. Existing detailed results, frozen outputs
and other paper READMEs are unchanged.

PR #177 merged at main `6fb5e58`, including the separate A36 integration.
This documentation follow-up starts from that exact main on
`codex/zhang-readme-20261110`; A36 and all existing evidence are preserved.
Remaining scientific analyses retain their exact input/identity requirements.
Publication follows the owner's existing commit/push/PR authorization; no merge
or new biological run is part of this correction.
Validation passes 19,253 repository checks after correcting the obsolete
literature-note anchor; base-aware research governance passes against `6fb5e58`.
All six embedded figures resolve. The diff contains only the paper README,
its literature-context navigation and this progress record.

## A36 incorporation into open PR #177 — 10 November 2026

The owner requested incorporating the completed A36 work into the currently open PR. Live GitHub lookup identified [PR #177](https://github.com/xorca0711/ravel/pull/177), head `2ead479fbc7409a62d3529178967b4395226ff8c`, containing the Zhang NK package. Main remains `1a6769fc3d808ccf6b27aed3ecedc71341026f33`. Integration preserves that exact PR head and A36 head `fc28f9452ac65880a87151f8159635a56e8ac507` as parents. Both publication routes authenticate as xorca0711.

Only PROGRESS and the registry overlapped. Both checkpoint histories and the union of registered candidates, contracts and receipts are retained. Zhang sources/results, failed-run archives, A36 frozen outputs and all previous evidence remain unchanged. A36's biological illustration and the owner-requested AGENTS.md figure guidance are included. The canonical sequence change from A0–A35 to A0–A36 remains an explicit review item; no scientific threshold, provenance check or acceptance boundary is relaxed.

Combined repository validation passes 19,214 checks; base-aware governance passes against both main and the previous PR head. All 130 nonshared Zhang files and the A36 evidence are preserved; 37 checkout-only line-ending conversions were restored from exact committed blobs. The seven added A36/cloud commits have verified Xorca attribution, with the integration commit checked before publication. Existing analysis/session/archive checks remain applicable; CI exercises the final combined tree. Frozen TSV empty-field delimiters and R sessionInfo whitespace are retained.

The owner-authorized publication target is the existing PR branch, codex/zhang-nk-plan-20261110, using a normal fast-forward push. The PR description covers both packages and flags the A36 registration/figure-guidance review items. Live PR head and checks own remote status; no merge to main is requested. Next: review the combined PR and its CI. Later neuronal survival and age modification remain unestimated; no biological rerun is part of integration.

## A36 illustrated and eligible stages executed — 10 November 2026

Owner-authorized [A36](RQ_Specified/A36_aged_il10_sustained_neuronal_output/README.md) is registered with its card, dossier, literature context, stage plan and galleries. The owner clarified the visual correction as diagram style: the displayed image now depicts the relevant biology and unresolved later-neuron endpoint, matching neighboring RQs. The original SVG and selected-image provenance are retained. At the owner's explicit request, AGENTS.md now prohibits text-heavy card/workflow boxes as the primary RQ hypothesis illustration and directs future figures to show biology, comparison and uncertainty. The working hypothesis is unchanged.

Both eligible computational stages are complete. [Results](RQ_Specified/A36_aged_il10_sustained_neuronal_output/RESULTS.md) retains 4,316 source/representation checks and 1,344 exact-matrix arithmetic checks across 11,955 cells. Mut5 has lower Bst2/Isg15/Ifitm3 means than WT5, while Stat1's aggregate mean is near unchanged and detection is higher. Representation partly offsets within-bin differences; both treatment aliases remain above Control for all four aggregate means. These are pooled original-bin descriptions, without purified NSC, mouse-effect or survival inference.

The authorized cloud input and result-return transfers are complete. All 85 pieces, whole bundle, new file hashes and local receipt verification pass; the retained RDS was preserved. Cloud freezes `19ed556`/`89d77ce` and local commits use Xorca author/committer attribution. Current desktop documents, guide and full registry were preserved during integration. [Validation](RQ_Specified/A36_aged_il10_sustained_neuronal_output/VALIDATION.md) records runtime preparation, transfer limits and preserved diagnostics.

The final integrated repository passes 19,085 checks. Earlier 175 analysis tests (two existing skips), 25 hook tests and archive/claim checks remain valid; numerical implementation did not change on return. The final base-aware gate passes against refreshed, unchanged main `1a6769f`. Work stays on the scoped branch; nothing pushed. Unrelated work and all earlier RQs/Nn26-P01 evidence remain preserved. Next biological work requires an eligible post-exposure birthdated-output source or qualified experiment; actual timing, exposure cessation, biological-unit linkage and precision inputs remain unresolved. Age modification requires matched treatment contrasts at both ages. No further RNA score or scientific acceptance is implied.

## Navarro RQ registration and technical execution authorized — 10 November 2026

The owner explicitly requested a separate technical chat to add the new RQ to
the current register, specify each analysis, execute the supported stages and
organize the new RQ folder. Current main remains `1a6769f`; the register ends at
A35, so A36 is available subject to rechecking before registration. The question
concerns later surviving neuronal output after transient D25K versus WT IL-10
and vehicle in the aged SVZ–olfactory-bulb lineage, with early progenitor response
kept distinct. Registration is owner-authorized; findings remain unaccepted.

The technical chat will own edits and execution in the existing scoped worktree
`X:/GitHub/ravel/.worktrees/navarro-question-development-20261110`, branch
`codex/navarro-question-development-20261110`, preserving the local assessment
and all current evidence. First qualify the added comparison against Fig. S6 /
Table S3, then specify and freeze any informative recipient-state representation
and within-state RNA screen. Investigate sources for later survival and age
modification separately; absent required measurements hold those dependent
estimates, not all useful upstream work. Local/remote execution must retain the
verified xorca0711 identity, exact input hashes and repository runner/receipts.
Next: register the RQ and its guide/dossier/plan, execute eligible stages, then
synthesize results and remaining evidence requirements in the new RQ folder.

## Navarro biological extension assessment — 10 November 2026

Read the full current AGENTS, project reasoning skill, research governance,
decision workflow and literature workflow before developing extensions. Refreshed
main is `1a6769f`, with PR #176 merged. CLI and connector identities are verified
as `xorca0711`. Work is isolated on `codex/navarro-question-development-20261110`;
existing worktrees and their unrelated changes remain untouched.

The [article-local assessment](Research%20Article/gate3_12_navarro_negredo_2026/QUESTION_DEVELOPMENT_20261110.md)
connects the completed findings to recipient neural responses and sustained
neuronal output. A bounded primary-literature pass adds differentiation/survival
precedents and the Nissen 2026 recipient IFNAR experiment, with access and model
limits. The proposed first extension separates recipient-state representation
from within-state RNA response; its exact contrast must first be checked against
Fig. S6/Table S3 and qualified neural identities, beyond published broad-bin pathways.
The provisional RQ concerns later surviving neuronal output after transient
D25K versus WT/vehicle exposure. Age modification is a separate matched
young/old treatment contrast, not supplied by young vehicle reference alone.

README, candidate, literature context and result entrypoints now distinguish
this biological progression from completed execution. No numerical analysis,
dataset acquisition, global RQ, accepted hypothesis or claim grade was added.
Frozen results and original unfavorable comparisons remain unchanged. Next:
review the proposed comparison and closest supplementary overlap; any numerical
screen needs a new scoped contract and neural-identity qualification. Later
survival/function requires its own measurements, without blocking an informative
partial RNA screen. Repository validation passes (18,937 checks), and base-aware
research governance passes against unchanged remote main `1a6769f`. The initial
gate found checkout-only line endings and missing cached published outputs:
21 files were restored from receipt-matching Git blobs and 15 outputs copied
from a receipt-verified cache. No validator or scientific artifact content was
changed. The final diff contains only the local assessment, owning documentation
and its registry evidence link. No publication is requested for this assessment.

## Zhang publication and folder audit — 10 November 2026

The owner requested commit, push and PR creation. The folder
`Research Article/gate3_11_zhang_2026_nk` is correct: stable paper 11, Gate 3B,
DOI `10.1126/sciimmunol.adx4411`. The stale `ROADMAP.json` null folder and
not-started statuses are reconciled to the completed package; no folder move,
paper renumbering, D1 gate opening or scientific acceptance is implied.
Publication uses branch `codex/zhang-nk-plan-20261110` targeting main; merge
remains a separate owner decision. CLI and connector both verify `xorca0711`,
and every introduced commit has the verified Xorca author/committer attribution.
The publication diff is scoped to the Zhang package, its recorded runs and
shared navigation/source registers. Private notes and raw downloads stay local.
The [validation record](Research%20Article/gate3_11_zhang_2026_nk/VALIDATION.md)
owns pre-publication checks; GitHub CI owns the eventual remote status. Remaining
scientific analyses and their exact input requirements are unchanged below.
After the naming correction, 19,051 repository checks and base-aware research
governance pass against refreshed main `1a6769f`; numerical evidence is unchanged.

## Zhang NK biological review and access follow-up — 10 November 2026

Reviewed all six completed figures and the distinction between pooled NK RNA,
phenotype, protein/signaling, killing and tumor outcomes. The
[dated interpretation/access note](Research%20Article/gate3_11_zhang_2026_nk/INTERPRETATION_AND_ACCESS_V1.md)
preserves stable source-panel directions, ranking-sensitive IFN-gamma significance,
bulk-state alternatives and figure-label discrepancies. Personal DuPage fit and
training notes remain private; no new RQ or scientific acceptance was created.

NCBI/ENA records identify all nine libraries and 18 paired FASTQ files, about
11.9 GB compressed; one 16-byte gzip range request succeeded. This enables
planning an adapted count comparison, not an exact published count/voom replay:
original annotation/count/length/processing provenance remains unqualified.
Exact next work is a separate exposed-data contract, source/reference and
runtime qualification before any count run. No bulk reads were downloaded.
Functional supplement requests and ordinary browser navigation hit reCAPTCHA;
PMC's replacement cloud inventory contains this manuscript's text/metadata only.
Obtain the official binaries, then qualify each panel's units and identities;
do not hold independent descriptive work for unrelated missing identities.
Exact GSEA P replay still lacks original runtime/random-stream provenance.

Completed numerical runs and immutable outputs are untouched. Public-source
responses are retained locally with URLs/hashes in the addendum. Both GitHub
routes verified `xorca0711`; no author contact, publication, external setting or
governance change occurred. Against refreshed main `1a6769f`, 19,048 repository
checks and base-aware research governance pass. Numerical evidence is unchanged;
valid prior analysis/session/archive checks were reused. The addendum records
verification and the exact next actions.

## Zhang 2026 released RNA reproduction and sensitivity — 10 November 2026

Completed the qualified Zh26-P01 stages in the existing scoped worktree;
[current results, five verified receipts and exact holds](Research%20Article/gate3_11_zhang_2026_nk/RESULTS.md)
and the [six-figure guide](Research%20Article/gate3_11_zhang_2026_nk/FIGURES.md)
own the evidence. All three 12,708-gene released contrast tables reproduce.
Fixed source-panel directions survive each block omission. Enrichment ES/NES,
sizes and leading-edge sets match; Monte Carlo P values are not exact, and
IFN-gamma second-contrast BH changes from 0.1201 to 0.001024 under the
prespecified moderated-t ranking. Negative, mixed and unestimated outcomes remain.

Count reanalysis needs qualified counts/annotation/length provenance. Numeric
functional work needs the actual supplemental data and cohort/gating identities;
the recovered PMC links returned challenge pages. Exact GSEA P replay needs
source runtime/backend provenance. S4 source-grounded synthesis and S5 decision
are complete; no new RQ, target ranking or acceptance was created. Four failed
runs and their corrected successors are preserved, without refitting completed
calculations merely to repair reports. CLI/Git identities were verified; no
push, merge, author contact, personal-note edit or governance change occurred.
The original main checkout and all other RQs remain untouched. Against refreshed
main `1a6769f`, 19,039 repository checks, 175 analysis tests (two skips), 25 session
tests, archive/claim checks and base-aware governance pass. A sixth metadata
receipt verifies the exact failure archive. Runtime details and preservation
are in the package's [validation record](Research%20Article/gate3_11_zhang_2026_nk/VALIDATION.md).

## Zhang 2026 paper review and analysis plan — 10 November 2026

Recovered the clean planning worktree at current main `1a6769f` and completed
[paper interpretation, source reconciliation, literature context and reviewed plan](Research%20Article/gate3_11_zhang_2026_nk/README.md).
Zh26-P01 is an article-local reproduction/measurement candidate, not a new
canonical RQ or scientific acceptance. The owner reports reading complete.
The original D1 lung gate and all existing RQs/evidence remain unchanged.

The released TPM/limma-trend pipeline differs from the published count/voom
methods; enrichment ranking and figure labels also need explicit reconciliation.
S0 will qualify source versions, matrix semantics, sample/block joins, supplements
and runtime before a separately frozen replay. No biological analysis ran here.
Publisher access returned 403; complete supplements/count inputs remain
unqualified, not proven absent. Personal lab-fit notes remain private.

CLI and GitHub connector identities were verified as `xorca0711`; effective
Git author/committer are Xorca with the existing GitHub-mapped email. No external
settings, outreach, publication or scientific acceptance changed. Validation
and technical-session handoff status are recorded in the package's
[review](Research%20Article/gate3_11_zhang_2026_nk/REVIEW_AND_HANDOFF.md).
Exact next work: execute S0 under the research contract/runner, then proceed
through qualified stages with the stated holds and retain all outcomes.

## Ravel integration into existing PR #176 - 10 November 2026

The owner requested adding the completed Ravel session-assistance work to
[PR #176](https://github.com/xorca0711/ravel/pull/176), retaining its Navarro
source follow-up, residual diagnostics and donor-paired human context. The
integration preserves PR head `a7073a1` and local-main merge `eb096c1` as parents.
Only this progress log conflicted; both checkpoint histories are retained below.
The original portfolio and Navarro worktrees remain untouched. Direct main
publication was rejected by branch protection; no protection or trust settings
were changed. This integration updates the existing PR branch, not remote main.

The [PR integration validation record](tools/codex/evals/pr176_integration_2026-11-10.json)
records preservation and checks against both the PR push base and main base.
The combined tree passes 175 analysis tests (two existing skips), 25 hook
tests and 18,923 repository checks, plus integrity and both base comparisons.
No biological analysis, receipt, frozen contract, scientific claim or decision
is changed. Live CI for the final PR head owns remote verification status;
merging the PR into main still requires owner authorization.

## Navarro remaining-work follow-up and organization — 10 November 2026

Current integration base is main `6b7f9a0` after PR #175 merged. The owner
authorized remaining jobs, relevant new public data, folder organization and
publication. Three new Nn26-P01 stages executed under committed contracts:
[source refresh, residual diagnostics and human-cell context](Research%20Article/gate3_12_navarro_negredo_2026/followup_20261110/README.md).
Source snapshots are unchanged for the original Navarro identity questions;
both residual animal statistics remain unmatched. All 40 affected original
observations were verified without deletions or rounding changes.

New public GSE318914/GSE318915 matrices and SOFT records were acquired and
qualified: 108 libraries, 19,984 deposited protein-coding genes and three
reported donors per series, without a cross-series donor join. The separate
five-marker description retained 540 measurements, 540 paired contrasts and
180 summaries; 1,368 arithmetic checks passed. Both new figures were visually
inspected. T-cell GZMB directions are consistent for the predefined IL-10–PBS
and agonist–IL-10 contrasts; IFNG directions are mixed. This is a different
human-cell agonist context, not D25K aged-brain replication or repair evidence.

All three new receipts verify. Original analyses, raw source values, failed
runs and frozen paths remain intact. The ungated study home now has a grouped
folder map, a dated follow-up folder and a combined ten-figure gallery; older
assessment text is retained in a historical expandable section. Plans, dossier,
literature context and result entrypoints link the current scope and exact holds.

CLI/connector identities are `xorca0711`; new freeze commits use verified Xorca
author and committer identities. No author contact or scientific acceptance
occurred. All required local checks pass against refreshed main `6b7f9a0`,
including 175 tests (two existing skips), repository links/data, claim and archive
checks, and base-aware research governance. The [validation record](Research%20Article/gate3_12_navarro_negredo_2026/followup_20261110/VALIDATION.md)
records scope and preservation. Delivery uses
`codex/navarro-gallery-wording-20261110`; its associated PR owns publication and
live CI status, covering both push and pull-request events. Next is owner review
before merge. Further scientific comparisons require the explicit source
corrections or new designs in the follow-up report.

## Local-main integration of Ravel session assistance - 10 November 2026

At the owner's request, the Ravel hook work and its Peng/A12 framing-repair
ancestor are integrated into local main from refreshed remote main `6b7f9a0`,
in `X:/GitHub/ravel/.worktrees/ravel-main-integration-20261110`. Main's newer
Navarro/Saxton work is retained: no upstream paths were removed, and all 148
Navarro paths retain their exact Git blobs. The only merge conflict was this
progress log; both checkpoint histories remain below. The original portfolio
checkout and its private uncommitted changes remain untouched. Nothing was pushed.

[Integration evidence](tools/codex/evals/merge_2026-11-10.json) records all required
checks, including successful integrity and provenance checks against current main.
The analysis suite passes 175 tests with 2 skips, and all 25 hook tests pass.
The [live main-checkout smoke test](tools/codex/evals/merge_live_2026-11-10.json)
confirms exactly two trusted hooks, preparation-context delivery and Stop completion.
Live disk resume remains unverified.

Initial gate failures were checkout line endings: 21 files were restored from
unchanged Git blobs and A12's specification through its existing CRLF rule, all
matching recorded receipt hashes. Fifteen absent published outputs were copied
only after verifying the unchanged lock. No biological run, contract, validator,
attribute rule, claim grade or trust setting changed. Earlier missing-Navarro
findings below describe the old branch before integration; the new passing gates
do not erase that history. Remote publication remains a separate action.

## Saxton physical migration and identity checks — 10 November 2026

PR #174 is merged; this work starts from refreshed main `14449c0` on
`codex/saxton-path-identity-20261110`. The owner requested physical folder
migration and account/commit-identity checks, followed by a commit and PR.
All 39 legacy Saxton IL-10 files now reside under the existing
[Gate 3A home](Research%20Article/gate3_07_saxton_2021_il10/README.md), with exact
Git bytes retained. [Migration record](docs/migrations/2026-11-10-saxton-gate3a/README.md)
and [file map](analysis/research/path_migrations.json) explain archived references,
strict validation and the prohibition on replaying migrated contracts.
Current links, registry evidence and roadmap text use the canonical folder.
Navarro remains ungated; no biological analysis or claim status changed.

Repository AGENTS now requires verified `xorca0711` service identity, effective
Xorca author and committer attribution, and an audit of every new agent-authored
commit including remote/cloud bundles. Existing merged history is preserved.
The CLI login and effective Git identities were verified before this work.
The full suite passes (173 tests, two existing skips), including six synthetic
migration tests. Base-aware research provenance, repository links/data,
compilation, claim contract and Nb1/Nb4/A16/A23/A22–A23 archive checks pass against
refreshed main `14449c0`. Initial checks caught a malformed-contract guard
regression, a stale link, Windows checkout/fixture line endings and receipt-bound
root attributes; all are resolved. Root attributes remain unchanged; new rules
are package-local. Twenty-one checkout-only differences were restored from
unchanged Git blobs, and 15 published outputs copied from a hash-verified cache.
No new external input is required. Commit `2a18539` is pushed and
[PR #175](https://github.com/xorca0711/ravel/pull/175) is open against main.
GitHub maps both author and committer of that commit to `xorca0711`; the PR was
also created by `xorca0711`. Live PR checks own the remote validation status.
The owner then identified a failed push-triggered governance check on `2558f3f`:
PR checks passed, but a push base after migration still looked up nine frozen
contracts at their retired paths. The first delivery incorrectly treated only
the PR-triggered runs as the complete check state. The follow-up resolves Git
blobs through the base revision's retained migration map, verifies its exact
hash before assessing frozen status, and adds before/after-base and tampered-base
regressions. Validation must cover both push and PR events at the final commit;
it must not filter the status audit to pull-request runs alone.
The follow-up full suite passes: 175 tests, two existing skips, including eight
migration tests. Research-gate checks also pass against both main `14449c0` and
the post-migration push base `2558f3f`. Frozen artifacts, contracts, receipts and
numerical results remain unchanged by this correction.
Next step is explicit owner review of the validator/governance extension before merge.
External account and branch protection settings remain unchanged.

## Historical checkpoint: Navarro publication and Saxton navigation — 9 November 2026

This checkpoint predates the merge of PR #174 and the physical migration above.

Published `codex/navarro-aging-fit-20261108` and opened
[PR #174](https://github.com/xorca0711/ravel/pull/174) against `main`.
The PR is open for review and has not been merged; its GitHub checks own the
live publication status. Remaining review includes the scientific limits and
the existing cloud-fallback policy paragraph described below.

Owner requested publication of the completed paper assessment, metadata audit
and technical results as a PR targeting main. Refreshed main is `471d0c2` and
is already an ancestor of the scoped branch; both GitHub connector and CLI
identities verified as `xorca0711` before publication.

Saxton IL-10 remains **Gate 3A, paper 7**. Its result and gallery navigation now
use the [Gate 3A home](Research%20Article/gate3_07_saxton_2021_il10/README.md);
the legacy `ungated_` README explicitly identifies an evidence archive. Frozen
Saxton files and their paths are preserved. Navarro stays a separate ungated
package, and its article-index row now reflects completed animal/RNA work.

The PR must retain the direct cognition null tests, mixed RNA markers, unresolved
alias/dose/donor joins, 38/40 statistic reconciliation and unmatched endpoint
units/cohorts. The existing AGENTS cloud-fallback paragraph is explicit policy
review material in this branch; no validator or scientific acceptance changed.
Pre-push validation passed: 18,754 repository checks, the base-aware research
gate against `471d0c2`, and 424 focused local links. All 38 non-README Saxton
package files preserve their content, accounting for existing checkout line
endings; no frozen scientific file was edited. Prior numerical verification,
receipt checks and the 167-test suite remain valid for this documentation change.

## Navarro pooled RNA execution — 8 November 2026

[RNA results and measured SVGs](Research%20Article/gate3_12_navarro_negredo_2026/RNA_RESULTS.md)
and [seven-stage ledger](Research%20Article/gate3_12_navarro_negredo_2026/STAGE_STATUS.md)
record completed Nn26-P01 metadata qualification and exposed description.
The main RDS has eight aliases rather than the six published libraries; extra
WT50/Mut50 expression comparisons are held. WT5/Mut5 has an indirect main-figure
dose association; WT1/Mut1 numeric dose remains unverified. Broad microglia do
not recreate the downstream subcluster exclusion. Mixed marker directions,
sparse control T cells and absent biological replication remain explicit.

All 306 summaries and 357 contrasts passed 4,245 independent scalar checks.
The original serializer failure and 192 captured row-name warnings are preserved
and explained; successful stage receipts verify. Only the authorized main RDS
and exact small author-code ZIP were acquired. Scoped cloud validation covers
contracts, frozen code, input identities and receipts. The verified cloud bundle
is now imported into the scoped desktop branch, retaining the earlier animal
evidence and all freeze commits. All nine successful Navarro receipts and 101
receipt-bound working/Git files match their hashes. Repository and base-aware
provenance checks pass against refreshed main `471d0c2`; the existing 167-test
run (two skips) remains valid. [Integrated validation](Research%20Article/gate3_12_navarro_negredo_2026/VALIDATION.md)
records transfer integrity, 90 report checks and preservation of unrelated work.
[Primary-source interpretation](Research%20Article/gate3_12_navarro_negredo_2026/INTERPRETATION_20261108.md)
links exact published figures and retained exceptions. Next: source/barcode/dose
crosswalk only if obtained; WT50/Mut50 contrasts and population inference remain
held. No further cloud setting or optional acquisition is needed for this run.
No scientific acceptance, push, publication, author contact, environment-policy
change or mounted Weft modification occurred.

</details>

<details>
<summary>8–10 November · Peng, Saxton, paper organization and research sessions</summary>

## Historical checkpoint: Ravel hooks before main integration - 10 November 2026

The owner approved both hooks and then explicitly approved the separate
single-source configuration cleanup. The branch now uses `.codex/hooks.json`
without inline duplicates. Its non-overwriting installer returned
`already-installed`; root declarations, trust and main's preexisting PROGRESS edit
were preserved. All 25 focused tests passed.

The [session guide](docs/governance/CODEX_SESSION_ASSISTANCE.md#approved-consolidation-and-live-validation-9-10-november-2026)
links actual host events for startup, compaction/reinjection, and a one-review Stop
continuation in a disposable worktree. Post-cleanup discovery still reports exactly
two trusted hooks, and a fresh read-only session received the preparation context
and completed Stop. Repository validation passed 18,555 checks; the analysis suite
passed 167 tests with 2 skips, and the checkout integrity gate passed. The
[validation log](tools/codex/evals/validation_2026-11-10.json) preserves a failed
comparison with current main: 144 findings concern newer Navarro assets absent
from this older branch. Reconcile those commits before integration; this hook
cleanup did not remove research files or weaken the gate.

Live disk resume remains unverified because the test sessions were ephemeral.
The earlier interrupted gate result is not claimed as a pass. Remote main was
refreshed to `14449c0`; this local branch has not been rebased or merged onto it.
No biological analysis, scientific acceptance, policy weakening, push or merge.


## Ravel hook discovery repaired; trust pending - 8 November 2026

The [session guide](docs/governance/CODEX_SESSION_ASSISTANCE.md#live-discovery-repair-8-november-2026)
records the diagnosed worktree/root-checkout mismatch. Codex reads linked-worktree
hook definitions from the main checkout; branch-local declarations alone were
ignored. A non-overwriting installer creates only missing root declarations, and
the launcher safely does nothing in checkouts without the implementation.

The [live Desktop host response](tools/codex/evals/discovery_2026-11-08.json) now
lists both hooks without warnings/errors. Both remain untrusted, and actual
startup/resume/compaction/Stop execution is not verified. All 23 focused tests
passed. No biological analysis, scientific gate, trust store or permission
setting changed. Main's preexisting PROGRESS edit remains untouched.

A later configuration cleanup was denied before execution pending explicit
approval for the persistent setup. Do not retry it or grant hook trust without
that approval. Next: finish single-source cleanup, normal hook review, then real
lifecycle validation. No push, merge or activation claim.


## Remote main CI retry passed — 8 November 2026

The failing Repository checks badge on main 471d0c2 came from HTTP 504 while
downloading the hash-locked Choi archive; subsequent checks were skipped.
After verifying the GitHub identity as xorca0711, the failed job was retried once.
[The same run](https://github.com/xorca0711/ravel/actions/runs/42465816677) then
completed successfully (retry job 128723760203). No code, lock, scientific output
or validation requirement changed. This does not integrate the local Peng repair
or session-assistance commits. The root checkout's unrelated PROGRESS.md edit was
preserved, and all 27 registered worktrees had no unresolved Git index entries.

## Ravel session assistance implemented; activation unresolved — 8 November 2026

The [session guide](docs/governance/CODEX_SESSION_ASSISTANCE.md) documents the new
project reasoning skill, startup/resume/compaction context and bounded synthesis
reminder. The implementation reuses current scientific governance; no biological
analysis, claim promotion or frozen-evidence change follows. CI includes the new
hook tests, and hook/skill paths have explicit code ownership.

All 16 deterministic lifecycle tests and the skill-format validator passed.
The [approved hypothetical trial](tools/codex/evals/REVIEW_2026-11-08.md) addressed
all eight cases adequately on implementing-agent review. It also found no live
startup preparation block. The local API returned no discovered hooks with either
documented configuration representation; the cause remains unresolved. Normal
hook trust and Desktop startup/resume/compaction delivery are not verified.

Final repository validation passed 18,542 checks; the base-aware provenance gate
also passed. A final fetch confirmed origin/main remains 471d0c2. Fifteen absent
published outputs were restored only after
matching their recorded hashes, with no numerical rerun or validator changes.

Computer Use was stopped by the user with Escape. No further UI action was taken
and Mir was not messaged. Next: diagnose live host hook discovery, use normal trust
review, and observe startup plus resume/compaction delivery. The scoped branch is
codex/ravel-session-reasoning-20261108, based on the Peng repair at 481c67c; main
and other worktrees do not acquire these files until integration. No push or merge.

## Peng biological framing repaired — 8 November 2026

The [focused repair record](docs/research_reviews/2026-11-08-peng-spatial-reading/FRAMING_FOLLOWUP.md)
now records applied fixes against main `471d0c2`. Peng's current entrypoint and
plan start from epithelial populations, pathological location and inflammatory
surroundings, then distinguish abundance, arrangement and within-state questions.
A12's README/context/dossier integrate the new RNA distributions into the existing
predictive argument; completion banners no longer lead the question. A meaningful
composition result is not counted as proof of A12's beyond-mixture increment.

All measured results, unfavorable findings, registered hypotheses and illustrations
are preserved. The numerical portion of the public result report and A12 tables
match their pre-edit text. No new scientific run, global RQ or claim grade follows.
The existing AGENTS.md requirements were applied; governance and validators are
unchanged. The previous review's checkout hash failure is retained in the repair
record; exact-byte restoration and 15 hash-verified archived outputs resolved the
checkout-only failures. All 12 focused preservation checks, 18,531 repository
checks and the base-aware research provenance gate passed. A final fetch verified
that origin/main remains `471d0c2`; no biological analysis was rerun.

Next scientific work remains a qualified comparison locating which states and
regions carry the pattern, with the exact missing author exports retained as
holds. Independent prediction, functional reception and later output have separate
requirements. Zenodo access remains user-reported requested, pending/unverified.
The owner authorized a local commit of this repair; no push or merge is requested.

## Peng biological review and PR synthesis — 8 November 2026

[Review and job ledger](Research%20Article/ungated_peng_2026_spatial_omics/BIOLOGICAL_REVIEW.md)
connect completed source qualification, A12 cell distributions and Pg1-P01/C3
spatial RNA description to neighboring Choi/Cardoso/Han/Hill/Jaiswal work.
The LUAD-higher lattice result does not reproduce the paper's early-lesion
cell-neighborhood endpoint. Existing A11/A13 unfavorable results remain intact.
Both public numerical branches are complete; original stages 3–6 require author
exports/qualified joins, and stage 7 needs linked functional measurements beyond
access approval. No new numerical run, canonical RQ change or human acceptance.

Review documentation is prepared for [PR #173](https://github.com/xorca0711/ravel/pull/173),
with rationale in prose and measured figures retained. Review validation passed
18,521 repository checks and the base-aware provenance gate against refreshed
main `1ff71a1`; 33 unrelated raw files still match HEAD. Both remote workflows
passed at `1ef5bef`; publication of the review revision triggers its own CI. Next:
qualify newly received author exports under a new contract when available;
otherwise retain completed public descriptions and conditional extensions.
Zenodo request remains user-reported pending/unverified; no merge or author message.

## Public Peng RNA analyses completed — 8 November 2026

[Current results](Research%20Article/ungated_peng_2026_spatial_omics/PUBLIC_DATA_RESULTS.md)
and [measured figure gallery](Research%20Article/ungated_peng_2026_spatial_omics/PUBLIC_DATA_FIGURES.md)
record both authorized branches. A12 qualifies 75 libraries and retains exact
old counts for the original 12-patient comparison, with 7,677 independent checks.
IL1RAP detection increases while positive-cell normalized intensity falls; the
small co-detection increase attenuates with depth standardization, and candidate
selection changes the IL1R1 direction. Prior unfavorable outcomes remain intact.

Pg1-P01/C3 completes all 56 Visium sections / 25 patient labels, with 3,782,624
independent checks. The primary 10-patient LUAD–AAH one-hop RNA contrast is modest
and smaller after broad RNA-composition adjustment. No cell-contact, state-specific
or functional IL-1 inference is made. V3 at `bf2f841` preserves both failed attempts
and reuses 43 verified extracts; feature-symbol and stored-zero corrections changed
no biological thresholds or endpoints. Metadata binding at `7ee773a` explicitly
registers both manifests and checks all 131 identities / 542 source-file bindings.

**Presentation preference:** keep biological rationale in prose. Use measured
plots and actual spatial maps as visual aids; do not display text-box rationale
diagrams. Earlier rationale renderings are retained only as frozen history.
PNG/PDF results and the 25-patient map atlas are stored with immutable receipts.

Zenodo access is USER-REPORTED requested, pending and unverified. Original author-
dependent stages 3–6 and linked functional outcomes remain held. Next: qualify
received author state/pathology/geometry, exact section/core and full-panel exports
under new contracts when accessible; do not replay completed descriptions. The
remaining file-request draft is unsent. The owner-authorized branch is now pushed
and [PR #173](https://github.com/xorca0711/ravel/pull/173) is open against main;
analysis delivery commit: `65627dc`. No merge, author message, Notion edit or
governance change. The owner requests a completion handoff to **Assess paper fit
with Ravel** for biological-rationale review, comparison with neighboring article
work, possible extensions, and a job-by-job summary of implications. Final
delivery checks are recorded in [validation](Research%20Article/ungated_peng_2026_spatial_omics/PUBLIC_DATA_VALIDATION.md).
Refreshed main remains `1ff71a1`; unrelated work and canonical identities are preserved.

## Peng supplementary sources qualified; spatial exports held — 8 November 2026

[Current supplement result](Research%20Article/ungated_peng_2026_spatial_omics/SUPPLEMENTS_RESULTS.md)
qualifies the six owner-supplied Tables S1–S6 with 42,530 independent checks.
Contract v2 was frozen at `a46a835`. The first source run failed on S5 Gene A333,
a date-formatted numeric serial; its complete failed archive is retained, and
that gene identity remains explicitly unresolved. Original workbooks and the
[previous GEO result](Research%20Article/ungated_peng_2026_spatial_omics/RESULTS.md),
metadata_v3 receipt and outputs remain unchanged.

S1 resolves participation totals and narrows WES 79-versus-54 to 24 Normal plus
one P4 AAH block; P6 file identity and P7 original review mapping remain held.
Discovery Xenium participation and 188 aggregate TMA cores / 19 patient labels
are qualified, with no invented section/core IDs. Published MP/signature lists,
two custom add-ons, DEG and antibody/run metadata are source-linked. Add-on
absence is not unmeasured in the complete assay; overlap with the existing A12
endpoint is inventoried without a new score or model. Prior unfavorable results
and all question/claim identities remain unchanged.

Next inputs are actual author barcode/state/pathology exports, ROI polygons and
transforms, exact section/core manifests, complete base-panel versions and measured
gene axes. [Revised file request](Research%20Article/ungated_peng_2026_spatial_omics/MISSING_FILE_REQUEST.md)
is drafted, not sent; it no longer asks for S1–S6. Qualify received exports under a
new contract before stage 3 alignment, source reproduction, A12 estimation or TMA
endpoint transport. No additional expression/spatial analysis is eligible from
these metadata tables alone. S5/S6 do not provide stage 7 longitudinal outcomes.

Work remains local on `codex/peng-spatial-reading-20261108`; refreshed main and
[delivery checks](Research%20Article/ungated_peng_2026_spatial_omics/SUPPLEMENTS_VALIDATION.md)
are recorded with preservation results. Original checkout and unrelated changes
are preserved. No push, PR, merge, author message, restricted-access request,
Notion edit, paid compute or NGS run. Restricted Zenodo access is unchanged;
there is no new external account setting to resolve for this completed intake.

## Navarro animal stages executed; cloud runtime/acquisition verified — 8 November 2026

Owner-authorized execution registered **Nn26-P01** in the separate ungated
package. [Results and figures](Research%20Article/gate3_12_navarro_negredo_2026/RESULTS.md)
and [stage ledger](Research%20Article/gate3_12_navarro_negredo_2026/STAGE_STATUS.md)
link three frozen contracts and verified receipts. Public publisher CDN supplied
valid S1/S4; prior blocked routes are retained. Source audit checked 180 cells;
16 animal panels passed 657 independent checks. A narrow frozen diagnostic
verified exact tied-rank options with 34 enumerations and 34 SciPy comparisons.

Direct cognition P=0.1299/0.649 is nonsignificant, separately from reproduced
chance tests. Neurogenesis comparisons reproduce, including nonsignificant
D25K/WT; combined nesting mixes doses/cohorts. Exact absolute-tail calculations
match 38/40 reported direct tests within 0.0001. Open-field formulas omit the
first listed mouse; its P value and WT/control IFITM3 P remain discrepant.
No values were removed to force agreement. Stored-scale and mouse-key limits remain.

[Cloud evidence](Research%20Article/gate3_12_navarro_negredo_2026/CLOUD_READINESS.md)
now supersedes the initial network/runtime blocker. The owner's newer cloud
chat `01a1ba3e-f795-73e9-aa71-4c20e962d094` verified Zenodo access, isolated
R 4.5.0/Matrix 1.7-3/SeuratObject 5.0.2 and synthetic v3/v5 object checks.
Only the main RDS was acquired; exact size/MD5 and an independently reread
SHA-256 passed at 08:38 UTC. The 16 GiB executor retains the file in tmpfs;
actual loading/peak memory remain untested. Full Seurat is not installed.
No biological object was opened and the mounted Weft repository was untouched.
No further setting change is currently evidenced as necessary; a separate
“Ravel pilot” is not required. Local R/memory limitations remain.
Next: confirm retained cloud inputs/runtime, transfer scoped Ravel code,
freeze the hash-bound metadata contract, then qualify the object through the
repository runner. RNA description remains dependent on that result; optional
sources have not run and no FASTQ was downloaded. The overall plan is unfinished.

At the owner's request, repository-root AGENTS.md now directs hardware-constrained
work to verified cloud/remote resources while retaining contracts and access
boundaries. This policy addition needs explicit review before integration; no
validator or scientific boundary was weakened. Unrelated checkout work and all
33 byte-identical historical status paths remain untouched. No push/merge,
claim promotion or author contact. This Ravel worktree made no external
configuration change; the owner's separate setup is reflected in the new logs.

Validation passed: 18,341 repository checks, base-aware research gate against
freshly verified unchanged main `1ff71a1`, compilation, and 167 tests (two skips).
All three receipts verify; whitespace checks pass. Prior archive/claim verifications
remain applicable because their inputs/code are unchanged. Local commits retain
the stages and this handoff; no push or merge.

The owner subsequently authorized completing the RNA stages in the cloud.
Main `471d0c2` (Peng PR #173) is now integrated locally at `72a266a`, retaining
both paper packages, all 41 article candidates, and all frozen evidence. This
resolves the earlier base-aware failure recorded in `cloud_status_gate.log`.
Validation after reconciliation passed 18,624 repository checks and the research
gate against `471d0c2`; existing generated SVG/log whitespace was preserved.
The cloud reverified its runtime and RDS and prepared disk-backed Ravel checkout
`/workspace/navarro_2026/ravel`. Exact scoped context was transferred without
publication; metadata and descriptive contracts must be frozen separately there.
Return frozen code, receipts and compact outputs for local verification and
synthesis. No new biological result is claimed until those runs finish.

## Navarro metadata follow-up and analysis plan — 8 November 2026

Completed the owner's [metadata scan](Research%20Article/gate3_12_navarro_negredo_2026/METADATA_FOLLOWUP.md)
and [stepwise plan](Research%20Article/gate3_12_navarro_negredo_2026/ANALYSIS_PLAN.md)
in the separate ungated package on `codex/navarro-aging-fit-20261108`.
Recovered experiment-level ages/dates/tissues from all six BioSamples and
chemistry/platform from four treatment-library records. Methods distinguish
0.02 mg/mL main RNA/cognition from 0.1 mg/mL olfactory-bulb measurements,
document randomized cognition allocation and some blinded readouts, and expose
panel-specific denominator and precision-reporting questions for S4.

No individual mouse assignment, added biological replicate or young treatment
arm was recovered. S1/S4 remain unread: direct routes returned HTML/403,
the replacement PMC cloud excludes this manuscript's media, and a normal
article download reached browser verification. No challenge was bypassed or
author contacted. Exact sources, access limits and snapshot hashes are in the
follow-up. No large matrix, numerical biological run, new candidate/contract,
scientific promotion or external setting change.

Next: recover readable S1/S4 and qualify panel/mouse/cohort/dose mappings, then
freeze stage-specific contracts before numerical reuse. Prioritize direct
animal-level outcome comparisons; qualify the main RDS separately for bounded
within-dose RNA description. Optional auxiliary sources require a specific
unresolved comparison. This is a plan, not a run authorization or result.

Validation passed: 18,267 repository checks, the research gate against freshly
fetched main `1ff71a1`, 28 package-local links and four source-snapshot hashes.
The earlier passing code tests/archive checks remain applicable to this
documentation-only update. The 33 historical files reported modified by Git
were verified byte-identical to HEAD and remain unstaged. No push or PR.

## Navarro Negredo aged-brain paper assessed — 8 November 2026

Completed the owner-requested [fit assessment](Research%20Article/gate3_12_navarro_negredo_2026/README.md)
and [data/source audit](Research%20Article/gate3_12_navarro_negredo_2026/DATA_USAGE.md)
on `codex/navarro-aging-fit-20261108`, based on freshly fetched main `1ff71a1`.
The paper is a strong Saxton IL-10 companion: D25K connects immune selectivity
to aged-niche neurogenesis/behavior, with distinct assays and interpretation
limits. The primary IL-10 sequencing pools lack animal-level treatment
replication and young-treatment arms. Age-associated decline is not a defined
injury-repair experiment; D25K is absent from Ravel's existing Saxton RNA arms.

Verified PRJNA1365936's 20 run records, the five-object Zenodo manifest, frozen
author-code archive and a later figure correction. Recovered PMC XML identifies
S1/S4, but their downloads returned HTML rather than spreadsheets; complete
between-group behavioral statistics and processed-object metadata remain unread.
No large matrices, FASTQs, biological reruns, RQ/claim promotions or external
setting changes. Existing checkout edits and frozen evidence are preserved.

Next if numerical reuse is selected: recover S1/S4 and supplements, qualify the
object's condition/dose/pool mappings under a new contract, then decide whether
a bounded within-dose D25K/WT description is informative. The owner selected a separate ungated package; article/topic navigation, the
outside-roadmap source record and public source register reflect that placement.
No numerical analysis or new candidate is launched. Validation passed: 18,245
repository checks, the base-aware research gate, 167 tests (two skips),
compilation, all required archive verifiers and 18 unchanged claim bindings.
The initial sandbox temporary-directory failures were resolved by using this
chat's writable test directory. Fresh-checkout gate failures required restoring
33 historical files to exact HEAD bytes after confirming only line endings
differed, plus 15 absent published outputs from an existing hash-locked local
cache. No historical content or validators changed; byte-preserved files remain
unstaged if Git's line-ending conversion reports them as modified.
Main was refreshed and remains `1ff71a1`. Final editorial checks cover the
separate placement, topic counts, local links and unchanged ordered reading list.
The package is local; no push, PR, merge or external setting change occurred.

## Remaining top-level documentation organized — 8 November 2026

Owner identified clutter left by compatibility files. Scoped branch
`codex/docs-root-hygiene-20261108` starts at freshly verified main `60537cd`,
after merged PRs #170 and #171. Five unpinned guides moved into purpose folders;
three unnecessary compatibility files were removed after updating their mutable
roadmap/claim references. Top-level Markdown files decrease from 25 to 17.
[Dependency and move record](docs/audits/2026-11-08-docs-root-hygiene/README.md).

Remaining compatibility paths have explicit generated-output or frozen-record
consumers. Claim C7 changes its artifact path only; the original full report,
scientific wording/status and numeric bindings are preserved. Workflow files
and AGENTS references change location only; no policy or validator is weakened.
No biological analysis, raw-cache change or evidence deletion. Validation passed:
82 focused move/preservation checks, 15,053 local links, 18,222 repository checks,
167 tests (two skips), 18 claim numeric bindings and the unchanged provenance
gate against refreshed main `60537cd`. The manifest changes only C7's two path
fields and the source checksum; scientific scripts and outputs remain unchanged.
Initial CI caught the A22 run records binding the A10 endpoint report. Restored
that report exactly and retained its architecture-guide destination at the root;
the unchanged archive verifier is part of the final checks.
[PR #172](https://github.com/xorca0711/ravel/pull/172) is open for owner review;
[remote checks](https://github.com/xorca0711/ravel/pull/172/checks) record validation
on the published head. Next: review the path-only changes; merge remains an
owner decision. No external setting or main merge changed.

## PR 171 reconciliation after PR 170 merged - 8 November 2026

The owner requested resolution of the conflict with merged PR #170. Integrated
`main` at `23c3db6` into the existing PR #171 branch. Both progress entries are
retained; the article index and structure guide combine the consolidated source
register/document categories with the corrected ungated DY1 and Gate3A IL-10
entries. The source register, moved historical documents and frozen evidence
remain intact. Verified exact preservation of 179 nonoverlapping PR #170 paths
and ten nonoverlapping PR #171 paths, and reviewed all three overlapping
documentation files. Validation passed: 18,206 repository checks, 18 unchanged
claim bindings, whitespace checks and the base-aware research gate. Refetched
main still matches `23c3db6`. The resolution is ready for publication to #171;
no biological analysis, policy change or merge of PR #171 into main is performed.

## Corrected Damani–Yokota and Saxton IL-10 entry folders - 8 November 2026

The owner clarified that Damani–Yokota is ungated and Saxton IL-10 belongs to
Gate 3. Current entries now use
[`ungated_damani_yokota_2026`](Research%20Article/gate4M_04_damani_yokota_2026/README.md)
and [`gate3_07_saxton_2021_il10`](Research%20Article/gate3_07_saxton_2021_il10/README.md)
(paper 7 / Gate 3A). The roadmap, RQ index, topic navigation and candidate-plan
registry point to those names. DY1-P02 also has a correctly named current entry;
the RQ index now includes the existing Sx10-P01 owner and the actual 39-candidate count.

Historical directories remain as marked evidence locations because frozen paths
are recorded in contracts, scripts and receipts. No numerical file, contract,
claim, candidate ID or reading order changed. This is a navigation correction,
not a full evidence-directory rename. Work is isolated from merged PR #169 at
`1d7c814`; the original checkout's unrelated PROGRESS edit is untouched.
Validation passed: 17,841 repository checks, 18 unchanged claim bindings and the
base-aware research gate against refreshed `1d7c814`. The first fresh-Windows-
checkout check found line-ending changes and missing cached published outputs;
33 historical files were restored to exact existing Git bytes after confirming
only line endings differed, and 15 Choi outputs were restored from the verified
local cache against the publication lock. These are local preservation steps,
not committed scientific edits. No biological rerun or validator change occurred.
[Follow-up PR #171](https://github.com/xorca0711/ravel/pull/171) is open against
`main`; identity verified as `xorca0711`. Remote checks are pending. Scientific
acceptance and reading gates are unchanged; no merge was requested.

## Unified source register and documentation categories — 8 November 2026

Owner requested one source list and purpose-based organization of superseded
documentation. Scoped branch `codex/source-register-docs-20261108` starts at
fresh main `4318740`, after PR #168 merged. The prior root and inventory worktree
edits remain untouched. [Consolidation and move record](docs/audits/2026-11-08-source-consolidation/README.md).

`docs/DATASETS.md` now consolidates used sources, inspected/rejected comparisons,
pending sources, historical screens and aliases, including all 544 identifiers
from the preceding census, plus 19 identifiers from merged Saxton work. The root README has one source-list destination.
Twenty older/reference documents moved into planning, review, source-inventory
history and methods folders; compatibility locators preserve twelve old paths
used by recorded machine/frozen-document consumers. Current counts are 36 RQs,
39 article-local candidates and 20 paper packages. No biological analysis,
source download, cache rescan, evidence deletion or scientific-status promotion.

Main advanced during consolidation: merged PR #169 (`1d7c814`) is integrated,
including Sx10/Gorby source uses and both rejected interaction-source screens.
The register now represents 563 source/project identifiers.

Validation passed against refreshed unchanged main `1d7c814`: 1,064 focused
checks, more than 14,900 local links, 18,118 repository checks, 167 unit tests
(two skips), compilation, required archive/claim checks, provenance gate and
whitespace checks. Two legacy section anchors were restored in compatibility
locators; frozen referring documents remain byte-identical. Fifteen published
outputs were restored from existing hash-matched local copies for verification.
[PR #170](https://github.com/xorca0711/ravel/pull/170) is open for owner review;
its [checks page](https://github.com/xorca0711/ravel/pull/170/checks) is the live
remote validation record. Next: review the consolidation and archive routes;
merge remains an owner decision. GitHub identity is verified as `xorca0711`;
no external setting changed or merge was performed.

## Saxton PR opened - 8 November 2026

[PR #169](https://github.com/xorca0711/ravel/pull/169) is open for review against
`main` (`4318740`), with the completed Saxton analyses, extension plans/results
and literature-attribution rule. GitHub identity was verified as `xorca0711`.
The scoped branch is published; the validation below is reused because its
scientific files and integration base are unchanged. The PR body identifies
the remaining scientific and policy review, missing interaction datasets and
full-text access limits. Remote checks are pending; no merge was requested.
Unrelated original-checkout work and historical byte-preservation paths remain.

## Saxton extension plans and executed stages - 8 November 2026

[Execution overview](docs/research_reviews/2026-11-08-saxton-reading/EXTENSION_EXECUTION.md)
links plans for all three routes, the completed Gorby reported-estimate description
and both completed interaction-source screens. The common-expression-matrix
qualification failed and remains held; the prospective narrower endpoint was
frozen at `d31c123`. All three targets favor R5A11D at 0.1 nM and WT at 50 nM in
the reported estimates, unlike Saxton's opposing IFNG/GZMB directions. High-dose
IL18RAP is sensitive to calculation/omission. Independent raw-input arithmetic
passed 324 checks; the six-panel PNG was inspected. No population inference.

No screened source qualified for human CD8 engineered-IL10 × IL18 or epithelial
B3/WT × IFN priming. Numerical interactions and bench work remain held for the
exact arms, units, response endpoints and feasibility recorded in their plans.
The next biological work is a matched ligand/dose/activation or co-input comparison,
after those specifications are qualified; no further broad gene screen is queued.
Bachmann/modeling full-text access and the earlier parent technical audit remain
open. Published premises have author/year attribution; no RQ/claim promotion.

The exact-byte freeze correction and the failed original source qualification
are preserved. Three v2 screens ran at `4fb14dd`; the numerical stage at `d31c123`.
The final gate initially caught a Choi dependency on root `.gitattributes`;
its exact bytes were restored and equivalent serialization rules placed inside
the new Saxton folders. Validation now passes: base-aware research gate, all
five extension receipts, 17,756 repository checks, 18 unchanged claim bindings
and 167 tests (two skipped). Original numerical/archive checks are reused;
no biological reruns were needed for the attribute repair. Refetched origin/main
remains `4318740`. No push or main merge; original-checkout edits and historical
byte-preservation paths are preserved. Required policy review and externally
configured branch protections remain separate from these passing local checks.

## Saxton question development and attribution rule - 8 November 2026

The [dated literature review](docs/research_reviews/2026-11-08-saxton-reading/POST_RESULT_LITERATURE.md)
and [development dossier](docs/research_reviews/2026-11-08-saxton-reading/RQ_DEVELOPMENT.md)
connect the completed Saxton results with older and 2025–2026 primary work.
Author code now verifies the modeling preprint's GSE160332 reuse; it cannot be
counted as independent validation. Acute B3/Osmr's unfavorable finding is retained.
Plausible next comparisons concern IL-10 output transportability/co-inputs and
IL-22 priming boundaries; at that checkpoint none was run or adopted. First computational intake,
if pursuing that route: qualify GSE146438 donor/design/unselected-matrix records
under a prospective contract. Full modeling/Bachmann access and the earlier
parent technical audit remain open; no portfolio-wide search is queued.

At the owner's explicit request, repository-wide AGENTS now requires dated,
author/year/figure attribution when reviewed literature addresses completed
results, with direct versus related evidence, source reuse and possible next
comparisons distinguished. Frozen evidence and claim authority are unchanged.
This documentation/policy change is reviewable; no validator or gate was weakened.
Refetched main remains `4318740`. Validation passed: 17,680 repository checks,
18 unchanged numeric claim bindings, base-aware research gate and 46 governance
tests. The first test invocation failed on sandbox temporary-directory access;
the same tests passed with temporary files confined to this worktree. Prior
unchanged numerical/archive checks are reused; no biological rerun, external
write, push or main merge. Original-checkout edits and exact-byte archive
preservation paths remain untouched.

## Saxton source analyses completed - 8 November 2026

[Technical handoff and validation](docs/research_reviews/2026-11-08-saxton-reading/EXECUTION_HANDOFF.md)
links the completed [IL-22 Osmr result](Research%20Article/gate3_08_saxton_2021_il22/osmr_v1/RESULTS.md)
and [IL-10 RNA result](Research%20Article/gate3_07_saxton_2021_il10/RESULTS.md).
Osmr is lower under B3 than WT across bounded checks; B3-PBS is small and sensitive.
The IL-10 fixed-panel description supports weaker 10-DE and mixed super-10 effects;
CCL1 remains omission-sensitive. These are exposed finite-library RNA results,
not receptor responsiveness, causal STAT or functional evidence. Donor/animal
inference and exact replay retain their specific holds.

Prospective freezes and runner receipts are retained. The initial IL-10 row-order
failure was corrected with a committed exact stable-ID alignment amendment and
archived byte-for-byte; no source values or validator changed. Independent scalar
checks and all four visual reviews passed. Final validation passed: 17,647 repository
checks, 167 tests (two Windows skips), base-aware research gate, all required
archive verifiers and unchanged claim bindings. All prior owners are preserved.
Fetched main remains `4318740`; the original checkout and unrelated PROGRESS work
are untouched. The local handoff is ready for parent technical review; exact
remaining donor/animal, S9/method and assay-specific evidence is in the ledgers.
No push, merge, external messages, paid compute or account-setting changes.

The earlier same-day entries below are pre-execution historical checkpoints.

## Authorized Saxton technical continuation - 8 November 2026

[Cross-paper scope review and execution handoff](docs/research_reviews/2026-11-08-saxton-reading/SCOPE_REVIEW_AND_HANDOFF.md)
finds the bounded work consistent with completed DuPage, Arozamena, Wagner and
DY1 analyses. The owner authorized proceeding in a separate technical session.
Current main advanced to `4318740`; merged as `cecc2a9`, preserving both PROGRESS
histories, the source inventory and A33-A35. Next: technical execution of the
fixed Osmr description, then IL-10 source qualification and eligible RNA stages,
with inference/function holds retained where their evidence is missing.
No scientific run has started at this handoff checkpoint. Parent review follows
the technical report; no external publication or scientific acceptance is implied.

## Saxton reading and computational assessment - 8 November 2026

Reviewed the current Sx22-P01 results, amendments, source-panel corrections and
both published papers against fetched main `32ab85e`. The
[reading comparison and feasibility note](docs/research_reviews/2026-11-08-saxton-reading/README.md)
explains IL-22 intracellular STAT recruitment plus tissue selectivity, retains the
RNA attenuation/panel-sensitivity qualifications, and links the requested
[stepwise IL-10 plan](docs/research_reviews/2026-11-08-saxton-reading/IL10_ANALYSIS_PLAN.md)
and [IL-22 follow-up assessment](Research%20Article/gate3_08_saxton_2021_il22/FOLLOWUP_ASSESSMENT_20261108.md).
The latter proposes a bounded Osmr RNA comparison grounded in a refreshed primary
literature review. Plans are unexecuted; no biological rerun or new accepted RQ.
Next: qualify IL-10 sample-code/donor/design metadata and establish its article-local
owner before a frozen contract; qualify Osmr mapping before any Sx22 amendment.
Existing IL-22 unit, raw-function and persistence holds remain endpoint-specific.
Work is isolated on `codex/saxton-reading-assessment-20261108`; unrelated original
checkout edits are preserved. Final validation passed against refreshed unchanged
main `32ab85e`: 17,155 repository checks, the base-aware preservation/research gate,
23 local links in the new planning documents and whitespace checks. The unchanged
claim manifest's 18 numeric bindings also passed. Initial gate
failures were checkout CRLF drift and missing published display outputs: 21 untouched
files restored to exact recorded Git bytes; 15 outputs restored from local copies
against the release manifest hashes, without a scientific rerun or validator change.
External settings unchanged;
NCBI direct-page challenges were supplemented by indexed primary records/local PDFs.

</details>

<details>
<summary>3–7 November · DuPage, source inventory and research guidance</summary>

## DuPage RQ placement and rationale audit — 7 November 2026

Owner requested review against the earlier reframing chat, published-target
literature checks, three distinct RQ homes, and removal of proposed comparisons
from the measured gallery. At the owner's later instruction, this work builds
on PR #168 (`4ae13c0`) rather than a separate PR; main is `32ab85e`.
[Derivation, overlap scan and corrections](Research%20Article/gate3_09_dupage_2015/rq_derivation/README.md)
now links proposed A33–A35. Current inventory is 36 RQs, 38 article-local
candidates and 19 paper packages. All A0–A32 identities and hypotheses remain.

The refresh found a missed CCR2/CD25 Il2ra-background counterexample and corrected
causal-sounding loss/gain wording. It does not invalidate the numerical results.
Figure 4 is preserved as a historical proposal outside the measured gallery;
Figures 1–3 and 5–6, contracts, scripts and receipts remain unchanged. New
qualitative diagrams live with the question homes, separate from measured plots.
No biological rerun, target validation, scientific acceptance or laboratory
execution is implied. Full CCR2 supplements, the IGFBP4 2017 full methods,
actual experimental models and biological-unit precision remain unresolved.

**8 November approved revision:** the owner approved matching neighboring RQs.
A33–A35 now follow A28/A31/A32's reasoning order, with local primary-source tables,
existing measured-value summaries, explicit narrowing assessments and staged
plans. Three biological matte illustrations and exact prompts replace the displayed
workflow drafts, which remain as provenance sources. The common derivation and
literature audit now live in the DuPage article's `rq_derivation/` directory;
there are 36 question homes and two supporting workspaces under `RQ_Specified/`.
The A34 link is repaired. No biological rerun or hypothesis change was needed.

Validation passed: 17,481 repository checks and the provenance gate against
refreshed unchanged main `32ab85e`; 167 prior tests remain valid (two skipped),
including exact RQ inventory rejection cases. All 18 displayed values match the
frozen tables. Earlier 33 cards/guides and original registry evidence are preserved;
three selected PNGs were visually reviewed and their provenance registered. The validator's expected sequence now
includes A33–A35 while retaining equality/order and rejection checks; this inventory
assertion and the interpretation changes are explicit PR review items. The revisions were committed as `2631fc9` and pushed onto the existing PR #168
branch, preserving its source-inventory work. Both GitHub workflows passed for
that revision. The PR title/body now describe the combined scope and explicit
review items; it remains open and unmerged. GitHub identity is verified as
`xorca0711`. Next scientific work is the comparison/model qualification in each
RQ plan if the owner chooses to pursue it; no automatic analysis queue is created.
External settings are unchanged and were not audited.

## Source inventory publication and documentation hygiene — 7 November 2026

Owner authorized updating the inventory to current main, opening a PR, and
cleaning the root README, documentation structure, links and superseded roadmap
routes. Main is `32ab85e` after merged PR #167; the scoped branch integrated it
at `4d6f96c`. [Current reconciliation and artifacts](docs/audits/2026-11-07-public-data-inventory/RECONCILIATION_V2.md).
DuPage GSE58998/GSE55773 and the later executed GSE262130 comparison are now
included. V1 remains preserved; v2 records 544 accession references and 4,197
local cache files / 74.04 GB. Root raw_data remains 955 files / 34.52 GB.

Current owner routes replace historical ledgers presented as current work.
Collection counts are 33 RQs, 38 article-local candidates and 19 paper packages.
The article README/roadmap agree on DuPage's follow-up; old gates/reading order,
frozen scientific evidence and root measured figures remain preserved.
GitHub connector and CLI identities are verified as `xorca0711`. Validation
passed: 772 focused navigation/count/preservation checks, 17,230 repository
checks, 167 unit tests (two skips), compilation, whitespace checks and the
base-aware provenance gate against `32ab85e`. The gate caught a hash-bound
`.gitignore` comment edit; the file was restored exactly and its guidance kept
in the docs. Seven newly merged DuPage scripts also required exact Git bytes
locally after Windows checkout line-ending conversion. No frozen input or
validator was changed. [PR #168](https://github.com/xorca0711/ravel/pull/168)
is open against main; [remote checks](https://github.com/xorca0711/ravel/pull/168/checks)
are the live CI record. Next: review and merge only with owner authorization.
No external settings are unresolved, and no merge was performed.

## Initial source inventory checkpoint — 7 November 2026

The following paragraph records the first local delivery before PR #167 merged;
the reconciliation above supersedes its integration and publication status.


Updated the [central dataset list](docs/DATASETS.md) and its
[source-use additions](docs/history/source-inventories/DATASET_UPDATES_2026-11-07.md) on isolated branch
`codex/public-data-inventory-20261107`, based on freshly fetched main `dcee4b6`.
[Audit, scan scope and artifacts](docs/audits/2026-11-07-public-data-inventory/README.md).
The original root checkout and unrelated edits remain preserved.

The tracked-text census records 530 accession identifiers, including metadata,
search leads and aliases; it does not claim 530 utilized cohorts. The local
source/reference census contains 4,181 files / 74.04 GB across 15 cache roots;
the project-root `raw_data/` alone contains 955 files / 34.52 GB in 33 folders.
The original 51-file inventory remains historical and unchanged. Newer DuPage
use is recorded separately at its inspected branch revision, not merged.

Inventory/link checks, required archive/claim checks and 167 unit tests passed
(two environment/platform skips with an explicit writable temporary directory).
Compilation passed. Fifteen published outputs were restored from existing
hash-matched local copies; fourteen frozen checkout files were restored to exact
Git bytes to resolve Windows line-ending mismatches, without semantic changes.
Final validation passed 16,934 repository checks and the unchanged provenance
gate against refreshed main `dcee4b6`; whitespace checks passed. No biological
reruns, source downloads, scientific-status changes, commit, push or merge were
performed. The inventory update is complete locally and remains uncommitted in
the scoped worktree. Future changes to caches or unmerged research require a
new snapshot/reconciliation; no external setting is needed for this update.

## Biological review and executed candidate continuation — 7 November 2026

[PR #167](https://github.com/xorca0711/ravel/pull/167) merged on 7 November at `32ab85e`. Biological review,
source qualification and three experimental question cards are committed.
The [numerical candidate follow-up](Research%20Article/gate3_09_dupage_2015/CANDIDATE_ANALYSIS_RESULT_V1.md)
executed from frozen `8f7fa76`: all four candidate genes and three anchors were
available in the selected Peeters rlog matrix. Tigit/Prdm1/Ccr2 reverse direction
between fresh and cultured gain contexts; Igfbp4 stays lower. No target is
validated, accepted or removed. Two new figures have been visually inspected.
Independent checks passed for 84 source values, 455 contrasts, 35 ranges/sign
records, six figure hashes and the new receipt. Repository validation passed
17,122 checks; refreshed main is unchanged at `dcee4b6`. The final preservation
gate and both GitHub workflows passed for the published results at `0578490`.
All 14 expected new outputs and the receipt match Git byte-for-byte. The original contract-byte
issue was corrected with article-local attributes; frozen pilot inputs and all
historical outputs remain preserved. GitHub identity verified as `xorca0711`.
Results are merged; the validation/revision statements above describe publication. Future biological work requires the protein/response
qualification in the candidate cards. TIGIT animal/source mapping remains unknown;
no wet-lab experiments or scientific acceptance are implied.

## DuPage-first target-screen follow-up — 7 November 2026

Completed the owner-requested DuPage-first exploration; Zhang 2026 is optional.
[Report and proposal](Research%20Article/gate3_09_dupage_2015/TARGET_SCREEN_RESULT.md)
and [four-figure portfolio](Research%20Article/gate3_09_dupage_2015/TARGET_SCREEN_FIGURES.md)
own details. V1 exposed small-RNA-label dominance in poly-A RNA-seq. A frozen
amendment retained v1 and qualified 9,845 coding loci, yielding 32 displayed
candidates. Proposed routes: TIGIT–PRDM1 inducible output, CCR2 localization
versus fitness, IGFBP4 buffering versus compensation. Literature includes
nearest precedent and contrary findings; no novelty or target validation claimed.

Three new frozen contracts/receipts preserve screen v1, annotation v2 and four
figures (PNG/PDF/SVG). Independent arithmetic/annotation checks and plotted-value
checks passed; all four figures visually inspected. Final repository validation
passed (17,058 checks and research gate against refreshed main); details are in
the [validation note](Research%20Article/gate3_09_dupage_2015/TARGET_SCREEN_VALIDATION.md).
Next: qualify candidate protein/output under common activation, then specify
the selected functional perturbation, biological units and feasible precision.
No new RQ/claim grade, independent replication, paid compute, wet-lab work or
external setting change. Local scoped commits only; original frozen evidence
and unrelated work preserved. Refreshed main remains `dcee4b6`.

## DuPage S0–S6 complete within qualified scope — 7 November 2026

One technical chat completed all stage dispositions on the isolated branch
`codex/dupage-stepwise-plan-20261107`; the old root checkout is untouched.
[Current report](Research%20Article/gate3_09_dupage_2015/RESULTS.md),
[ledger](Research%20Article/gate3_09_dupage_2015/STAGE_STATUS.md) and
[validation](Research%20Article/gate3_09_dupage_2015/VALIDATION.md) own details.
S0–S3 ran under four frozen contracts; receipts, arithmetic, PCA/mapping and
figures were checked. S4 was not informative beyond the published broad
loss/gain comparison; S5–S6 completed endpoint/next-question synthesis.

11 retained libraries, 11,614 eligible loci. Low/high genotype RMS ratio 1.087
but 0.812–1.235 under library omission. External chromatin mapping covers 1,180
loci, interaction rho 0.162 (single-gene domains 0.149). Mixed results retained.
Arvey inputs recovered; 2015 supplement/exact Foxp3 sets, mouse/pool identities
and raw functional data remain unresolved. No count/population inference.

Next scientific decision: develop a common-activation HET/KO comparison to
separate regulation within viable lineage-labelled cells from Foxp3 loss and
selective death. Target, precision and laboratory feasibility remain unknown;
this is a proposal, not an accepted RQ. Canonical questions/grades/frozen assets
and Niethamer/D1 gate preserved. Local commits only; no push/PR/merge, external
message, paid compute or wet-lab work. External settings unchanged/unaudited.
Final validation passed against refreshed unchanged main dcee4b6: 17,000
repository checks; 167 tests OK (2 skipped); compilation and provenance gate.
Sandbox test-temp failures were resolved with checkout-local scratch space.

## Historical DuPage S0 checkpoint — 7 November 2026

S0 executed under its frozen contract and passed receipt/source arithmetic checks.
[Current stage ledger](Research%20Article/gate3_09_dupage_2015/STAGE_STATUS.md) and
[S0 result](Research%20Article/gate3_09_dupage_2015/S0_RESULT.md) own details.
23,102 unique gene-labelled spans match across all 12 libraries; 22,997 are OK
in the 11 retained libraries. ENA links 24 runs to 12 libraries; mouse/pool and
pairing identities remain unknown. Descriptive FPKM is eligible; count/population
inference is held. Article XML recovered exact supplement names, but downloads
remain challenged/forbidden; no claim of source-wide absence. Next: frozen S1
adapted reconstruction, then result-guided S2–S6 in this single technical chat.
The temporary separate-chat interpretation was superseded by the owner's latest
instruction. No push, external settings change, claim promotion or wet-lab work.

## Historical DuPage execution authorization — 7 November 2026

The owner requested a separate technical chat in Ravel to launch every planned
Dp1 step, explain progress during execution, and report/adopt justified
between-step adjustments based on actual results. This supersedes the earlier
planning-only scope. It authorizes sequential source qualification, eligible
reproduction/descriptive analyses, qualified inferential or external comparisons,
functional-evidence synthesis and final question development under the existing
AGENTS and contract/runner rules. Conditional steps must receive an evidence-based
execution/hold/not-informative disposition, not forced unsupported analyses.
Necessary local commits of scoped plans, frozen contracts, code and results are
part of compliant execution; push, PR, merge, external messages, wet-lab work,
paid compute and scientific acceptance are not included.

The technical chat will use the existing isolated DuPage worktree and own its
execution files and PROGRESS updates. The originating chat monitors and explains
stage results and adjustments. It does not run a competing analysis. Preserve
the original plan and all outcomes; substantive changes use prospective versioned
amendments and explicit exposure records.

## Historical DuPage reading review and plan — 7 November 2026

Owner reading is complete. The [Dp1 package](Research%20Article/gate3_09_dupage_2015/README.md)
connects the annotated published paper, private reading notes, verified GSE58998
file structure and bounded current literature to a seven-step biological plan.
The source has 12 libraries but 11 retained samples (2/3/3/3); merged FPKM is
four condition estimates, and the archive contains per-library FPKM, not counts.
The plan distinguishes state-associated regulation, chromatin consistency,
identity retention, survival and functional tissue control. Dp1-P01 is article-local;
all 33 canonical questions, frozen evidence and the Niethamer/D1 gate are preserved.

Work is isolated on `codex/dupage-stepwise-plan-20261107` from fetched main
`dcee4b63e11abd27fe2bbc679993b288e913565e`; root-checkout edits are untouched.
No numerical analysis or Notion write was performed. The separate 2015 supplement
was not recovered through the attempted publisher/archive routes. Next: qualify
sample/pool/pairing and feature identities under Dp1-S0, then choose descriptive
FPKM reconstruction or a separately qualified count-based route. Exact external
chromatin references and raw functional data remain dependent-stage holds.
Validation passed: 16,906 repository checks; 167 tests completed (two skipped);
Python compilation, claim/archive verifiers and the research provenance gate
against refreshed unchanged main `dcee4b6`. Fifteen missing hash-locked published
outputs were restored (16 verified); fourteen historical files needed exact HEAD
bytes restored after newline-only checkout drift. They have no content diff;
Git may still report stat/line-ending dirtiness under `core.autocrlf=true`.
All canonical question/guide/contract/receipt records, existing article candidates
and roadmap gate rules are unchanged. Only Dp1-P01 and paper-9 navigation/status
were added or updated. Work remains local and uncommitted; no push or PR was made.
External branch-protection settings and scientific acceptance were not changed
or audited.

## Topic navigation and architecture review — 4 November 2026

Applied the owner's overlapping-topic navigation across all 33 RQs and 18 paper
packages, on `codex/topic-navigation-20261104` from merged main `3f70489` (PR #165).
The [topic map](docs/guides/RESEARCH_TOPICS.md) and collection tag columns keep biological
scope separate from current evidence and reading/execution status. Twelve RQs
missing from the earlier topic routes are included. Current-status links no
longer route through historical package ledgers; stale A15 registration and
October-current wording are clarified. A16 is correctly tagged as epithelial.
[Architecture findings and validation](docs/audits/2026-11-04-topic-navigation/README.md).

The physical layout remains 33 RQ homes plus two supporting workspaces, and 18
paper packages plus a cross-study module and source archive. No evidence paths,
owner README/context/figure bytes, hypotheses, registry, roadmap or governance
are changed. Existing dirty review worktrees are preserved. The 854 focused
coverage/preservation checks, repository link/artifact validation and provenance
gate against refreshed main passed. There are no remaining navigation/provenance
holds in this scope. This documentation work starts no biological analysis queue.
The owner subsequently authorized commit, push and a PR for this reviewed scope.
Publication uses `X:/GitHub/ravel/.worktrees/topic-navigation-20261104`; the PR
records its published head and remote checks. Earlier local/uncommitted handoff
statements describe the pre-publication checkpoint. Merge is a separate decision.

## RQ restructuring publication — 4 November 2026

The owner authorized commit, push and a PR for the reviewed all-33 restructuring
and validated fixes. Publication uses the isolated branch
`codex/rq-reasoning-restructure-20261104`, with current main `acefbced` integrated.
The original C: review worktree remains preserved. The reviewed screening
dependencies missing from main are retained in separate commits so result links
and frozen provenance remain usable. [Integration scope and validation](docs/research_reviews/2026-11-04-portfolio-reasoning-restructure/PUBLISHING.md).
Restructuring/fixes are committed at `0bb57ef`; reviewed dependencies are in
`57f6dea`, following the main reconciliation at `1b7049c`. Fresh isolated-tree
validation passed 16,450 repository checks, 170 unit tests (one Windows skip),
required archive/claim checks and the research gate against `acefbced`. Fourteen
historical checkout files needed their unchanged Git bytes restored to match
frozen hashes; no scientific source or validator was changed. All 255 pending
source-file contents were preserved during export.
No new biological analysis or policy change is introduced by publication, and
the resulting PR is not authorized for automatic merge. Earlier no-push and
uncommitted statements below describe their original review checkpoint.

## Portfolio reasoning restructuring — 4 November 2026

**Follow-up findings validated and corrected.** The owner's requested recheck
found A9's comparison already proposed in the earlier biological-link map; the
defect was its omission from current owner arguments. That connection is restored.
A3's ambiguous axis phrase now states only the measured RNA restriction. Seventeen
dossier preambles and the historical ledger now distinguish current work from
dated package status. [Validated scope and repairs](docs/research_reviews/2026-11-04-portfolio-reasoning-restructure/FOLLOWUP_REVIEW.md#validated-scope-and-repairs).
This does not establish a new mechanism, nominate a target, or mean that every
RQ has a fully developed next experiment. The prior coverage milestone remains
valid; its blanket substantive-completion wording was qualified. No biological
run or hypothesis change was made. Fresh validation passed **16,449 repository
checks** and the provenance gate against refreshed main `acefbced`; 224 protected
sections, 36 assets and all 33 registered hypothesis/image pairs are preserved.
The three focused corrections are complete, with scientific unknowns retained.
Raw evidence and unrelated local work remain preserved; changes are uncommitted.

The owner approved the cross-chat direction after reviewing this coordinator's
explanation, including useful new/versioned figures. A fresh technical chat,
**Ravel RQ reasoning — A5 pilot and rollout**
(`01a1a468-11ec-7533-bc5c-3b82d00c7b3c`, local), completed its delegated queue.
[Approved plan, all-33 work order and ownership](docs/research_reviews/2026-11-04-portfolio-reasoning-restructure/README.md).
The purpose is to expose defensible question → comparison → result → changed
interpretation → next-decision reasoning, including negative/diagnostic findings.
No mandatory target count or causal discovery is imposed. Registered hypotheses,
figures and frozen evidence remain preserved; substantive changes are separate
proposals. This task does not restart old numerical queues or request push/merge.

The authoritative research worktree remains `codex/tool-assisted-screening-review-20261103`
at `0b67a80`, with no upstream and pending reviewed local research. The saved
project root `X:/GitHub/ravel` was verified at older `78320a1`; all edits use this
worktree. All 33 README/context/dossier narratives have completed scientific and
editorial cross-review. [Coordinator review and batch evidence](docs/research_reviews/2026-11-04-portfolio-reasoning-restructure/COORDINATOR_REVIEW.md).
The [all-33 rationale assessment](docs/research_reviews/2026-11-04-portfolio-reasoning-restructure/RATIONALE_ASSESSMENT.md)
distinguishes supported findings, exploratory leads, negative/measurement
diagnostics and untested proposals without treating uncertainty as random noise.
Collection navigation and the current register/architecture pointers are aligned.
Existing measured figures were reused with bounded captions; no new images or
biological runs were needed. Registered hypotheses, illustrations and frozen
evidence remain unchanged. Final validation passed **16,391 repository checks**
and the provenance gate against refreshed main `acefbced`; all 33 registered
hypothesis/image pairs, required opening headings and visible rationale sections
passed the scoped preservation check. [Validation record](docs/research_reviews/2026-11-04-portfolio-reasoning-restructure/COORDINATOR_REVIEW.md#final-integration-validation).
Biological holds remain question-specific and do not imply unfinished editorial
work. No commit, staging, push or merge was performed for this task.

## Research skills and plugin audit — 4 November 2026

Inventoried 212 SciAgent skill files and 95 recently modified AI/ML skill files;
reviewed selected research workflows and live connector capabilities. The
[usage review](docs/research_reviews/2026-11-03-tool-assisted-screening-review/NEW_SKILLS_USAGE_REVIEW_2026-11-04.md)
maps useful annotation, interaction, motif, multiomics and figure tools to current
biological decisions. Generic autonomous-pivot and always-mechanistic instructions
must not override repository governance. Workbench's local runtime currently
discovers no workflow controller; existing Python research runs remain separate
and unaffected. Package metadata is recorded, not asserted as tested readiness.
No installation, external figure job, new analysis or governance change followed
from this audit. The technical chat received the usage boundaries.

A3 (`43f633f`) and A27 (`0b67a80`) now pass independent numerical, visual and
biological report review: 374 and 358,840 reconstruction checks respectively,
zero numerical discrepancy, 33 verified hashes and 84 report checks. All three
figures passed. [Review and exact limits](docs/research_reviews/2026-11-03-tool-assisted-screening-review/COORDINATOR_REVIEW.md).
Owner-context synthesis is now complete and reviewed across A3/A27 READMEs,
literature contexts, dossiers and the DY1-P02 source connection; both result
reports link the review. The Pparg trajectory wording and DY1 inference limit
are corrected. All 194 synthesis/report links resolve; protected framing and
registered illustrations are preserved. Both receipt verifications and the
provenance gate against main `acefbced` pass. A3/A27 join A5/A31 as complete
reviewed bounded branches; broader unresolved biological questions remain explicit.
The three audit/status documents passed 74 local-link checks, and the
repository validator passed 15,931 checks; no biological analysis was rerun for
this documentation audit. These status updates supersede prospective wording below without
claiming A3 coordinator acceptance.

## Authorized restart after guidance merge — 4 November 2026

[Agent-guidance PR #164](https://github.com/xorca0711/ravel/pull/164) merged into
main as `acefbced` after both remote CI workflows passed. Its isolated three-file
change passed 46 local governance tests, 15,328 repository checks, local links
and the provenance gate. A fresh Windows checkout needed exact existing Git
bytes restored for 14 newline-only hash mismatches; no scientific content changed.
The research checkout uses the merged guidance, and the existing technical chat
confirmed restart under the owner's explicit instruction. Earlier halt records
below are historical; all modified/untracked research evidence remains preserved.

A5's approved branch is complete: exact source-map review, frozen numerical
display (`53820f0`), rendering-only correction (`e076aeb`), independent numerical/
visual/report review, and current README/context/dossier synthesis. All 27,324
independent numerical checks passed (maximum discrepancy 3.553e-15 pp); 85 local
links and preserved framing-marker contents passed final synthesis checks.
The result narrows toward junction/polarity-associated RNA with selected matrix
context, retaining heterogeneous signaling/matrix members and negative original
transport means. No assembly, maturation, repair-function or independent-replication
claim follows. [Result and figures](RQ_Specified/Retired/A5_developmental_programme_reuse/reports/FEATURE_CONTEXT_DISPLAY_V1_RESULTS.md)
· [Coordinator review](docs/research_reviews/2026-11-03-tool-assisted-screening-review/COORDINATOR_REVIEW.md).

A3's recovered source/methods passed bounded review and report biological
replication, but exact preparation/batch sharing and control harvest alignment
remain unknown. The SI identifies Salmon counts, so actual count/estimate
semantics must be qualified rather than imposing a raw-integer-only rule. The
six-library RNA-context specification has now passed exact source/hash/mapping
review and is cleared for frozen descriptive execution; numerical/visual/report
review must precede current A3/DY1 synthesis. A27's 13,332-row source/annotation
join passed independent review; the next bounded qualification covers CD8 label
construction and per-mouse/state chain eligibility before choosing clone
conventions and an endpoint. Its versioned 354-row receptor-only mouse-metadata
correction passed independent review; those cells remain outside RNA-state
denominators. The exact nominal-source-code concentration proposal is now cleared
for prospective frozen execution, with single-pair primary/complete-set sensitivity,
full support/NA reporting and no aging or independently defined state-redistribution
claim. A3/A27 numerical, visual and report review must precede synthesis updates.
Reuse reviewed A31; A8/A9 still need an explicit biological decision before a
new run, and A12 remains coordinator-owned. Each further comparison must follow
what the preceding result narrowed, with exact dependent holds.

Integration remains coordinator-owned. PR #163 merged into its former stacked
branch, not main; its research content is retained on this continuation and must
be explicitly reconciled in the later research PR. Do not reset, stash or clean.

## Historical owner-requested halt — 4 November 2026

Research execution, annotation expansion and source searches are halted at the
owner's request while agent reasoning flow is reframed. Prior continuation
instructions are superseded. [Preserved current-state handoff](docs/research_reviews/2026-11-03-tool-assisted-screening-review/HALT_HANDOFF_2026-11-04.md)
distinguishes reviewed A31 results, reviewed A5 source preparation, incomplete
source joins/proposals and the unstarted jobs. All existing modified/untracked
artifacts remain in place; no commit, push, merge, reset, stash or cleanup was
performed for this halt. Both chats confirmed no active owned scientific process.
The targeted compressed TCR download finished during halting; no decompression,
barcode join or repertoire calculation followed. The latest A5 feature map is
saved but unreviewed. Do not resume scientific work without the owner's new
direction. Earlier research checkpoints below remain historical;
instruction-only updates do not resume that queue.

## Agent instruction revision — 4 November 2026

The owner subsequently requested changes to the repository's agent instructions
to prevent recurrence of analysis accumulation without biological narrowing.
[AGENTS.md](AGENTS.md#biological-screening-and-question-progression) and the
[decision workflow](docs/governance/AGENT_DECISION_WORKFLOW.md#screening-as-question-development)
now connect starting evidence, the next unresolved comparison, informative
outcomes and the next step after a result. They preserve legitimate descriptive/
replication work, informative partial screening and existing execution safeguards.
At the owner's follow-up request, they also add task-specific skill/connector
selection, live availability checks, provenance and appropriate fallback routes.
This authorization is for instruction work only; the research halt remains in
effect. No RQ, frozen evidence, validator, contract schema or claim grade was
changed. Agent wording/compatibility review covered legitimate replication,
partial descriptive screens, mixed results, tool availability and the active
halt. The 46 existing governance tests passed with normal temporary-directory
access after sandbox temp-file permissions prevented the first attempt.
Repository validation passed 15,808 checks and the research gate passed against
refreshed `origin/main` (`99670da`). The final tool-guidance additions passed
targeted local-link/anchor and whitespace checks; unchanged tests were reused.
These instruction edits are saved locally and remain explicit policy-review
material for integration. No commit, push or merge was performed.

## Tool-assisted screening review — 3 November 2026

Reviewed the seven latest screening implementations/results, the full 22-owner
disposition and all 33 RQ dossier boundaries against available source,
annotation, Scanpy and NGS tools. [Review and stepwise plan](docs/research_reviews/2026-11-03-tool-assisted-screening-review/README.md).
The owner clarified screening as progressive biological hypothesis narrowing,
using Cardoso's cell-state/signaling/recipient/feedback sequence as an example.
[Prospective amendment](docs/research_reviews/2026-11-03-tool-assisted-screening-review/BIOLOGICAL_SCREENING_AMENDMENT_V1.md)
and [RQ folder diagnosis](docs/research_reviews/2026-11-03-tool-assisted-screening-review/RQ_FOLDER_DIAGNOSIS_V1.md)
record the change. All 33 README organizing sections/structures were inspected;
the main gap is synthesis of biological progression, not directory ownership.
The existing technical chat prepared the 22-owner biological-link map; detailed
per-job review precedes further numerical work. A8/A9 unstarted runs are held for a biological decision;
A5 source annotation now covers all 99 members. Coordinator review cleared the
metadata preparation but found that broad GO associations redefine the prior
regulatory group. The original-role crosswalk and source-grounded architectural
remodeling comparison are now reviewed in principle; the exact exhaustive feature
map/display specification remains required before its freeze. It will reuse
immutable member estimates without a new architecture score. A3/A27 source
intakes found partial temporal and paired RNA/TCR leads. Coordinator review
requested one bounded check of the linked RNA sample/count identities and
VDJ-specific public products before closing those source dispositions; no new
RNA or repertoire outcome was calculated.

A31's conditional partner run completed under freeze `6b1fe38`; independent
arithmetic, biological-report and figure review passed. Partner context remains
source-dependent, with no uniform receptor architecture or functional claim.
[Execution review](docs/research_reviews/2026-11-03-tool-assisted-screening-review/COORDINATOR_REVIEW.md).
[A12 intake](docs/research_reviews/2026-11-03-tool-assisted-screening-review/A12_SOURCE_INTAKE.md)
located 75 cell-level count stores and annotation files on X:; state evidence
and the next candidate-discriminating comparison remain unresolved.
Follow-through is isolated on `codex/tool-assisted-screening-review-20261103`
from `300a184`. Main refreshed to `99670da` (PR #162 merged); its tree equals
`f54ad29`, already contained in this branch, so no new scientific content needs
reconciliation. Next: review the technical
biological-link mapping, finish A5 source-role qualification, and approve only
exact new comparisons that could change a named biological inference. No bulk
RQ rewrite, claim promotion or new PR has occurred in this continuation.

## Full primary/moderate screening sequence — 3 November 2026

All 22 owner plans (21 canonical RQs plus Wg-P06) have reviewed rationale,
ordered steps and final dispositions: seven new numerical screens, fourteen
reused completed screens and the A14 source intake.
[Coverage and implications](docs/research_reviews/2026-11-03-full-priority-screening/README.md)
· [Independent review](docs/research_reviews/2026-11-03-full-priority-screening/COORDINATOR_REVIEW.md).
A3, A5, A12, A31, A9, A8 and A27 passed independent numerical and biological
report review. A8 retains 34 supported/106 unsupported module contrasts;
A27 retains all four unsupported main naive/effector age contrasts. Focused
RNA context survives some screens, but no uniform regulatory programme,
functional receptor response, causal repair or redistribution mechanism is inferred.

All owning README/context/dossiers and Wg-P06 entrypoints are reconciled.
A14 still lacks Fig7E preparation-level qPCR values and experiment/condition
mapping in the checked attachments. Each remaining biological limit and
reopening condition is retained in the plans/ledger. No human scientific
acceptance or claim promotion is implied.

Work is isolated on `codex/full-priority-screening-20261103`, from `f54ad29`.
Last refreshed main is `445a0ca`; PR #162 remains open on its original branch.
Larger runs executed at `X:/GitHub/ravel_execution/full-priority-screening-20261103`
because C: lacks matrix-copy capacity. Relative input hashes and runtime gates
are unchanged; compact verified outputs returned to this authoring checkout.
Existing source/annotation/literature tools suffice; no plugin was installed.
Integration checks passed: 15,650 repository checks, all seven receipts,
required archive/claim checks, and 170 distinct tests with one host-specific
symlink skip. [Validation details](docs/research_reviews/2026-11-03-full-priority-screening/VALIDATION.md).
Reviewed results are committed at `9cab415` and published in
[PR #163](https://github.com/xorca0711/ravel/pull/163), stacked on still-open
PR #162. No merge was performed. Initial remote repository checks passed;
governance identified nine CRLF-bound configuration checkout mismatches.
Exact-path checkout rules restore the recorded bytes; contracts and outputs
are unchanged. Current remote CI status is tracked in PR #163. No scientific analysis step remains
queued, only the documented measurement holds.
No frozen output or governance rule has been changed.

## Remaining public-reference screening reviewed — 3 November 2026

The existing technical chat completed the available A12-adjacent ERBB RNA
reference, reusing A19's public-source intake. Missing cell-state labels narrowed
execution to one fresh HTII-280-sorted preparation; the broader state comparison
remains unestimated. Operational QC retains 11,352 barcodes: ERBB4/ERBB2
detection is 13.65%/13.46%, with both in 2.03%. This is a preparation-level RNA
reference, not receptor function, state selection or an IL-1 result.
[Results and corrected figure](RQ_Specified/A12_recipient_context/reports/ERBB_SORTED_RESULTS_V1.md).

The [coordinator review](docs/research_reviews/2026-11-03-primary-candidate-literature/REMAINING_SCREENING_REVIEW.md)
records original-matrix R/Python agreement, 68,488 independent table checks and
visual review. Freeze `5daa3de` owns the numerical work; `1c39f57` corrects only
the figure legend; `89dd772` verifies unchanged configuration provenance after
an initial asset-registration gate failure. All three receipts verify. Final
checks passed: 15,317 repository checks, changed-asset research gate against
refreshed main `445a0ca`, 170 unit tests (one skipped), compilation, claim and
required archived-evidence checks. No biological rerun or validator change.

This reviewed follow-through extends [PR #162](https://github.com/xorca0711/ravel/pull/162)
on `codex/a32-resolution-screen-20261103`; the PR owns live CI status. A32's
completed outputs remain frozen. Lin reproduction, A31 and Wg-P06 still need
their [specific missing inputs](docs/research_reviews/2026-11-03-primary-candidate-literature/HOLD_RESOLUTION_OPTIONS.md).
Next: PR review and those external source/measurement requirements. No merge,
author contact or controlled-access application occurred; request drafts remain
private and unsent.

</details>

<details>
<summary>3 November · Question screening and supporting evidence</summary>

## A32 public resolution follow-through reviewed — 3 November 2026

The approved GSE234197 screen recovered 45,311 cells and 36 mouse identities,
then completed 88 of 306 planned RNA contrasts; 218 remain explicitly
unestimated. Sparse epithelial/later fibroblast support required narrowing to
myeloid comparisons and young D14 fibroblasts. Source-labelled AM2/AM3 in early
injury carry the useful Arg1 RNA population lead; their PBS comparisons remain
unsupported. Late AM1 Arg1 is only 2-5 UMIs per injured mouse, not a maintained
programme. [Results and three measured figures](RQ_Specified/Retired/A32_myeloid_arg1_matrix_epithelial_recovery/reports/RESOLUTION_CONTEXT_RESULTS_V1.md).

The [coordinator review](docs/research_reviews/2026-11-03-primary-candidate-literature/A32_COORDINATOR_REVIEW.md)
records independent metadata/arithmetic checks, native-R original-matrix
verification and visual review. Original Speth access and A32 joint functional
holds remain. Metadata/expression freezes are `7132cc0`/`f63050d`; no frozen
results, governance, canonical hypothesis or scientific acceptance changed.

The owner merged PR #161; this follow-up uses `codex/a32-resolution-screen-20261103`
from main `445a0ca`, preserving the earlier hold-resolution notes. The existing
technical chat `01a1a00c-8680-7fd2-a7ea-4bf804005da8` executed the work.
Lin, Hamanaka and Speth request drafts are private local files and remain unsent.
Validation passed: 15,249 repository checks, research gate against refreshed
main `445a0ca`, 170 unit tests (one skipped), required archived-evidence checks
and both receipt verifications. The reviewed deposit is committed as `3740df1`
and published in [PR #162](https://github.com/xorca0711/ravel/pull/162); the PR
owns live CI status. Next: PR review and the specific missing measurements or
source access recorded in the hold-resolution note. No merge or author contact
was performed.

## Hold-resolution assessment — 3 November 2026

Historical checkpoint; the reviewed follow-through above supersedes its
unexecuted-candidate and integration status.

The owner asked how to reopen the four remaining primary-screening holds.
[Concrete routes](docs/research_reviews/2026-11-03-primary-candidate-literature/HOLD_RESOLUTION_OPTIONS.md)
separate recovery of existing data from missing functional measurements.
Lin HRA009633's public page now loads: sequencing is controlled access under
HDAC001467. Speth GSE328925 remains private with 1 May 2027 scheduled release.
Public GSE234197 is a new candidate for an A32 resolution-context screen;
its expression and hashing files are listed, not yet inspected or analyzed.
Next: inspect that candidate's compartments/mouse mapping, and prepare focused
Lin/Wg-P06 data requests if the owner chooses outreach. A31 still needs a direct
response measurement. No contact, access application or numerical run occurred.
Main was refreshed and remains `115f3c5`; prior PR #161 CI passed at `85ccb8f`.
This follow-up is a documentation/source-access update; frozen evidence is intact.
Validation passed: 15,217 repository checks, the research gate against
`origin/main` and all six local links in the new note. These follow-up notes
remain uncommitted; PR #161's previously published analysis is unchanged.

## Reviewed screening published in PR #161 — 3 November 2026

The [coordinator review](docs/research_reviews/2026-11-03-primary-candidate-literature/COORDINATOR_REVIEW.md)
accepts the two new screening deposits for integration at their descriptive
scope, preserving all four specific limits. Independent table arithmetic, both
figures, source-hold evidence and the exact-file portability rule were checked.
The technical validation suite is reused; no numerical rerun was needed.
Main was refetched after handoff and remains `115f3c5`. GitHub identity was
verified as `xorca0711`. The owner authorized commit, push and an overall PR;
the reviewed integration is committed as `a11267a` and pushed on
`codex/rq-evidence-trajectory-audit-20261103`.
[PR #161](https://github.com/xorca0711/ravel/pull/161) includes the earlier
trajectory/cut-or-fill work, article hygiene and portfolio methods panel.
Next: PR review and the exact scientific inputs recorded in the six-job ledger.
No merge, new scientific acceptance or automatic follow-up was performed.

The first published CI found an older full-file `.gitattributes` hash dependency
and one ignored A25 compressed output missing from Git. The original attribute
bytes were restored and the receipt-matching output was added explicitly;
[correction record](docs/research_reviews/2026-11-03-primary-candidate-literature/COORDINATOR_REVIEW.md#ci-packaging-correction).
Numerical outputs and scientific validation rules were not changed.

## Literature-informed biological screening — 3 November 2026

Two actual numerical comparisons completed under freeze `94f6efb`:
[A5 named features](RQ_Specified/Retired/A5_developmental_programme_reuse/reports/DESTINATION_SCREEN_V1_RESULTS.md)
show mixed transitional identity RNA, with Klf4/5 above activated AT2 but no
single destination assignment (24 primary mice; ten common reference mice).
Basal support remains below floor; this panel does not explain the fixed Guo result.
[DY1 six-target reference](Research%20Article/gate4M_04_damani_yokota_2026/rq_discordance/IDENTITY_TARGETS_V1_RESULTS.md)
shows co-increased Irf4/Pparg RNA under WT IL4 and heterogeneous mapped-region
point differences; no NAM mechanism or replication/refutation of alveolar IL13.

The [six-job ledger](docs/research_reviews/2026-11-03-primary-candidate-literature/EXECUTION_LEDGER.md)
records receipts, adverse results and exact holds. Lin source reproduction lacks
recovered preparation-level values/map; Speth's cited GEO series is currently
private until 1 May 2027 despite its public-data statement. A31 and Wg-P06 retain
their specific missing functional/linkage measurements; old extractions were not
rerun. Relevant primary texts/supplements and source hashes are recorded.

Both receipts and independent arithmetic checks pass; the coordinator reviewed
both reports and figures. Refetched main stayed `115f3c5`. Final validation passed:
15,199 repository checks, research gate, 170 unit tests (one skipped), compilation
and all required evidence checks. The ledger records exact immutable empty-field/
log-whitespace exceptions and the one-file line-ending preservation rule.
No canonical hypothesis, frozen prior evidence, governance or acceptance changed.
Only the narrow pre-execution commit was made; all results remain for review.
The coordinator owns overall commit, push and PR. Next: review/integrate the
returned reports and exact holds; no execution job or rescue analysis remains.

## Recent literature for biological target screening — 3 November 2026

The [reading map](docs/research_reviews/2026-11-03-primary-candidate-literature/README.md)
connects eight newly located primary papers to A3/DY1-P02, A5, A12 and A32,
and distinguishes the already-reviewed direct context for A31 and Wg-P06.
The main additions are IRF4-associated loss of macrophage PPARgamma identity,
epithelial maturation versus airway diversion, ERBB4-dependent identity stability,
and the separation of ARG1-positive repair states from ARG1 catalytic effects.
Queries, publication versions, exact available locators, the Lin Fig. 3m
correction and partial-access limits are recorded. No numerical analysis or
canonical hypothesis/priority change was made. Next: complete figure/methods
reads for an adopted candidate, then synchronize its context/dossier/README
before specifying a new analysis. Fetched main remained `115f3c5`; no push.
Repository validation passed (15,115 checks), the research gate against
`origin/main` passed, and all eight local links in the new review resolve.
Biological analyses were not rerun for this documentation-only update.

## Reviewed results committed; article/RQ screening — 3 November 2026

Owner-requested result commit: `fe0316c`, following the three scoped freeze
commits. All reviewed audit/result/run deposits and owning-page updates are now
committed. Refetched integration base remained `115f3c5`; nothing was pushed.
Staging exposed cosmetic trailing spaces in two immutable Matplotlib SVGs;
their original hashes were preserved and the exact whitespace exception is
recorded in the technical ledger. Other staged files passed whitespace checks.

The [new assessment](docs/audits/2026-11-03-article-rq-screening/README.md)
covers all 33 RQ homes and 20 article directories (18 study packages, one shared
module and one archive), using current ledgers before historical plans. Useful
next qualifications are A30 archival identity reconstruction, A26/A27 receptor
recovery, A6 fixed donor/state support and the acquired Nb1 external source.
All six raw A30 inputs exist in the main checkout cache, but hash/runtime and
membership reconstruction are not yet qualified. No old analysis was replayed.

Three primary GEO text records were recovered: GSE275967 and GSE155005 do not
supply the existing independent age/paired-organ comparison; GSE129605 confirms
the prior day-11 design without resolving its animal/state map. GSE165088,
GSE292440 and GSE300399 refreshes timed out after the sandbox DNS failure was
addressed. Source absence is not inferred. Exact queries, hashes, coverage and
per-RQ next conditions are in the starting-point assessment.

Hygiene corrects Yadav's stale unrun status in both roadmap views; adds missing
article-gallery navigation; links A25's completed comparison ahead of the Nb5
unrun checkpoint, P09/A31 and Wg-P06's later work; and makes the A17/A25 measured
figures discoverable from the RQ index. At the owner's subsequent request,
the root README now excludes the Weft pilot description and shows six existing
reviewed method examples in a two-column portfolio panel: UMAP, patient-paired
expression, CUT&Tag, enrichment, spatial RNA and paired RNA/accessibility.
LinkedIn media were inspected only as a style reference; current repository
evidence determined the selection. The [curation record](docs/audits/2026-11-03-article-rq-screening/PORTFOLIO_FIGURE_SELECTION.md)
links every unchanged asset and its current caption. The structure document
records this bounded showcase; full galleries remain with their analyses.
Existing frozen paths, canonical IDs,
hypotheses, schematics, claims and research governance are preserved.
No new numerical analysis, chat dispatch, account setting, message, PR or merge.
Next technical work is qualification, followed only by a newly frozen eligible
analysis; spent same-input rescue branches remain closed. Documentation
validation passed **15,106 repository checks**, the research gate and whitespace
checks. A local GitHub-style layout preview showed all six images loaded and
the complete two-column panel; this was a local rendering, not a GitHub-page
verification. The first preview attempt was sandbox-blocked; a loopback-only
server exposing just the preview and six images resolved it. Refetched
`origin/main` remained `115f3c5`. The numerical test/receipt evidence from the
reviewed result commit was reused. No biological analyses were rerun for these
edits. The scoped documentation/portfolio commit contains these updates;
nothing was pushed. No required analyses remain in this curation task.

## Coordinator review of technical results — 3 November 2026

The separate technical chat is complete and idle. The review chat has now read
all five result reports and checked the key implementation/output boundaries;
its [interpretation review](docs/audits/2026-11-03-rq-evidence-trajectory/TECHNICAL_STATUS.md#coordinator-interpretation-review--3-november-2026)
distinguishes A25's mixed empirical prediction result, A17's conditional synthetic
identifiability result and the three completed source/join qualifications whose
downstream analyses remain held. A25 does not establish a distinct middle-age
state; A17 does not establish actual detection bias or empirical model equivalence.
Technical validation was reused without rerunning biological analyses. No new
claim grade, human acceptance, push, PR or merge; enabling inputs remain those
in the ledger. Next work requires those inputs or an independently justified
prospective amendment, not rescue fitting on the unchanged evidence.

## Cut-or-fill technical execution — 3 November 2026

All five bounded packages now have executed research-runner receipts in the
[technical ledger](docs/audits/2026-11-03-rq-evidence-trajectory/TECHNICAL_STATUS.md).
A25 completed a male-cortex whole-mouse-held-out comparison: gain over endpoint
mixture in both middle mice, but mixed gain over flexible continuous age; no
distinct-state claim. A17 completed a new probability/observation qualification:
unknown detection admits equivalent observed laws, so empirical mechanism
selection remains held pending justified ascertainment and model domains.
A5 refreshed primary sources successfully but still lacks the mouse/state map;
A12's new candidate has only five paired nonimmune-inclusive capture opportunities
and an unrecovered author-row map; A30's saved states have no barcode join.
Exact holds, source coverage, code/input hashes, results and adverse outcomes are
linked in the ledger. A17/A25 figures are embedded in their owning RQ homes.

Freeze commits are `bad95f6`, `5a792bc` (figures) and `750f7bb` (A12 source).
Prior dirty audit work, old pipelines and source evidence were preserved; no push,
PR, merge, external message or account setting change. Scientific acceptance is
unassessed. Validation passed: 15,008 repository checks, research gate, 167 unit tests
(2 skipped), all seven receipts and whitespace/preservation checks.
Next actions are the exact package-specific enabling inputs above, not another
rescue fit on unchanged evidence. No execution job remains running.

## Technical execution chat launched — 3 November 2026

At the owner's request, a separate local technical chat was created:
`01a19fa0-97c0-7011-826c-320f94a73809`. The app confirmed an active turn;
creation is not evidence of an analysis result. Its assignment is to execute
the five conditional packages in the
[cut-or-fill plan](docs/audits/2026-11-03-rq-evidence-trajectory/CUT_OR_FILL_PLAN.md):
A5 source qualification, A17 recoverability, A25 held-out model comparison,
A12 independent fixed-procedure replication and A30 measurement qualification.
Each must finish with verified evidence or a specific evidenced limitation.

The technical chat was directed to use this existing review checkout on
`codex/rq-evidence-trajectory-audit-20261103`, preserve the 38 modified Markdown
files and five untracked audit files, and freeze only its new analysis assets
before numerical runs. The review chat retains result review; no push, PR or
merge was requested. The technical execution ledger will be
`docs/audits/2026-11-03-rq-evidence-trajectory/TECHNICAL_STATUS.md`.
No numerical result is asserted at launch. Next: verify input qualification,
then inspect new contracts, receipts, outputs and exact hold reasons.

## Cut-or-fill follow-through — 3 November 2026

The owner requested an action structure for the trajectory audit's concerns.
The [cut-or-fill plan](docs/audits/2026-11-03-rq-evidence-trajectory/CUT_OR_FILL_PLAN.md)
now covers all 33 RQs with the unsupported affirmative claim, smallest useful
fill, stop rule and reopening evidence. All 33 current READMEs link their row
and display the claim boundary without changing the organizing hypothesis or
figure. Existing scientific dossiers already carry the key A11/A25/A30
corrections; no duplicate correction report or new RQ folder was created.

Five conditional packages cover A5 source-qualified fixed-component transfer,
A17 recoverability before fitting, A25 held-out model comparison, A12 independent
fixed-procedure epithelial replication and A30 measurement qualification. None
is a frozen or executed numerical contract. Repeated rescue fitting/scoring on
the spent A0/A10/A11/A13/A22/A23 inputs is excluded from this follow-through;
their questions and negative evidence remain. Functional/linkage questions need
their named measurements, not substitute RNA scores. The direct GEO refresh
failed to recover an A5 map; no new source eligibility is claimed.

Implementation identified a remaining current A29 overclaim: the pool
measurement was described as the single mechanism discriminator, with an
assumed small addition to shared cultures. Its README, literature context and
dossier now withdraw that interpretation and unqualified readiness language.
The registered working hypothesis, source results and illustration are unchanged.

Existing local audit work is preserved on
`codex/rq-evidence-trajectory-audit-20261103`; refreshed main remains `115f3c5`.
The first documentation check found 33 unsupported inline table anchors; they
were replaced by standard question headings without changing the validator.
Validation passed after correction: all 33 decisions and README notes, original
text preservation with the documented A29 exception, 1,160 local links, 14,889
repository checks, the research gate against unchanged refreshed `115f3c5`, and
whitespace checks. Registry bytes and the A29 working hypothesis are unchanged.
Exact next actions and unresolved source/model/measurement choices are in the
plan; no numerical run, external setting change, commit or PR was made.

## RQ evidence and hypothesis trajectories — 3 November 2026

The [all-33 audit](docs/audits/2026-11-03-rq-evidence-trajectory/README.md)
compares first registered wording with current dossiers, corrections, numerical
reports and recent article connections. Its editorial assessment identifies
8 questions with bounded empirical narrowing, 11 whose main progress is a
useful limit/negative diagnostic, and 14 with the decisive current comparison
untested. These categories are not claim grades or human acceptance decisions.
A5 and A31 provide the clearest component/candidate narrowing; A11's capacity
control, the corrected Compass sign and A30's support restrictions limit earlier
affirmative interpretations. Historical framing drift is documented without
attributing every stalled question to AI.

All hypotheses, registry records, figures, source artifacts and frozen analyses
remain unchanged. No biological run was performed. The audit records exact
per-question next decisions and data limits; no new source access, laboratory
capability or external setting was established. Work is on
`codex/rq-evidence-trajectory-audit-20261103`, based on merged PR #160 (`115f3c5`).
Validation passed: 33-question/origin coverage, 373 local links, 14,796 repository
checks, the research gate against freshly fetched unchanged `115f3c5`, and
whitespace checks. The [validation record](docs/audits/2026-11-03-rq-evidence-trajectory/VALIDATION.md)
distinguishes saved-evidence inspection from numerical reproduction. The review
is saved locally, uncommitted; no PR or external settings changed. Exact next
steps are the missing discriminator or source qualification in each audit entry;
no new numerical analysis or automatic portfolio retirement is proposed.

## Uniform RQ homes and reading order — 3 November 2026

All 33 canonical RQs now have one home under [RQ_Specified](RQ_Specified/README.md).
Every README begins with **Organizing Biological Q**, then **Literature context &
visual hypothesis**, followed by evidence and next steps. Seven new homes cover
A3, A4, A6, A7, A9, A17 and A18; each has local context, planning navigation and
the unchanged reviewed matte figure. Central dossiers retain the full scientific
argument. The live gallery is now under the RQ collection; dated guide/context/
gallery paths remain compatibility pages. Shared and paper-owned evidence stays
at its original paths.

The [migration record](docs/audits/2026-11-03-rq-structure/README.md) and its
validation record preserve all 33 hypothesis/artwork bindings and 21 asset-copy
crosswalk entries. Checks passed for all 33 README orders and contexts, preserved
analysis text in the 26 existing READMEs, all previous artwork/prompts, and 167
HTML references. Repository validation and the research gate passed against
refreshed `origin/main` (`179e413`). No numerical analysis, scientific
code, claim grade or governance rule changed. The branch is
`codex/rq-structure-review-20261103`; delivery uses a separate structure PR
because PR #159 is merged.

## RQ structure review — 3 November 2026

PR #159 is merged; `origin/main` is `179e413` and its tree matches reviewed
figure commit `1d4de41`. A tracked-file/registry review found 33 canonical RQs:
26 dedicated folders and seven dossier-led homes (A3, A4, A6, A7, A9, A17, A18).
`RQ_Specified` also contains the shared A5/A11 workspace and the historically
retained Yadav follow-up package. All 33 scientific dossiers remain central;
contexts and schematics follow the 26-local/seven-central split.

Confirmed navigation drift: the RQ index says 24 rather than 26 dedicated
folders, its figure index still describes SVGs, and the dossier index introduces
a 31-question historical review as current evidence. Dedicated folders are not
a maturity indicator: A24–A32 have no tracked local scripts/tables/reports
directories, although some link completed analyses elsewhere. Recommendation:
standardize one question home for every A ID and clarify separate ownership of
schematics, measured figures, shared work and frozen evidence. No restructuring,
scientific change, commit or PR publication was performed in this review. Next
step is a scoped migration plan if the owner requests implementation. The review
branch is `codex/rq-structure-review-20261103`; only this session log is changed.

## Matte figures applied to PR branch — 3 November 2026

All 33 reviewed matte PNGs replace the displayed SVGs on 66 owning question/context
pages. The old SVGs remain hash-preserved source artwork, not parallel displays.
The [RQ gallery](docs/research_dossiers/literature_context_2026-10-03/FIGURE_GALLERY.md)
is linked from the illustrated question index; the root README is unchanged.
See the [publication review](docs/audits/2026-11-02-rq-schematic-review/MATTE_PUBLICATION_2026-11-03.md).
Exact PNGs and selected edit prompts are tracked beside their owning schematics.

The registry/validator extension for primary PNGs is proposed for explicit review
in PR #159 before merge. It binds exact source artwork, hypothesis, prompt and
image hashes and preserves historical files; scientific-analysis requirements and
claim grades are unchanged. Validation passed: repository checks; 167 unit tests
(2 skipped); research gate against refreshed `origin/main` (`5eb710d`); compile
and whitespace checks; 33 PNG/source/hypothesis checks; 66 sole-display checks;
and 167 HTML references. Delivery uses existing PR #159 on
`codex/rq-schematic-quality-20261102`; no merge is authorized or performed. No
biological run was performed, and no scientific/data hold was removed.

## GPT matte figure drafts complete — 3 November 2026

All 33 RQ illustrations A0–A32 were generated and visually reviewed in the owner's
requested matte style. The local searchable gallery is
`.tools/rq_imagegen_20261102/GALLERY.html`; exact prompts, earlier versions, hashes
and per-image review decisions are retained beside it. See the
[production review](docs/audits/2026-11-02-rq-schematic-review/GPT_IMAGEGEN_REVIEW_2026-11-03.md)
for biological corrections and limits. Local validation passed for 33 distinct
decoded PNGs, 33 source bindings and 233 gallery references. Registered SVGs,
hypotheses and the root README remain unchanged. These local drafts have not been
committed or added to PR #159. No generation hold remains; existing data/scientific
holds are unchanged. Validation passed: 14,023 repository checks, the research
gate against refreshed `origin/main` (`5eb710d`), and whitespace checks. No
biological analysis was rerun. Tracked publication of these raster drafts remains
a separate integration step.

</details>

<details>
<summary>2 November · Illustrations, navigation and delivery</summary>

## Schematic publication — 2 November 2026

[PR #159](https://github.com/xorca0711/ravel/pull/159) is open against `main`.
Figure commit `a827db6` contains all 33 reviewed cellular SVGs, owning guide/context
updates, registry bindings and supporting audit records. The branch is
`codex/rq-schematic-quality-20261102`, published using verified `xorca0711`.
Publication validation passed: 14,021 repository checks, research gate against
refreshed `origin/main` (`5eb710d`), all 33 original/new SVG and hypothesis checks,
and the complete PR whitespace check. One whitespace-only issue in the historical
Claude handoff was corrected before push. No scientific/data hold was changed.
The PR is open for review; no merge was performed. The checkpoint below describes
the completed figure review before publication.

## Cellular SVG figures integrated — 2 November 2026

The fresh BioRender browser trial again failed at Reviewing prompt, so the
owner-authorized SVG fallback was used. All 33 original cellular figures A0–A32
are integrated into their owning guides, contexts and registry after actual-render
review. See the [all-33 review/index](docs/audits/2026-11-02-rq-schematic-review/CELLULAR_FIGURE_REVIEW.md)
and [redesign record](docs/audits/2026-11-02-rq-schematic-review/RAW_SVG_REDESIGN_2026-11-02.md).
The earlier handoff/stop/no-SVG preference is historical. No biology was rerun.
All 33 old figure and hypothesis bindings are retained in the audit baseline.

The owner's [biological-detail audit](docs/audits/2026-11-02-rq-schematic-review/BIOLOGICAL_DETAIL_AUDIT_2026-11-02.md)
corrected inappropriate receptor-symbol reuse, AT2 features in unspecified cells,
ARG1 location and lost named premises. Distinct comparisons and unresolved
mechanisms remain explicit. Editorial clearance is not scientific acceptance.

GitHub confirms PR #158 is merged: main is `5eb710d`, whose tree exactly matches
local `9e7fe4d`. Checks will use that content-equivalent base. Active branch/HEAD
remain `codex/rq-schematic-quality-20261102` / `862f333`; unrelated and prior
uncommitted work is preserved. Root README remains unchanged. Verification passed: 14,019 repository checks,
research gate against the current content-equivalent base, all 33 old SVG and
hypothesis hashes preserved, all 33 new hashes matched, and whitespace checks.
Nothing has been committed or pushed. Figure production has no remaining hold;
BioRender's generation failure and all existing scientific/data limitations remain
recorded. The technical chat is idle after handoff.

## RQ figures: BioRender account limit blocks production (2 November 2026, 13:41 KST)

A Claude Code session took over the [handoff](docs/audits/2026-11-02-rq-schematic-review/CLAUDE_HANDOFF_2026-11-02.md)
on `codex/rq-schematic-quality-20261102` (HEAD `862f333`, prior uncommitted
work preserved; nothing committed or pushed). The `X:/GitHub/ravel` checkout was
not modified.

- The BioRender connector is connected and returns the A3 draft as **Your file**.
  Two new jobs failed with `All preview generations failed`: A3 prompt revision
  3a and a one-sentence diagnostic prompt. That makes eight terminal connector
  failures, independent of prompt length, content or canvas context.
- The editor works through Claude in Chrome once its window is not minimized.
  The saved A3 canvas was reviewed directly: 14 of 50 objects, and it fails the
  revision 3 brief. No edit was made.
- **Blocker 1:** File > Make a copy returned "You've reached your illustration
  limit on your current plan". The first account (13 illustrations, free-plan
  50-object cap, watermark) cannot create new figures, so 32 RQs cannot start
  there and A3 can only be redesigned in place.
- **Blocker 2:** on a second account the owner signed in (displayed 준일 변),
  new figures can be created, but Leo still failed twice with the same message.
  So the illustration limit does not explain the AI failures; a free-plan AI
  entitlement gate is the leading, unconfirmed hypothesis. Generate Editable
  Figure there stopped at a BioRender data-use notice and a 24-hour AI access
  offer, both left unaccepted pending the owner's consent.

- **Owner steering (later the same session):** cell-level composition (cell
  types and crosstalk, not tissue structure), start from reference templates,
  and use the BioRender connector from Claude rather than browser control or
  hand-written SVG. A manual cell-level pilot on the second account
  (`6ae81519634432cb2a07dae2`) stopped unfinished at 8 of 50 objects. The
  connector then reported its connection **invalidated**; the owner must
  reconnect it before any connector generation.

- **Connector on the second account (14:21 KST):** after the owner reconnected
  it, two more jobs failed the same way (A3 prompt revision 4 with the
  "Origin and Development of Macrophages" template; a one-sentence diagnostic).
  Ten connector failures in total; generation fails on both free accounts
  regardless of prompt or context. Leading, unconfirmed hypothesis: an AI
  entitlement gate (the second account offers 24 hours of AI All Access).

- **24-hour AI access unlocked, still failing (14:31 KST):** with owner
  approval the second account's onboarding unlocked 24 hours of AI All Access
  and the AI data-use notice was accepted. Generation still failed on the
  connector (A3 revision 4 with template; one-sentence diagnostic) and in the
  browser (manifest A3 revision 3 verbatim reached "Generating 1 of 3
  previews", then errored). The entitlement hypothesis is refuted; a
  BioRender-side fault is suspected, not established. Twelve connector
  failures, zero generated images.

- **Template copy and Leo (14:38 KST):** a "Use as template" copy of
  "Origin and Development of Macrophages" was cleared to an empty page; Leo's
  pre-checks now run, but building fails for the manifest A3 prompt and for a
  one-line prompt alike. The second account has also hit its illustration
  limit (three illustrations). All BioRender AI building paths fail on both
  accounts; the cause is not established.

- **AI tools check (about 14:45 KST):** Restyle Icon hung without a result.
  BioRender's text steps work, but every image-generation step fails or
  hangs. Manual editor assembly and template copies still work.

- **New network re-test (about 14:47 KST):** connector and Restyle Icon
  failed the same way after the owner changed network connection; the local
  network is not the cause. Thirteen connector failures.

Zero new figures are completed, accepted or registered. **Next step needs the
owner:** re-probe generation later inside the 24-hour window (until about
14:26 KST on 3 November), raise the job IDs with BioRender support, or change
route. Then produce the A3
pilot against prompt revision 3 before batching. Details:
[implementation record](docs/audits/2026-11-02-rq-schematic-review/IMPLEMENTATION.md),
[ledger](docs/audits/2026-11-02-rq-schematic-review/LEDGER.md).

## RQ illustration work stopped; Claude handoff prepared — 2 November 2026

The owner explicitly stopped Codex figure work and requested a self-contained
handoff for a Claude session with only repository access. Both Codex chats are
stopped/idle, with no browser production or file write continuing. Start with the
[Claude handoff](docs/audits/2026-11-02-rq-schematic-review/CLAUDE_HANDOFF_2026-11-02.md)
and [all 33 figure briefs](docs/audits/2026-11-02-rq-schematic-review/CLAUDE_FIGURE_BRIEFS_2026-11-02.md).

All A0–A32 remain in scope. **Zero new BioRender figures are accepted or
registered.** A3 has an editable, unfinished draft; the other 32 have no new
completed custom art. The owner rejected equal space for an incidental control:
use the original A32 SVG's biological focus and compact comparison as a layout
reference, without transferring its ARG1 biology. All 33 layouts were reviewed;
A3 prompt v3 and A6/A7 layout amendments preserve previous revisions and all
scientific hypotheses. The latest A3 has a small uninjured reference and larger
post-injury macrophage, but the inset label, comparison connector and separate
readouts remain unresolved. It has no final visual clearance.

Six connector jobs and two distinct UI generation routes failed without images;
the historical missing-thumbnail pre-job failure is superseded. A PNG download
was attempted but not verified. Exact failures and remaining design/export/
integration holds are in the handoff and
[implementation record](docs/audits/2026-11-02-rq-schematic-review/IMPLEMENTATION.md).

Changes remain local and uncommitted on `codex/rq-schematic-quality-20261102`
(HEAD `862f333`). A later GitHub DNS check failed; last verified main is
`96e6a8d`. Original SVGs, registry, hypotheses and biological outputs are
unchanged. The next step belongs to the receiving Claude session: inspect the
current repo and actual capabilities/account, produce one acceptable focal
biological design, then proceed across all 33. No old-chat memory is required.

Handoff validation: all 33 briefs and local links verified; all registered SVG
canonical hashes preserved; repository validator passed 13,863 checks and the
unchanged research gate passed against last-verified main `96e6a8d`. These checks
qualify the documentation package, not artwork quality or scientific acceptance.

## Prior schematic implementation checkpoint — 2 November 2026

Technical chat `01a199c1-39af-7b92-bdf0-32711480c2eb` is implementing the
review on the existing `codex/rq-schematic-quality-20261102` worktree, starting
at `671c284`. Entry was clean; no upstream is configured. Main fetched at
`96e6a8d033b11da2599e0fd5d91f87d16817f58c`; PR #158 remains unmerged.

BioRender authentication is complete. The coordinator observed an
[Alveolar Epithelium template copy](https://app.biorender.com/illustrations/6ae7e244fcbb6b190eaacce7)
in the editor; the selected **BioRender** connector returned the same figure as
**Your file**, confirming the browser/connector account match for the human's
xorca connection. It is an uncustomized template copy, not a completed A3 figure.

Four earlier generation jobs failed. A later figure-context attempt using
`6ae7e244fcbb6b190eaacce7` failed before job creation because its thumbnail was
unavailable; unchanged arguments will fail again. Browser observation stalled:
recovery hit an automatic security-review timeout (not an unsafe judgment), and
the permitted single retry hit a CDP `Emulation.setFocusEmulationEnabled`
timeout. Do not bypass the approval gate or repeat browser/generation attempts
under this documentation handoff. Exact history and blockers are in the
[implementation record](docs/audits/2026-11-02-rq-schematic-review/IMPLEMENTATION.md).

The owner rejected the rough native SVG solution; three pilots remain local
backups only. The [pilot storyboards](docs/audits/2026-11-02-rq-schematic-review/BIORENDER_STORYBOARDS.md)
and [A0–A32 ledger](docs/audits/2026-11-02-rq-schematic-review/LEDGER.md) are ready
for real BioRender assembly. No artwork, registry or hypothesis changed.
The full checks recorded at `36dab95` remain valid; this status-only correction
runs affected documentation link and whitespace checks only. The coordinator
successfully fetched `origin/main` again on 2 November 2026 and verified it remains
`96e6a8d033b11da2599e0fd5d91f87d16817f58c`.

The review covers **all 33 registered RQs, A0–A32**. A31, A3 and A28 are three
visual design pilot cases only, not a research shortlist or portfolio ranking.
The full portfolio remains in scope for redesign; pilot completion is not
portfolio completion.

Next action: restore the approved browser session through its normal recovery
path, then open the existing figure in BioRender so a thumbnail can be generated
and customize/review it against the A3 storyboard. The user can also open the
same figure manually. Thumbnail availability and finished customization must be
verified separately; neither is established by account matching. Export/reuse
qualification remains before integration. No additional browser action, generation,
artwork integration, numerical analysis, push, PR rewrite or merge in this update.

## Registered RQ schematic review — historical checkpoint, 2 November 2026

The owner requested review of all registered questions and their schematics,
then a new technical chat for better biological illustrations using attached
connectors, preferably BioRender. The [33-question review and technical brief](docs/audits/2026-11-02-rq-schematic-review/README.md)
records question-specific boundaries and redesign needs. Every registered SVG
was rendered; all six contact sheets and selected full-size views were inspected.
No hypothesis, registered figure, source evidence or claim grade changed.

The scoped branch is `codex/rq-schematic-quality-20261102`, starting from
`9e7fe4d`, the clean PR #158 head. Refreshed main remains `96e6a8d`; #158 is
open and its earlier CI passed. Preserve the pending PR and unrelated work.
At that checkpoint BioRender was not exposed in the coordinating chat, so the
technical chat was asked to check its live tools and permissions independently.
That historical limitation is superseded by the implementation status above. The handoff forbids automatic molecular or
functional claims for questions with unresolved features/endpoints.

The then-planned next step was to launch the technical chat on this worktree,
starting with A31, A3 and A28, then cover the remaining registered questions. Use new versions and preserve old drawings. Keep precise connector,
license or biological holds; no numerical rerun or main merge is requested.

## Navigation hygiene and proposed A32 — 2 November 2026

The owner requested repository-wide navigation hygiene, ungated notation for
Damani–Yokota, verification of the illustrated RQ index, and assessment/registration
of distinct recent candidates. Work is scoped to `codex/docs-navigation-hygiene-20261102`
on freshly checked main `96e6a8d033b11da2599e0fd5d91f87d16817f58c`, which merged
PR #157. No unrelated work was present at entry.

The root README now routes through collection indexes; selective paper galleries
and paper-specific outcome prose are removed. The article index owns study/gallery
discovery, with repeated older checkpoint prose archived at the same directory
level. DY1 is explicitly **ungated** in navigation and outside-roadmap metadata.
Its historical `gate2_DY1_...` path remains for frozen provenance. Agent navigation
and this handoff are concise; prior snapshots retain their history.

All original A0–A31 guide entries were present. A28/A29 diagram shortcuts were
stale and now point to their registered v2 images. A31 was missing from the
canonical summary table; that omission is corrected. The
[six-candidate assessment](docs/audits/2026-11-02-navigation-hygiene/RQ_ASSESSMENT.md)
registers **proposed A32** from Yd1-P02's joint ARG1/matrix/mature-output question.
The [illustrated guide](docs/research_dossiers/literature_context_2026-10-03/README.md)
now has 33 canonical questions and a separate recent article-local crosswalk.
All 37 source candidates remain registered. Existing hypotheses/illustrations,
frozen runs and scientific acceptance states are preserved.

A32's literature refresh and biological v2 schematic are documented; the owner's
rejected text-box draft remains in documentation history. No biological analysis
was run. BioRender was connected in ChatGPT Apps, but no BioRender tools were
exposed in this Codex chat; the replacement is original editable SVG artwork. Its empirical effects remain held for linked model/data,
qualified source restriction, mature endpoint, actual biological units and
precision. DY1/Arozamena/Saxton measurement work stays with its source owners;
existing RQ links do not turn it into mechanism or functional evidence.

## Validation and delivery

The [audit](docs/audits/2026-11-02-navigation-hygiene/REPORT.md) records navigation
coverage, preservation, checks and residual limitations. Navigation reconciliation,
base-aware research gate, 18 claim bindings and 37 governance tests passed. The
strict canonical-sequence validator was extended to A0–A32 with rejection cases
retained. Full repository validation passed all 13,321 checks.
[PR #158](https://github.com/xorca0711/ravel/pull/158) is open for review; its
GitHub checks own current remote CI status. No main merge has been performed.
No numerical rerun, existing PR rewrite or main merge is part of this work.

## Current research navigation

Use the [paper index](Research%20Article/README.md), [question workspaces](RQ_Specified/README.md),
[dossiers](docs/research_dossiers/README.md) and
[remaining-work ledger](docs/history/planning/REMAINING_WORK.md). The reviewed
Arozamena/Saxton work is merged through PR #157; its exact source/state/function
holds remain in the owning reports. Reopen a held analysis only for its named
new source/design evidence; registration does not supply missing measurements.

</details>

## Preserved handoff history

The [pre-cleanup handoff](docs/history/2026-11-02-navigation-hygiene/PROGRESS.md)
retains the complete earlier checkpoint text with links rebased for its archive.
The [prior agent entrypoint](docs/history/2026-11-02-navigation-hygiene/AI_CONTEXT.md)
is also retained. Dated pending/authorization statements there describe their
original revisions and do not override current result reports.
