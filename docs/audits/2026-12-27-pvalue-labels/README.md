# Labels for quoted p-values

27 December 2026 · [Numerical review rules](../../methods/NUMERICAL_REVIEW.md#precision-selection-and-multiplicity) · [Repository review](../2026-12-26-repository-review/README.md)

## Scope

The first pass covers every p-value or adjusted value quoted as a number on a
results page that the main README links directly. The
[second pass](#second-pass-study-reports-one-link-further-in) covers the study
reports one link further in. Thresholds such as "q < 0.05", counts of
null draws and model parameters named q are not p-values and are not counted.
No analysis was rerun and no adjusted value was calculated. Statuses and claim
grades are unchanged.

| Disposition, first pass | Values |
|---|---:|
| Labelled nominal here | 28 |
| Already labelled nominal | 4 |
| Already adjusted, family on record | 29 |
| Left as written | 2 |
| Newly corrected | 0 |

Nothing was corrected, because no record held an adjusted value for the values
that lacked one. A new adjustment would be a new number and needs its own
contract. "Nominal" means that no multiplicity adjustment was applied. For a
single prespecified test it does not imply that one was missing.

## Labelled nominal

| Where | Values | Test family on record |
|---|---|---|
| [A15, blocking integrin beta6](../../../RQ_Specified/Retired/A15_epithelial_integrin_tgfb_activation/config/a15_rival2_freeze_v3.json): C334, C336, C338, C342 and the question register | 14 | Four-member decision family. The freeze sets no adjustment across it. C336, C338 and C342 report sensitivities and secondary scores |
| [A11, lesion primary](../../../RQ_Specified/A5_A11_shared_component_contract/reports/REVISED_TEST_RESULTS.md) in the question register; C206 | 2 | The primary test stands alone. C206 is one of three secondary tests, and its BH value stands beside it |
| [A11, acute injury](../../../RQ_Specified/A11_lesion_programme_addition/reports/ACUTE_INJURY_RESULTS.md): C208 and the question register | 3 | Exact paired tests in three or four donors, unadjusted |
| [A2, common molecule budget](../../../RQ_Specified/Retired/A2_areg_source_delivery/tables/leg2_depth_correlations.tsv): C330 and the question register | 2 | Correlations across several strata and budgets, unadjusted |
| [Trial E6](../../../Research%20Article/gate2_05_cardoso_2026/trials/e6_donor_level_axis_coupling/e6_summary.md): C49 | 2 | Ten correlations, unadjusted |
| [Trial E2](../../../Research%20Article/gate2_05_cardoso_2026/trials/e2_human_fibrosis_ligand_sources/e2_paired_comparisons.csv): C44 | 1 | The only planned comparison that met the donor floor |
| [Trial D7](../../../Research%20Article/gate1_02_choi_2020/trials/d7_attack_claims/d7_a4_codetection.csv): C103 | 1 | One permutation test. 0.005 is the smallest value that 200 permutations can give |
| [Trial G1, matched null](../../../Research%20Article/gate1_01_niethamer_2025/trials/g1_gsea_by_phase/g1_gobp_cleared.csv): C158 | 2 | One matched test for each set that first passed the gene-set FDR. 0.000 is 0 of 500 draws, not an exact zero |
| [A1, regional HOPX response](../../../RQ_Specified/Retired/A1_transitional_epithelial_state_distinction/reports/REGULATORY_FATE_REPORT.md) in the figure page | 1 | One exploratory permutation test over 20 allocations |

## Already labelled or adjusted

The four values already called nominal are three A2 correlations (0.044 and
0.186 in the question register, 0.185637 in C330) and the A28 paired test.

| Where | Values | Family |
|---|---|---|
| A11: question register and C206 | 4 | BH across three secondary tests |
| [A30](../../research_dossiers/A30.md) in the question register | 4 | BH across the primary tests of the [v3 run](../../../analysis/research/runs/wp_a30_activation_stratified_v3/stratified_contrasts.csv) |
| C158, gene-set FDR | 2 | Gene sets in the collection, from 1,000 gene permutations |
| Trial W1: "no set at FDR < 0.05" | 3 | Gene sets tested in each contrast |
| C274 and C278 | 4 | Global BH within each named pathway family |
| C296 | 8 | BH across all 14,811 tested genes |
| C298 | 3 | BH across the eligible gene sets of one three-set family |
| [Wang gallery, Figure 4](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/FIGURES.md) | 1 | BH across 17 blood tests. The page now names the family. This plate is superseded by the 7 October correction |

## Left as written

- C327 quotes a smallest attainable p of 7.72e-08. It is a property of a
  withdrawn design, not a result, and the row already says so.
- C315 quotes an exact p of 0.10 inside its register status, shown in the
  [claim summary](../../CLAIM_SUMMARY.md). Statuses were not edited. The status
  already says that 0.10 is the resolution floor and not a significant result.

In the first pass, no value was left because of a frozen hash. The edited pages
are not bound to a receipt. [Negative results](../../NEGATIVE_RESULTS.md) and the claim manifest were
regenerated from the [claim register](../../../CLAIMS.md).

## Second pass: study reports one link further in

This pass covers question homes, research dossiers, article pages, corrections
and result reports that the pages above link to. It labels **121 further values**
as nominal in 19 pages. None was newly corrected. Counts are given for edited
values only.

| Where | Values | Test family on record |
|---|---:|---|
| Wp-R4, [matched random sets](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/R4_RESULTS.md) | 10 | 30 tests, 15 scores in two tissues, each against its own null. Unadjusted. A note now says that 0.000 is 0 of 1,000 draws. The page is superseded by the 7 October correction |
| Wp-R4, paired tissue and disease difference, same page | 16 | One test for each score. The [contract](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/config/human_signature_transfer_v2.json) reports the paired contrast without adjustment |
| Wp-M3, [CSF against blood](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/METADATA_PHENOTYPES_RESULTS.md) | 20 | 14 gene sets. The [contract](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/config/metadata_phenotypes_v2.json) treats each as its own specificity test |
| Wp-R1, [glucose interactions](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/R1_RESULTS.md) | 10 | Named genes out of 10,732 tested. The page already says that none passes BH |
| Wp-R2, [Compass sensitivity](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/R2_RESULTS.md) | 9 | 83 reactions. The BH value stands beside each one |
| Wp-R3, [module shift](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/R3_RESULTS.md) | 4 | Four post hoc Mann-Whitney tests, unadjusted |
| Wagner [reproduction scope](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/REPRODUCTION_SCOPE.md) | 7 | Three of the Wp-R3 tests again, and four versions of one test on the published incidence table |
| A15, [question home](../../../RQ_Specified/Retired/A15_epithelial_integrin_tgfb_activation/README.md), [dossier](../../research_dossiers/A15.md) and [normalization erratum](../../../RQ_Specified/Retired/A15_epithelial_integrin_tgfb_activation/reports/NORMALIZATION_ERRATUM_2026-09-28.md) | 14 | Two panels under each scoring version, unadjusted |
| A11, [question home](../../../RQ_Specified/A11_lesion_programme_addition/README.md) and [acute injury](../../../RQ_Specified/A11_lesion_programme_addition/reports/ACUTE_INJURY_RESULTS.md) | 9 | The primary test, and six exact paired tests across two viruses |
| [Fos follow-up](../../../Research%20Article/gate4M_02_nagaraja_2026/post_s5/RESULTS.md) | 8 | Lower-tail values in a 50-reporter panel. The panel's BH decision uses the two-sided test |
| AREG source, [ligand corrections](../../../analysis/corrections/ligand/RESULTS.md) and [article page](../../../Research%20Article/gate2_05_cardoso_2026/README.md) | 5 | The unstandardized comparison and three molecule budgets, correlated and unadjusted |
| A1, [question home](../../../RQ_Specified/Retired/A1_transitional_epithelial_state_distinction/README.md), [dossier](../../research_dossiers/A1.md) and [regulatory report](../../../RQ_Specified/Retired/A1_transitional_epithelial_state_distinction/reports/REGULATORY_FATE_REPORT.md) | 4 | One exploratory permutation test over 20 allocations |
| [A29 dossier](../../research_dossiers/A29.md) | 3 | 14 gene sets in each of four contrasts. The [contract](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/config/e3_global_shift_v1.json) applies no adjustment across sets |
| Navarro, [cognition tests](../../../Research%20Article/gate3_12_navarro_negredo_2026/README.md) | 2 | Two published rank-sum tests that the local calculation reproduces without adjustment |

**One damaged value restored.** The A29 dossier gave the *SESN2* result as
"adjusted 0/1,000 null draws as extreme; not an exact zero p value4". A text
replacement on 7 October had broken "adjusted p 0.0004". The original wording is
back. It matches the [E3 result](../../../Research%20Article/gate2_W2_wagner_Th17_PGAM/E3_RESULTS.md)
and the [run table](../../../analysis/research/runs/wp_e3_isr_sensitivity_v1/member_gene_logfc.csv).

### Already labelled, adjusted or published

- **Already nominal or unadjusted:** the A2 and A28 question homes and dossiers,
  and the 7 October Wagner correction.
- **Adjusted, family on record:** A11 beyond-shared (three secondary tests), A29
  Compass (83 reactions), A30 (six primary tests), Zhang enrichment (236 pathways
  in each contrast), Wagner 2021 metareactions (1,722 groups) and gene models (all
  retained genes in each contrast), and the Fos follow-up's published values.
- **The authors' own values:** Sikkema, Pestal, Song and Núñez. These pages already
  attribute them to the paper or its tables.

### Left as written

- The [proposed C37 claim](../../../analysis/corrections/ligand/RESULTS.md) is
  quoted text and repeats two values labelled in the table above it.
- The [A1 comparison matrix](../../../RQ_Specified/Retired/A1_transitional_epithelial_state_distinction/COMPARISON_MATRIX.md)
  gives 0.10 as the resolution of the design, not as a result.

### Not labelled because the file is hash-bound

The current hash of each page below is stored in a run record, manifest or
evidence index, so it was not edited. Read these values as nominal.

| Page | Values without a label |
|---|---|
| A15 [RIVAL2_RESULTS](../../../RQ_Specified/Retired/A15_epithelial_integrin_tgfb_activation/reports/RIVAL2_RESULTS.md) | Every exact rank-sum p, from 0.028571 to 0.8857 |
| Cardoso [retrospective review](../../../Research%20Article/gate2_05_cardoso_2026/RQ_RETROSPECTIVE_REVIEW.md) and [trial index](../../../Research%20Article/gate2_05_cardoso_2026/trials/README.md) | E6: 0.112 and 0.506. C37: 0.131. E1: 0.0020 |
| Navarro [RESULTS](../../../Research%20Article/gate3_12_navarro_negredo_2026/RESULTS.md) and [follow-up](../../../Research%20Article/gate3_12_navarro_negredo_2026/followup_20261110/README.md) | Cognition, nesting, open-field and IFITM3 tests. The neural-marker table is already described as unadjusted |
| Nagaraja [S2](../../../Research%20Article/gate4M_02_nagaraja_2026/s2/RESULTS.md), [S3](../../../Research%20Article/gate4M_02_nagaraja_2026/s3/RESULTS.md), [S5](../../../Research%20Article/gate4M_02_nagaraja_2026/s5/RESULTS.md) and [synthesis](../../../Research%20Article/gate4M_02_nagaraja_2026/SYNTHESIS.md) | Clone-level and line-level Welch or pooled tests, and the S5 permutation values |

The other hash-bound reports in this pass quote adjusted values, values already
called nominal, or the authors' values.

## Independent comparison with the retained results

The review compared the edits in `c2d9e1e0` and `f2ce2257` with their parents.
The 149 new labels count quotations, including repetitions of the same result.
The comparison against source values covered the first 28, all 14 further A15
quotations and the three A29 programme values. The other 104 received a check
for changes to numbers in the edited text. Their individual test families
were outside this second inspection.

**A15.** The [freeze](../../../RQ_Specified/Retired/A15_epithelial_integrin_tgfb_activation/config/a15_rival2_freeze_v3.json)
names two panels, the omnibus distance and the engagement control in one
decision family. It specifies BH for per-gene results only. The reported
panel values are nominal two-sided exact tests. The omnibus p uses the upper
tail of a distance, which has no biological direction.

- The [original run](../../../RQ_Specified/Retired/A15_epithelial_integrin_tgfb_activation/tables/rival2/stage3_execute_run.json)
  contains the standardized and unstandardized panels, the two omnibus
  measures, the handling and injury comparisons and the original normalization
  sensitivity. The last pair (0.342857, 0.885714) occurs in the erratum
  as a withdrawn calculation.
- The [corrected sensitivity](../../../RQ_Specified/Retired/A15_epithelial_integrin_tgfb_activation/tables/rival2_normalization_correction_v1/correction_run.json)
  gives 0.685714 and 0.885714. The corrected and withdrawn identity values
  happen to coincide. Both versions matched their respective records.
- The 28 quotations comprise 11 in the claim register, three in the question
  register, four on the question page, two in the dossier and eight in the
  erratum. Only the prespecified endpoints belong to the decision family.

**Other comparisons.** In A11 the [primary and secondary table](../../../RQ_Specified/A11_lesion_programme_addition/tables/test_v2/inference.tsv)
separates the primary exact test from the three BH-adjusted secondary tests.
The four-donor [diagnostic](../../../RQ_Specified/A11_lesion_programme_addition/tables/acute_injury_gse198864/diagnostics/gene_level_diagnostic.json)
records the exact p of 0.125 even though the planned interval was unavailable.
The [identity restriction](../../../RQ_Specified/A11_lesion_programme_addition/tables/acute_injury_gse198864/concordant_identity/inference_concordant.tsv)
leaves three donors (0.25). In A1 the [regional interaction](../../../RQ_Specified/Retired/A1_transitional_epithelial_state_distinction/tables/regulatory_fate/ap1_region_interaction.tsv)
has two extreme allocations out of 20. The A2, E2, [E6](../../../Research%20Article/gate2_05_cardoso_2026/trials/e6_donor_level_axis_coupling/e6_correlations.csv),
D7 and G1 values agree with the tables cited here and above. A29 uses the
expression-matched null column in the [programme table](../../../analysis/research/runs/wp_e3_global_shift_v1/programme_shift.csv).
For *SESN2* in Th17n.Div.1.EGCG, the gene table gives +1.619535 before
centering, +1.527738 after centering and an adjusted p of 0.0004079.

**Claim preservation.** Comparing the [manifest](../../../analysis/claims/manifest.json)
at `215b199d` and `f2ce2257` found identical IDs, status, review state,
limitations and numerical bindings for all 342 claims. Eleven observation
texts and the source hash changed. Added numbers in those texts identify
the 200 permutations in C103 and zero of 500 draws in C158. No estimate
or claim grade changed. The repaired *SESN2* quotation is in the dossier.

## Not covered

- Pages further away than two links from the main README.
- Rows of the claim register that the negative-results page does not show.
- Dated audits, plans, handoffs and method documents.
- The decision history in [DEVELOPMENT.md](../../../DEVELOPMENT.md) and the older
  entries in [PROGRESS.md](../../../PROGRESS.md), which were kept as history.
