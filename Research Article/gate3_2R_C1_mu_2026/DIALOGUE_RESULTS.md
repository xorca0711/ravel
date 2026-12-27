# Mu · What the transfer and chromatin data can resolve

**Mu26-P01 · 27 December 2026**

[Figure gallery](FIGURES.md) · [Nine-figure PDF](../../analysis/research/runs/mu26d_publication_v1/Mu_2026_gallery.pdf) · [Five-phase plan](DIALOGUE_FEASIBILITY.md) · [Sources and receipts](EVIDENCE.md) · [Mu et al., Nature Aging](https://doi.org/10.1038/s43587-026-01175-2)

**Two physiological findings held up.** The myeloid transfer difference in endurance extended to lung structure. Aged T3 donor cells also contributed more circulating blood cells through secondary transplantation. **The molecular evidence was mixed.** Only three of 16 inflammatory promoters had a common direction across both histone marks and accessibility that survived all single-library omissions. The separate marrow comparison was sensitive to sequencing depth.

These are descriptive reanalyses of the same study. We knew the publication and [earlier Ravel results](RESULTS.md) before freezing the new comparisons. Donor pools, tissue nesting and mouse identities remain incompletely specified. Omission ranges measure sensitivity to one value, not sampling uncertainty. Here T3 denotes induced SIRT3 overexpression. Each comparison uses its own reported controls.

## 1. Does the lineage contrast extend to lung structure? · Q8

The [original treadmill analysis](../../analysis/research/runs/mu2026_s3_v1/contrasts.tsv) found a larger T3 difference after myeloid transfer than T-cell transfer. Two weeks after transfer, relative alveolar size showed the same lineage pattern. Smaller airspaces and better endurance occurred in the same experimental arms. The files do not link the outcomes within individual recipients.

| Young recipients | Control mean | T3 mean | T3 / control | Omit one value | Endurance difference |
|---|---:|---:|---:|---:|---:|
| Myeloid cells | 1.000 | 0.567 | 0.567 | 0.543–0.585 | +26.58 min |
| T cells | 0.659 | 0.647 | 0.982 | 0.929–1.022 | +1.32 min |

Each lung arm supplied six values. The four group means agree with the publisher after accounting for a different column order in the summary. The workbook does not establish a common normalization denominator or how fields were combined. We therefore compared the within-lineage ratios. Their ratio was **0.578** (omission range 0.553–0.610), assuming multiplicative normalization within each lineage. The T-cell ratio crossed one on omission. Inverted-screen latency increased in both arms, so the lineage pattern is endpoint-specific. [Fig. 7f values](../../analysis/research/runs/mu26d_lung_v1/observations.tsv) · [Means](../../analysis/research/runs/mu26d_lung_v1/summaries.tsv) · [Contrasts](../../analysis/research/runs/mu26d_lung_v1/contrasts.tsv)

[Separate lung comparisons](../../analysis/research/runs/mu26d_context_v1/contrasts.tsv) showed ratios of 0.683 after marrow transplantation and aging (Fig. 3j, 8/8) and 0.466 after mixed splenocyte transfer (Fig. 6j, 9/6). Follow-up and source populations differ. Neither endpoint locates the effect in epithelial repair. Comparable early injury, recovery trajectories and AT2-derived AT1 cell counts would separate less damage from more complete repair.

## 2. How long does the reconstitution advantage last? · Q1, Q4, Q6

| Extended Data Fig. 2 | Cre / T3 values | Cre mean (%) | T3 mean (%) | Difference (percentage points) |
|---|---:|---:|---:|---:|
| Competitive, 4 weeks | 14 / 14 | 11.32 | 27.79 | +16.47 |
| 8 weeks | 14 / 14 | 9.34 | 26.39 | +17.04 |
| 12 weeks | 14 / 14 | 11.61 | 30.02 | +18.40 |
| 16 weeks | 14 / 14 | 10.76 | 31.38 | +20.63 |
| Serial, primary | 9 / 8 | 18.13 | 34.39 | +16.26 |
| Serial, secondary | 9 / 10 | 14.41 | 25.32 | +10.92 |
| HSC 7-AAD positivity | 10 / 8 | 18.88 | 11.56 | −7.32 |

The first six rows measure donor-derived peripheral blood cells. The last row measures loss of membrane integrity in a separate HSC assay. All directions persisted on single-value omission. The secondary difference ranged from +8.55 to +12.55 points. No time points were paired and no primary-to-secondary retention fraction was inferred. [Values](../../analysis/research/runs/mu26d_blood_v1/observations.tsv) · [Checked means](../../analysis/research/runs/mu26d_blood_v1/summaries.tsv) · [Sensitivity](../../analysis/research/runs/mu26d_blood_v1/contrasts.tsv)

**Q1.** In the [separate recall cultures](../../analysis/research/runs/mu2026_s1_v1/contrasts.tsv), early priming increased TNF by 410 pg/mL in Cre and 202 in T3 without late priming. This difference could reflect weaker initial activation or a different response among equally activated cells. A precursor division history linked to descendant recall would distinguish them.

**Q4.** Better blood production and weaker recall coexist at group level. The same HSCs were never assayed for both outcomes. A link between prior training and regenerative output at comparable stress would identify a cost of memory.

**Q6.** Secondary transplantation tests durability during continued expression. Late induction after established decline and a pre-intervention functional baseline would be needed to assess reversal.

## 3. Do histone changes point to the same promoters? · Q2, Q3

We matched GEO records to ENA runs and processed all 16 deposited mm10 tracks from aged HSCs. [ATAC](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307123) has 3 + 3 libraries, [H3K18la](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307432) has 2 + 2 and [H3K4me3](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE335257) has 3 + 3. The H3K4me3 deposit labels controls WT. Equivalence to the paper's Mx1-Cre controls remains unverified. We used actual bedGraph payloads for that series despite a generic bigWig description. [Library map and coverage](../../analysis/research/runs/mu26d_promoters_v1/libraries.tsv)

**Scope change from the plan.** The compressed reads exceeded available local storage. Read-level quality control, alignment, calibrated occupancy and reconstruction of the original peak enrichment remain open. The [new contract](dialogue_promoters_contract_v1.json) asks a narrower question about relative signal within each released track. This preserves the [earlier S4 limits](CLOSEOUT.md#s4-bulk-chromatin-eligibility).

For each autosomal coding gene, we selected the longest curated RefSeq transcript and averaged signal in a 2 kb window centered on its transcription start site. We ranked windows within each library, then compared mean percentile ranks between T3 and control. A separate scaling divided each window by the sum across promoter windows. We matched each of 16 prespecified inflammatory genes to five background promoters with similar control ranks in all three assays. The panel was chosen after reading the paper and before viewing promoter signals.

| Eligible set | Both marks agree by rank | Agree under alternative scaling | Both agree and retain signs on omission | All three assays agree and retain signs |
|---|---:|---:|---:|---:|
| Inflammatory promoters | 14 / 16 | 12 / 16 | 5 / 16 | 3 / 16 |
| Matched promoters | 42 / 80 | 44 / 80 | 5 / 80 | 3 / 80 |
| All eligible | 9,916 / 19,823 | 9,890 / 19,823 | 2,181 / 19,823 | 566 / 19,823 |

The primary rule required signal in at least one library per group and assay. Requiring signal in every library excluded *Il1b*. Agreement remained 13/15 versus 38/75 matched promoters, with 5/15 versus 3/75 retaining both signs on omission. Matching on noisy control ranks and using only two H3K18la libraries per group limit interpretation. [Agreement counts](../../analysis/research/runs/mu26d_gallery_v1/agreement.tsv) · [Panel](../../analysis/research/runs/mu26d_promoters_v1/panel.tsv) · [Reference matches](../../analysis/research/runs/mu26d_promoters_v1/matches.tsv) · [All windows](../../analysis/research/runs/mu26d_promoters_v1/promoters.tsv)

**Direction matters.** Seven panel promoters ranked higher across all three assays and two ranked lower. Only *Ccl2* (higher), *Rela* and *Stat3* (lower) retained agreement after every single-library omission. At *Il6*, both histone ranks decreased while accessibility increased. The H3K4me3 direction at *Il6* also depended on scaling. The observations favor a locus-specific interpretation over uniform loss of inflammatory marks. They do not identify transcription, protein activity or the cells carrying both marks.

**Q2** still needs a withdrawal interval linked to later descendant recall. **Q3** requires distinguishing new deposition from removal of H3K4me3 and measuring the relevant metabolite and enzyme activity. The [four archived RNA profiles](../../analysis/research/runs/mu2026_s4_rna_v1/hsc_counts.tsv) provide respiratory transcript context only.

## 4. Can cell composition explain the marrow difference? · Q5

The [GSE307908 release](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307908) gives one GRCm39 fragment file per genotype. We counted each fragment row once. At ≥1,000 autosomal fragments, 7,355 Cre and 5,757 T3 barcodes remained. Median depth was 13,226 and 19,561 respectively. Four non-overlapping marker sets defined broad accessibility groups. A unique leading group needed at least two distinct marker genes. Ambiguous barcodes remained unassigned (40.7% Cre and 41.0% T3). These groups are proxies. We could not verify the original cell annotations or recover a barcode-to-mouse key. [Quality](../../analysis/research/runs/mu26d_fragments_v1/quality.tsv) · [Marker and endpoint loci](../../analysis/research/runs/mu26d_fragments_v1/sites.tsv) · [Group estimates](../../analysis/research/runs/mu26d_fragments_v1/composition.tsv)

| Marker rule and minimum depth | Observed | Equal group shares | Equal group and depth shares |
|---|---:|---:|---:|
| Distinct genes, 1,000 | −0.533 | −0.528 | −0.317 |
| Marker fragments, 1,000 | −0.533 | −0.524 | −0.319 |
| Distinct genes, 4,000 | −0.469 | −0.456 | −0.187 |

Values are T3 minus Cre in mean promoter fragments per 10,000 autosomal fragments per retained barcode. The 16 endpoint genes are separate from the markers. Reweighting to average shares among common groups had little effect. Balancing twofold depth bins as well reduced the difference substantially. The residual could reflect depth variation within bins, unmeasured cell states or batch. [Reweighting table](../../analysis/research/runs/mu26d_fragments_v1/standardized.tsv)

The myeloid marker group comprised 10.4% in each file under the primary rule. The [blood measurements](../../analysis/research/runs/mu2026_s2_v1/summaries.tsv) concern a different population. They showed a lower aged myeloid fraction alongside higher lymphocyte counts in a separate cohort. Neither comparison identifies clone selection versus a fate change within the same HSC. That requires lineage-linked output. Marrow mixture weights cannot adjust the separate sorted HSC assays.

## 5. What reaches the recipient? · Q7

All final recipients below were young wild-type mice. The two endpoint columns give the first group minus the second. Mice in the T3 comparison received mixed splenocytes from aged marrow chimeras. The lineage-enriched transfers appear separately in Phase 1.

| Transfer comparison | IL-6-high fraction among CD68⁺ cells | Treadmill endurance |
|---|---:|---:|
| Old vs young source (Fig. 4) | +18.16 points at week 6 | −20.70 min at week 2 |
| Anti-IL-1β vs IgG with old cells (Fig. 5) | −10.24 points at week 2 | +18.31 min at week 1 |
| T3 vs Cre source (Fig. 6) | −15.21 points at week 4 | +17.20 min at week 4 |

[Recipient groups, sample sizes and means](../../analysis/research/runs/mu26d_gallery_v1/recipient.tsv) · [Original transfer contrasts](../../analysis/research/runs/mu2026_s3_v1/contrasts.tsv)

The blockade began before transfer. These data support an IL-1β-sensitive recipient response. No experiment combined blockade with the two SIRT3 donor conditions. The apparent parallel does not establish mediation. Host-derived progeny challenged after donor-cell clearance and resolution would be needed to test feedback into recipient marrow.

**What changed overall.** The strongest extension is a second tissue endpoint following the lineage-specific endurance pattern. The molecular results narrow the persistence question to a few relatively stable loci, while depth sensitivity cautions against attributing the marrow difference to a cell-intrinsic change. A withdrawal and recovery comparison with identified descendants is still the crucial missing observation. All runs remain exploratory.
