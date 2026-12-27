# Labels for quoted p-values

27 December 2026 · [Numerical review rules](../../methods/NUMERICAL_REVIEW.md#precision-selection-and-multiplicity) · [Repository review](../2026-12-26-repository-review/README.md)

## Scope

This covers every p-value or adjusted value quoted as a number on a results page
that the main README links directly. Thresholds such as "q < 0.05", counts of
null draws and model parameters named q are not p-values and are not counted.
No analysis was rerun and no adjusted value was calculated. Statuses and claim
grades are unchanged.

| Disposition | Values |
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
| [A15, blocking integrin beta6](../../../RQ_Specified/A15_epithelial_integrin_tgfb_activation/config/a15_rival2_freeze_v3.json): C334, C336, C338, C342 and the question register | 14 | Four-member decision family. The freeze sets no adjustment across it. C336, C338 and C342 report sensitivities and secondary scores |
| [A11, lesion primary](../../../RQ_Specified/A5_A11_shared_component_contract/reports/REVISED_TEST_RESULTS.md) in the question register; C206 | 2 | The primary test stands alone. C206 is one of three secondary tests, and its BH value stands beside it |
| [A11, acute injury](../../../RQ_Specified/A11_lesion_programme_addition/reports/ACUTE_INJURY_RESULTS.md): C208 and the question register | 3 | Exact paired tests in three or four donors, unadjusted |
| [A2, common molecule budget](../../../RQ_Specified/A2_areg_source_delivery/tables/leg2_depth_correlations.tsv): C330 and the question register | 2 | Correlations across several strata and budgets, unadjusted |
| [Trial E6](../../../Research%20Article/gate2_05_cardoso_2026/trials/e6_donor_level_axis_coupling/e6_summary.md): C49 | 2 | Ten correlations, unadjusted |
| [Trial E2](../../../Research%20Article/gate2_05_cardoso_2026/trials/e2_human_fibrosis_ligand_sources/e2_paired_comparisons.csv): C44 | 1 | The only planned comparison that met the donor floor |
| [Trial D7](../../../Research%20Article/gate1_02_choi_2020/trials/d7_attack_claims/d7_a4_codetection.csv): C103 | 1 | One permutation test. 0.005 is the smallest value that 200 permutations can give |
| [Trial G1, matched null](../../../Research%20Article/gate1_01_niethamer_2025/trials/g1_gsea_by_phase/g1_gobp_cleared.csv): C158 | 2 | One matched test for each set that first passed the gene-set FDR. 0.000 is 0 of 500 draws, not an exact zero |
| [A1, regional HOPX response](../../../RQ_Specified/A1_transitional_epithelial_state_distinction/reports/REGULATORY_FATE_REPORT.md) in the figure page | 1 | One exploratory permutation test over 20 allocations |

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

No value was left because of a frozen hash. The edited pages are not bound to a
receipt. [Negative results](../../NEGATIVE_RESULTS.md) and the claim manifest were
regenerated from the [claim register](../../../CLAIMS.md).

## Not covered

Pages one step further away, such as individual study reports, were not reviewed.
Neither were rows of the claim register that the negative-results page does not
show. The decision history in [DEVELOPMENT.md](../../../DEVELOPMENT.md) and the
older entries in [PROGRESS.md](../../../PROGRESS.md) also quote p-values and were
kept as history.
