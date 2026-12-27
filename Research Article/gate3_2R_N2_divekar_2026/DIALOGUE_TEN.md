# What would distinguish persistent WTAP regulation from incomplete recovery?

**Di26-P01 · Phase 10 · 27 December 2026 · Exposed exploratory analyses**

[Figures 22–23](../../analysis/research/runs/dv26_tenplates_v1/Di26_phase10.pdf) · [Source decisions and literature](DIALOGUE_TEN_PLAN.md) · [Previous hypothesis](DIALOGUE_RECALL.md) · [Execution records](#execution-records)

**The six-donor WTAP direction survives a broader cell definition. Its specificity to two named states is less secure.** Skin water loss can also differ from healthy skin when the difference between lesional and nonlesional skin has narrowed. The next useful study needs both a reliable measure of cell state and a credible definition of recovery.

| Phase | What was measured | What remains unresolved |
|---|---|---|
| 10A | Marker calibration in active AD and cell coverage during treatment | Within-person persistence in former lesions after local clearance |
| 10B | Epidermal, immune and stromal RNA within treated samples | Whether ongoing niche signaling explains a state-specific WTAP difference |
| 10C | How often other mouse regions had comparable ATAC rank shifts | Human keratinocyte chromatin and WTAP activity during recovery |
| 10D | Human water loss relative to two references and bounds on how often clinical and barrier endpoints diverge | Individual WTAP, barrier recovery and subsequent local recurrence in the same people |

## 10A · The same direction can arise with different mixtures of cells

![Atlas label calibration and treated skin support](../../analysis/research/runs/dv26_tenplates_v1/Di26_F22.png)

The [Phase 9A analysis](DIALOGUE_NINE.md) found a more positive WTAP lesion contrast in KC5 than KC4 in all six eligible people. The two labels came from the [original atlas](https://www.nature.com/articles/s41467-026-69587-7#Fig2). Because CNFN and KLK7 were higher on average in KC5, we asked how well detecting both distinguishes individual cells in that same atlas. WTAP, FLG and KRT1 were excluded from the marker definition.

| Marker pattern among differentiation-marker-positive keratinocytes | Site | Median KC4 share | Median KC5 share |
|---|---|---:|---:|
| Both detected | Nonlesional | 13.8% | 53.6% |
| Both detected | Lesional | 38.6% | 25.3% |
| Neither detected | Nonlesional | 9.4% | 0.1% |
| Neither detected | Lesional | 8.5% | 0.1% |

Shares use each donor's cells as the denominator within site and marker group. Other labels also occur. Medians are calculated separately. Neither group is equivalent to the corresponding atlas state. In particular, the fraction labelled KC5 among cells expressing both markers differed substantially by site.

The broader groups still reproduced the direction of the WTAP contrast. Within each site we subtracted the log₂(1 + CPM) of cells with neither marker from the value for cells with both. We then subtracted the nonlesional difference from the lesional one **within each person**.

| WTAP difference of differences | Donors above zero | Median | Range across donors |
|---|---:|---:|---:|
| All eligible cells | 6/6 | +0.402 | +0.070 to +1.103 |
| Matched RNA depth | 6/6 | +0.595 | +0.135 to +1.068 |

WTAP was lower in the double-positive group at both sites in all six people. The gap was smaller in lesions. This is compatible with a broad differentiation-associated difference or a shift in which cells enter the groups. It gives no independent replication because these are the original six people and the markers were selected after examining the atlas. FLG and KRT1 had mixed directions across people.

**Why the direct recovery comparison stops here.** The [treated skin series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158432) has no paired, continuously uninvolved comparator. Even before matching depth, only 0–14 cells per treated specimen met the double-positive rule, below the 20-cell convention in all nine. The single untreated sample had one. A median of zero expression was never assigned to an unsupported contrast. Clinical persistence remains unknown.

[All cell counts](../../analysis/research/runs/dv26_tenskin_v2/calibration.tsv) · [Donor and sample contrasts](../../analysis/research/runs/dv26_tenskin_v2/contrasts.tsv)

## 10B · Immune RNA remains measurable in treated skin

[Bangert et al.](https://pubmed.ncbi.nlm.nih.gov/33483337/) reported persistence of specific immune populations during treatment. We reanalyzed the same samples. With the original two-marker compartment rule all nine treated samples had sufficient epidermal and immune cells. Epidermal WTAP and CCL27 and immune IL13 were detected in each. The tissue preparation enriched immune cells, which precludes inferring their tissue abundance from these captures.

| RNA compared with epidermal WTAP | 16 weeks, five specimens | One year, four specimens |
|---|---:|---:|
| Epidermal CCL27 | −0.20 | −0.60 |
| Immune IL13 | +0.30 | 0.00 |
| Immune CCL17 | +0.30 | −0.20 |
| Immune CCL22 | +0.10 | +0.60 |
| Stromal POSTN | +0.34 | +0.50 (three eligible) |

Entries are descriptive Spearman correlations between compartment log₂(1 + CPM) values. The two columns contain different specimens. They cannot measure change in the same person. At 16 weeks the WTAP–IL13 correlation ranged from −0.40 to +0.80 after omission of one person and was zero under the three-marker rule. At one year the CCL27 and CCL22 directions survived omissions, with only four samples. The number of specimens supporting the epidermal and stromal comparison fell from eight to three under the stricter rule, with no POSTN detections in the three remaining eligible samples.

**Interpretation.** A simple relationship between broad epidermal WTAP and IL13 is poorly supported. The study still cannot separate immune stimulation from an epithelial history effect. These RNA measurements do not establish cytokine secretion, signal strength or a fibroblast-dependent mechanism.

[Counts and denominators](../../analysis/research/runs/dv26_tenskin_v2/compartments.tsv) · [Both cutoffs and deletion sensitivity](../../analysis/research/runs/dv26_tenskin_v2/associations.tsv)

## 10C · Putting the day 30 accessibility difference in context

![Mouse accessibility and two clinical barrier studies](../../analysis/research/runs/dv26_tenplates_v1/Di26_F23.png)

The [8D observation](DIALOGUE_RECALL.md) was a positive day 30 difference near mouse Wtap in the [Naik study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5808576/). Using the same ATAC libraries, we counted other gene-boundary windows with at least as large an absolute difference. The pooled mean rank of each Wtap window was between the 80th and 90th percentiles. We also compared regions in this same rank band because the available range of shifts depends on starting position.

| Window | Day 30 shift, percentile points | All other windows | Same pooled rank band |
|---|---:|---:|---:|
| ±1 kb | +3.61 | 6,302/21,759 (29.0%) | 299/2,204 (13.6%) |
| ±2 kb | +4.72 | 3,995/21,759 (18.4%) | 124/2,170 (5.7%) |

The wider window stands out more. Both widths cover one boundary, and the target was selected after observing its day 30 difference. These fractions describe the distribution of the assay. They are not p-values. The day 180 ranges spanned zero in [8D](DIALOGUE_RECALL.md). The finding justifies checking that locus in comparable human epidermal cells, without implying persistence or a methylation mechanism.

[Reference counts and median absolute differences](../../analysis/research/runs/dv26_tencontext_v1/context.tsv)

## 10D · Clinical response does not guarantee a normal barrier measurement

[Ferrucci et al., Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8655442/) reported clinical response and forearm transepidermal water loss (TEWL) during dupilumab treatment. The paper gives separate counts. We bounded the number of EASI75 responders who started above the study's reference range and lacked documented normalization at each visit. EASI75 means at least 75% improvement in Eczema Area and Severity Index.

| Week | Clinical responders | Initially high without documented normalization | Possible overlap | Fraction of clinical responders |
|---|---:|---:|---:|---:|
| 4 | 42 | 65 | 29–42 | 69.0–100% |
| 16 | 57 | 62 | 41–57 | 71.9–100% |
| 32 | 63 | 60 | 45–60 | 71.4–95.2% |

At week 32, 11 of the 71 people with high baseline TEWL had documented normalization. That leaves 60 in a cohort of 78. Even if all 15 people without an EASI75 response belonged to those 60, at least 45 clinical responders would remain. These bounds use the reported cohort denominator. They cannot identify people, distinguish missing measurement from persistent elevation or establish that the same people remained outside the range across visits. The study's forearm reference is not a universal diagnostic threshold.

A [separate phase IV study, Fig. 2B and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC13695803/) enrolled 24 people with AD and 20 healthy volunteers. At week 16, the reported mean TEWL difference between lesional and nonlesional AD skin was +4.2 g/m²/h (95% CI −2.1 to +10.5). The difference from healthy skin was +12.3 (95% CI +7.0 to +17.6). An interval spanning zero does not establish equivalence. Using only a within-person reference could miss impairment shared by both sites. Neither study links those measurements to WTAP or recurrence.

[Logical bounds](../../analysis/research/runs/dv26_tencontext_v1/bounds.tsv) · [Published TEWL estimates](../../analysis/research/runs/dv26_tencontext_v1/tewl.tsv)

## What changes for the hypothesis?

Keep the [within-person persistence question](DIALOGUE_RECALL.md#a-narrower-hypothesis). Two design changes are important.

1. **Validate what counts as the same state.** Test whether cell labels retain their meaning across lesion, clearance and control sites using a broader identity panel independent of WTAP. Report cell-state abundance alongside within-state RNA. A difference that disappears under consistent labels would weaken a state-specific explanation.
2. **Separate clinical and functional recovery.** Verify clearance at the site, measure local immune activity, and include paired uninvolved skin and a comparable healthy reference for barrier measurements. Follow the same sites for later recurrence. A persistent WTAP contrast with comparable local inflammation would motivate testing function. Convergence with recovery would weaken the persistence hypothesis. Neither result alone would prove that WTAP mediates recall.

No new source linked these endpoints in the same people. The most useful next data are a longitudinal skin collection with those labels and outcomes or authorized sample-linked data from the [ExL cohort](DIALOGUE_RELAPSE.md) for the narrower between-person comparison.

## Execution records

- [10A/B first contract](Di26.tenskin_v1.json) and [corrected contract](Di26.tenskin_v2.json) · [Corrected code](dialogue_ten_skin_v2.py) · [Receipt](../../analysis/research/runs/dv26_tenskin_v2/receipt.json). The first run stopped at the exact count check before output. In GSM6190739 the float32 sum rounded 19,991,467 to 19,991,468. Version 2 validates integer-valued counts and sums as int64. The original check and design stayed fixed. Failure logs are preserved locally under raw_data/dv26/failed_tenskin_v1. A SciPy deprecation warning about a future sparse return type did not affect the verified totals.
- [10C/D contract](Di26.tencontext_v1.json) · [Code](dialogue_ten_context.py) · [Receipt](../../analysis/research/runs/dv26_tencontext_v1/receipt.json). Exact half-rank arithmetic reproduced all four reference counts, including ties. Enumerating responders among three clinical groups reproduced both bounds at all visits.
- [Figure contract](Di26.tenplates_v1.json) · [Code](dialogue_ten_plates.py) · [Receipt](../../analysis/research/runs/dv26_tenplates_v1/receipt.json). The two-page PDF was reviewed visually. Checks also recovered all cell partitions, compartment expression values, support flags and 20 correlations or omissions with their deletion ranges. These checks use the same inputs. Scientific acceptance remains unassessed.

The [source plan](DIALOGUE_TEN_PLAN.md) and contracts identify the accession files and prior summaries. To reproduce the two small clinical inputs, save the following tables as tab-delimited UTF-8 with LF endings and a final newline under raw_data/dv26/p9. These transcribe aggregate numerical facts from the two articles linked above.

**ferrucci.tsv**

```tsv
week	n	above_baseline	easi75	normalized
4	78	71	42	6
16	78	71	57	9
32	78	71	63	11
```

**tewl.tsv**

```tsv
week	comparator	difference	lower	upper
0	nonlesional	23.0	13.5	32.5
0	healthy	38.5	31.0	46.0
16	nonlesional	4.2	-2.1	10.5
16	healthy	12.3	7.0	17.6
```
