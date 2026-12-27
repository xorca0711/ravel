# Numerical review of existing results

[Methods](README.md) · [Source register](../DATASETS.md) · [Research governance](../RESEARCH_GOVERNANCE.md)

## Biological units and comparison groups

A reader should be able to recover the comparison from the figure and its
source table. Give the outcome, direction, unit, number of independent units
and the number retained after exclusions. In paired data, show the paired
differences. Report missing pairs separately. Counts of cells, wells or
intervals can describe coverage without increasing the number of donors.

- [Divekar, lesional skin](../../Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_SKIN.md).
  The keratinocyte comparison contains ten donor pairs. WTAP RNA was lower in
  eight. The direction count describes these pairs. An observation during
  active disease leaves persistence after healing unresolved.
- [A32, myeloid and epithelial recovery](../../RQ_Specified/Retired/A32_myeloid_arg1_matrix_epithelial_recovery/README.md).
  The primary data support 66 of 180 myeloid contrasts, four of 24 fibroblast
  contrasts and none of 84 epithelial contrasts. The last group contains no
  estimate of an epithelial effect.

## Scale and normalization

Record the transformation, the order of aggregation and the reference.
A mean of log-transformed measurements and the log of their mean can differ.
State whether a sensitivity check changes the sample, the reference or both.

- [Pestal, lung RNA](../../Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_SOURCES.md).
  The contrast compares means of log₂(TPM + 1) across two libraries per group.
  Centering the contrast on the median of the jointly measured genes asks
  which genes changed relative to that subset. [The numerical audit](../audits/2026-12-26-repository-review/README.md#rna-reference-distribution)
  gives both scales.
- [Wang, five genes](../../Research%20Article/gate3_10_wang_2018_ezh2/RESULTS_V1.md#s4--five-exposed-genes-across-separate-activation-contexts).
  The [omission calculation](../../Research%20Article/gate3_10_wang_2018_ezh2/scripts/breadth_v1.py)
  reuses the original normalization factors. It measures sensitivity to
  including a library at fixed normalization. Re-estimating the factors
  would be a different comparison.

## Precision, selection and multiplicity

Keep the magnitude and direction beside the available uncertainty estimate.
Name the independent resampling unit and distinguish the range across
omissions from a confidence interval. Where several tests support one
claim, identify the family, number of tests, selection history and adjustment
actually applied. Label a nominal probability as such. For a descriptive
comparison without a test, give the distribution and denominator.

In [A2](../../RQ_Specified/Retired/A2_areg_source_delivery/reports/INTERPRETATION_AUDIT_2026-09-27.md),
the depth-standardized rank correlation was 0.293 across 22 donors
(nominal p = 0.186). The direction is positive. These data leave the
strength of coupling uncertain. An equivalence claim would require a
justified margin and adequate precision.

## Predictive comparisons and reuse

Describe the training and evaluation units, upstream preprocessing, previous
exposure to outcomes and any shared samples. A held-out well can share a
target, plate or preparation with the training set. The relevant split
depends on the intended generalization.

- [A11, lesion prediction](../portfolio_extensions/2026-10-07/g1_epithelial/RESULTS.md).
  At the primary penalty, mean log loss in eight patients fell from 0.226980
  to 0.191987 with the lesion component. Duplicating the existing p53 feature
  gave 0.190882. Regularization alone could account for a similar gain.
- [A22, chemokine prediction](../../RQ_Specified/A22_epithelial_identity_niche_response/reports/identity_amount_v2/RESULTS.md).
  The change in prediction error depends on holding out targets or entire
  plates. The [exclusion](../../RQ_Specified/A22_epithelial_identity_niche_response/scripts/02_identity_amount_v2.py)
  removes wells targeting NKX2-1. The other predictors remain in the model.
  Screen-wide normalization predates the split.
- [Article sources](../DATASETS.md#article-source-updates).
  Check the accession, parent series and actual sample identifiers across
  studies. Record any overlap with data used to select a gene, define a
  score or choose a comparison before describing an independent evaluation.

These examples interpret retained results. Corrections to frozen calculations
follow the [amendment procedure](../RESEARCH_GOVERNANCE.md).
