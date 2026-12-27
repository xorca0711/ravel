# Does the WTAP difference depend on the keratinocytes sampled?

**Di26-P01 · Phases 9A–C · 27 December 2026 · Exploratory analysis**

[Follow-up on prior inflammation and relapse](DIALOGUE_RECALL.md) · [Figures 20–21](../../analysis/research/runs/dv26_recallplates_v1/Di26_recall.pdf). A mouse wound comparison and the clinical part of 9B have since been analyzed. Both direct human molecular questions remain open.

[Three-page figure PDF](../../analysis/research/runs/dv26_nineplates_v2/Di26_Phase9.pdf) · [Tan comparison](DIALOGUE_TAN.md) · [Phase 8](DIALOGUE_SKIN.md) · [Relapse evidence](DIALOGUE_RELAPSE.md) · [Execution records](#execution-records)

**The clearest WTAP result is a difference between two granular cell states.** In all six people with enough cells from both states, the lesion-associated change in normalized WTAP RNA was more positive in KC5 than KC4. A consistent increase in KC5 itself had much weaker support. The spatial analysis identifies a second reason for caution. The sign of the superficial FLG difference depended on how the epidermis was sampled. S100A9 remained higher at every depth examined.

[Tan et al., Fig. 2](https://www.jidonline.org/article/S0022202X23031135/pdf#page=3) observed higher lesional WTAP. The [earlier analysis](DIALOGUE_TAN.md) recovered that direction in 22 of 27 people using the same whole-skin resource, while a separate atlas had lower keratinocyte RNA in eight of ten people. This follow-up reuses two Phase 8 cohorts. It tests whether sampling differences can change the interpretation. The cohorts have separate donors and assays. No cell state in one cohort was assigned to a spatial region in the other.

## 9A · Same people, two granular states

![WTAP contrasts in common donors](../../analysis/research/runs/dv26_nineplates_v2/Di26_F17.png)

[Atlas Fig. 2a](https://www.nature.com/articles/s41467-026-69587-7#Fig2) distinguishes granular keratinocyte populations. We required at least 20 cells per state at both lesional and nonlesional sites in GSE204762. Six of ten paired donors qualified. In these six donors, the median lesion contrast across all captured keratinocytes was −0.304. Each patient's paired difference used log₂(1 + counts per million captured UMIs). The last column below subtracts KC4 from KC5 within each person before taking the median.

| Inclusion and weighting | Donors | KC4 | KC5 | KC5 minus KC4 |
|---|---:|---:|---:|---:|
| Both states observed | 6 | −0.307 | +0.408 | +0.643 |
| Same donors as depth check, before weighting | 4 | −0.457 | +0.025 | +0.525 |
| Matched half-log₂ depth bins | 4 | −0.478 | +0.017 | +0.662 |
| Matched whole-log₂ depth bins | 4 | −0.541 | +0.072 | +0.794 |

With six donors, KC4 decreased in five and KC5 increased in four. The median within-person contrast ranged from +0.635 to +0.651 when removing one donor at a time. Each matched-depth donor still showed a positive relative contrast. P4 and P9 lacked sufficient shared capture depth. **Selecting the remaining four people already brought the KC5 median close to zero.** Changing depth weights among those four made little further difference to that component.

A second qualification concerns the units. In the full six, the KC5-minus-KC4 difference in captured WTAP molecules per cell was +0.001 at the median, with three positive and three negative. Normalized RNA measures a share of captured transcripts. It cannot establish that the number of WTAP molecules in a living cell increased. The same four donors under half-log matching showed a positive median difference of +0.145 captured molecules per cell.

KC5 had higher CNFN and KLK7 than KC4 in all six people at each site. KRT2 and DSC1 did not cleanly separate KC4 in the opposite direction. These are internal expression checks on labels derived from the same atlas. The relative FLG contrast ran in the opposite direction to relative WTAP in five of six donors. Shared differentiation and the RNA denominator remain alternative explanations for any relationship between the two.

[Eligibility](../../analysis/research/runs/dv26_granular_v1/eligibility.tsv) · [Paired contrasts](../../analysis/research/runs/dv26_granular_v1/paired.tsv) · [Summaries and omissions](../../analysis/research/runs/dv26_granular_v1/summary.tsv) · [Fixed donor comparison](../../analysis/research/runs/dv26_support_v1/fixed.tsv) · [Marker checks](../../analysis/research/runs/dv26_support_v1/markers.tsv)

**Independent comparison.** [GSE328048](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE328048) describes 42 people with AD. The [Phase 8 audit](DIALOGUE_AUDIT.md#skin-studies) and cached series metadata identify repeated samples without a verified person key for this analysis. The paper's DK classes also require a mapping to these KC states independent of WTAP and FLG. A fresh FTP metadata request failed at DNS resolution. No replication was inferred from sample names or a different study's cluster numbers.

## 9B · Clinical recurrence

The [clinical study, Table I and Fig. 1](https://www.sciencedirect.com/science/article/pii/S0091674925006864) supplies a useful timing distinction. Patients had clinically clear skin at biopsy. Of 22 with usable follow-up, 13 relapsed locally within eight weeks and nine remained in remission. The published clinical identifiers make an eventual linkage plausible. The paper describes a planned EGA deposit. I could not verify an expression file and cell labels linked to those identifiers. [Qualification and data requirements](DIALOGUE_RELAPSE.md) separate the missing files from the published evidence for subclinical inflammation. WTAP's contribution to relapse remains unestimated.

## 9C · Position in tissue

![Skin RNA by distance and relative location](../../analysis/research/runs/dv26_nineplates_v2/Di26_F18.png)

We used the same six processed pairs in [GSE197023](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE197023). Approximate surface and inner boundaries were traced on the released low-resolution stained images before computing the new RNA associations. The first analysis kept the distance from the surface fixed in units of neighboring spot spacing. The second divided each traced epidermal region into two parts according to which boundary was closer. All medians below compare lesional with nonlesional spots within a person on the same log₂(1 + CPM) scale.

| Region | FLG | WTAP | S100A9 |
|---|---:|---:|---:|
| First surface spacing | +0.527 | −0.385 | +6.779 |
| Second spacing | −1.287 | −0.332 | +6.061 |
| Two to four spacings | −0.992 | +0.098 | +5.814 |
| Relative outer half | −0.375 | −0.394 | +6.753 |
| Relative inner half | −2.457 | −0.528 | +5.828 |

**FLG depends on the comparison.** The first band was positive in five of six people. The second was negative in all six. Changing the first band's width from 0.75 to 1.25 spacings preserved a positive median. Defining the outer region relative to the two traced boundaries gave a negative median, even after moving the inner edge by a quarter spacing in either direction. The relative inner half had a larger deficit than the outer half in five of six people, with a median paired outer-minus-inner difference of +2.30. Both coordinates use the same six people, but sample different spots. The result is compatible with a change in thickness or cell mixture. It provides little support for attributing a positive surface contrast to improved barrier function.

**S100A9 elevation survived every band definition.** The stromal association was more sensitive. The original Phase 8B median site difference in adjusted rank correlation was −0.249. Adding distances to the two traces brought it to −0.116. The median of each person's adjustment-induced change was +0.080. These summaries differ because a median of differences need not equal a difference of medians.

Among identical central spots, the immediate-minus-second-ring correlation was relatively lower in lesions in all six people (median site difference −0.054, individual differences −0.216 to −0.004). After including the outer ring as a covariate, the immediate stromal correlation still had a median site difference of −0.107. This small residual pattern warrants a spatial check with independent cell segmentation. It cannot identify signaling direction, direct contact or which cells produced S100A9.

[Section and spot support](../../analysis/research/runs/dv26_location_v2/sections.tsv) · [Regional summaries](../../analysis/research/runs/dv26_location_v2/summary.tsv) · [Ring comparisons](../../analysis/research/runs/dv26_location_v2/pairs.tsv) · [Boundary perturbations](../../analysis/research/runs/dv26_support_v1/ribbon_summary.tsv) · [Trace geometry](../../analysis/research/runs/dv26_location_v2/geometry.tsv)

![Traces and spot centers](../../analysis/research/runs/dv26_nineplates_v2/Di26_F19.png)

The [source study](https://onlinelibrary.wiley.com/doi/10.1111/all.15781) describes multicellular spots. The traces smooth local ridges, and the image coordinate is only approximate. Neither a pathologist-verified layer assignment nor direct protein or barrier measurements were available in this comparison. The two sections from each person supply one contrast, regardless of how many pieces or spots are present.

## What would change the conclusion?

1. Check the granular RNA difference in a second cohort with verified donor pairing and labels mapped independently of WTAP. A relative KC5 contrast alongside a near-zero KC5 change would favor selective reduction in KC4 over induction in KC5. Matched WTAP protein and RNA modification measurements are necessary to assess writer activity.
2. For inflammatory memory, the key missing resource is the remission biopsy expression key. Check residual lymphocyte IL13 and keratinocyte CCL27 alongside WTAP and differentiation in those same people. A prognostic association could still reflect persistent inflammation.
3. For barrier biology, prioritize independent epidermal segmentation and matched filaggrin protein or barrier function. The most informative spatial comparison now concerns relative depth and the reproducibility of the inner FLG deficit. A standardized rechallenge after recovery is a separate, unresolved Phase 8D requirement.

## Execution records

[Prospective plan and literature](DIALOGUE_NINE_PLAN.md) · [Location supplement](DIALOGUE_NINE_SPACE.md) · [Post-result sensitivity plan](DIALOGUE_NINE_SENSITIVITY.md) · [Phase 8 source setup](DIALOGUE_SKIN.md#reproduction)

| Run | Frozen design | Code | Receipt |
|---|---|---|---|
| 9A | [Granular](Di26.granular_v1.json) | [Python](dialogue_granular.py) | [Record](../../analysis/research/runs/dv26_granular_v1/receipt.json) |
| 9C | [Location v2](Di26.location_v2.json) | [Python](dialogue_location_v2.py) · [Traces](dialogue_skin_traces.py) | [Record](../../analysis/research/runs/dv26_location_v2/receipt.json) |
| Sensitivity | [Support](Di26.support_v1.json) | [Python](dialogue_skin_support.py) | [Record](../../analysis/research/runs/dv26_support_v1/receipt.json) |
| Figures | [Plates v2](Di26.nineplates_v2.json) | [Python](dialogue_nine_plates_v2.py) | [Record](../../analysis/research/runs/dv26_nineplates_v2/receipt.json) |

The [first location run](Di26.location_v1.json) stopped at the first image scale assertion. The scale field for displayed diameter divided by measured pitch was approximately 0.648 across all 12 files. The amended run checks this field and neighbor spacing uniformity separately. Distances use measured pitch throughout. No RNA-by-position result was available before correction. The [first rendering attempt](Di26.nineplates_v1.json) stopped when a label exceeded the figure boundary. The amended layout widens the margin and retains bounds checks. Failed logs and receipts remain in the ignored local raw_data/dv26/failed_location_v1 and failed_nineplates_v1 folders. No failed output contributes to these findings.

For verification, use the research gate's verify command on each receipt. The gated runs used Python with h5py available via the existing local raw_data/dv26/adlibs dependency path. The submitted inputs and artifacts are bound by hashes. The tissue maps show annotated coordinates without republishing source histology.
