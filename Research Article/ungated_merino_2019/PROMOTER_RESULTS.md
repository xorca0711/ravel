# Merino19-P01 · Day-7 promoter CpG results

Day-7 differences are anti-NKG2C minus isotype, in percentage points of average beta. A complete CpG uses all seven source-confirmed donor pairs. Gray in the paired figure marks a missing pair value. Each promoter summary is the median across its complete CpG donor medians.

| Promoter | Complete / annotated | Promoter summary | CpG median range | Negative / positive medians | Mixed donor signs |
|---|---:|---:|---:|---:|---:|
| PDCD1 | 6 / 6 | −3.745 | −9.404 to +1.427 | 5 / 1 | 5 / 6 |
| LAG3 | 9 / 10 | −0.343 | −5.271 to +0.606 | 7 / 2 | 9 / 9 |
| TIGIT | 6 / 6 | −4.545 | −9.606 to +2.125 | 4 / 2 | 4 / 6 |

LAG3 cg09975215 had six usable pairs and remains visible in the site and donor tables. The other promoters' complete CpG medians also span zero. The background contains 187,543 complete, nontarget promoter CpGs, with median −0.006 pp and 5th–95th percentile range −5.881 to +3.433 pp. The background distributions are descriptive because CpGs and donor contrasts share samples and can be correlated. No significance test was applied. [Probe-level summaries](../../analysis/research/runs/merino19_promoter_v1/sites.tsv) · [Promoter summaries](../../analysis/research/runs/merino19_promoter_v1/promoters.tsv) · [Background](../../analysis/research/runs/merino19_promoter_v1/background.json)

An independent chunked pandas read rejoined original matrix columns through the audited GEO map. It checked all 154 donor-by-CpG records including missingness, then recomputed complete-CpG medians, sign counts, mixed signs and promoter summaries. [Check script](scripts/verify_promoter_values.py) · [Readback receipt](../../analysis/research/runs/merino19_readback_v1/receipt.json) · [Original execution receipt](../../analysis/research/runs/merino19_promoter_v1/receipt.json)

The pattern supports an overall shift toward lower beta for this explicitly annotated probe panel, with variation across sites and donors. Comparability to Fig. 8B is limited by unresolved original probe IDs and aggregation. The source contrast concerns the measured bulk state during stimulation. It cannot identify retention after withdrawal or distinguish within-cell changes from shifts in culture composition.
