# What changed when the macrophage models met additional public data?

**Pe25-P01 · 26 December 2026 · exploratory follow-up**
[Eight reading questions](README.md) · [Figures 7–12](FIGURES.md) · [Original analyses](DIALOGUE_RESULTS.md) · [Prior designs](EXTENSION_PLAN.md) · [Literature and sample selection](DIALOGUE_EXTENSIONS.md)

The strongest result is a difference between two ways of disturbing a mature cavity macrophage. *Marco* was higher in both myeloid Gata6-loss datasets. It was lower under receptor blockade relative to stromal coculture. That distinction is easy to miss if all three comparisons are treated as equivalent losses of identity. They sample different populations under different conditions.

These comparisons use previously inspected Pestal outcomes and selected genes. Each comparison is descriptive. Ranges from dropping a chromosome or sample label measure sensitivity to those omissions. They do not quantify sampling uncertainty. Columns in different studies retain their original units.

## Phase 5 · How much PU.1 overlap survives accessibility matching?

[Phase 3](DIALOGUE_RESULTS.md) found a larger PU.1 overlap difference at distal KLF2 sites. Both factors could favor open DNA. Alternatively their binding could depend on each other at some sites. Comparing equally accessible windows addresses a prediction of the first account, with an important caveat. Accessibility itself could depend on either factor.

We kept all 5,018 original pairs and the original PU.1 calls. A pair qualified for ATAC comparison only when each 200 bp window mapped within one same-strand, same-chromosome block from mm10 to mm9 and back to exactly its start. This left 4,996 pairs. Distance refers to the original KLF2 window relative to a transcription start site. Each cell below gives **pairs retained / difference in percentage points** between the PU.1 overlap rates in KLF2-centered and matched control windows.

| Restriction | Under 2 kb | At least 2 kb |
| --- | ---: | ---: |
| Original pairs | 3,226 / +2.88 | 1,792 / +10.49 |
| Reciprocal placement | 3,214 / +2.92 | 1,782 / +10.49 |
| Tang, overlapping peaks with resting signal in both runs | 618 / −4.53 | 135 / +4.44 |
| Tang, also similar peak counts in both runs | 128 / −1.56 | 35 / −20.00 |
| Lavin, positive signal on both sides in both tracks | 2,537 / +0.51 | 1,072 / +4.29 |
| Lavin, within twofold in both tracks | 451 / −8.65 | 136 / +2.94 |
| Lavin, within √2-fold in both tracks | 149 / −8.05 | 37 / 0.00 |

**Peak counts.** [Tang et al., Figs. 1–3](https://doi.org/10.4049/jimmunol.2000258) provide a [union of ATAC peaks](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE116107). We used the nearest-center intersecting peak and averaged the two resting resident libraries within each experimental run. The within-run mean had to reach 1 count per million (CPM) on each side. All pairs with two peak assignments met this rule in both runs. The tighter rule allowed a difference of at most one log₂(CPM + 1) unit per run. The distal count went from 70 versus 64 PU.1 hits to 16 versus 23. This changes the set of sites as well as the estimated difference.

**Exact windows, added after inspecting those 35 pairs.** The [Lavin et al. study, Fig. 5A](https://doi.org/10.1016/j.cell.2014.11.018) provides two peritoneal macrophage ATAC tracks. We integrated the unzoomed signal over each mapped 200 bp window. Unrecorded bases contribute zero area. Ratios require positive area for each window in each track. The twofold rule retained 51 versus 47 distal hits. Omitting chromosomes one at a time gave +0.79 to +6.25 points. Tightening the rule left 12 versus 12. Just **eight** distal pairs passed both the Tang and twofold Lavin rules. The assays use different preparations and definitions of local signal. The PU.1 outcome and original matched pairs are shared across them.

**Implication for Q4.** The distal excess has not been shown to survive accessibility matching. The small, partly disjoint subsets leave the role of shared accessibility unresolved. The reversal in the small Tang subset does not establish antagonism. [Jarjour et al., Fig. 8](https://doi.org/10.1038/s41590-019-0382-5) previously compared BHLHE40 with the same source of PU.1 calls. The naive [BHLHE40 peak file](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3581128) intersects three full KLF2 intervals that also intersect PU.1, *Rara* p1159 and p1161 and *Bhlhe40* p5084. Neither mapped *Gata6* interval intersects either factor. These are candidate regions across preparations. Joint occupancy in one cell, direction and binding order remain unknown.

[Pair-level measurements](../../analysis/research/runs/pestal_dialogue_phase5_v1/paired_accessibility.tsv) · [All filters and omissions](../../analysis/research/runs/pestal_dialogue_phase5_v1/retention.tsv) · [Full intervals](../../analysis/research/runs/pestal_dialogue_phase5_v1/locus_context.tsv) · [Track areas and coverage](../../analysis/research/runs/pestal_dialogue_phase5b_v1/areas.tsv) · [All ratio thresholds and intersections](../../analysis/research/runs/pestal_dialogue_phase5b_v1/sensitivity.tsv)

## Phase 6 · Could recruitment explain high Klf2 after Klf4 loss?

A late origin reference may miss differences visible immediately after injury. [McQuattie-Pimentel et al., Fig. 8 and Supplementary Fig. 8](https://doi.org/10.1172/JCI140299) supplied four earlier and recovery comparisons in [GSE134397](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE134397). We compared donor-derived with resident alveolar macrophages (AMs) within each first injury and time. Positive values mean higher expression in the donor group.

| Injury and day | Donor / resident libraries | *Klf2* difference | Genome-wide ρ with Klf4 loss | Range omitting one SC label | ρ after time filter |
| --- | ---: | ---: | ---: | ---: | ---: |
| Bleomycin 21 | 5 / 5 | +0.120 | +0.068 | +0.042 to +0.096 | +0.051 |
| Bleomycin 60 | 5 / 5 | +0.012 | −0.089 | −0.114 to −0.050 | −0.100 |
| Influenza 4 | 5 / 5 | −0.295 | +0.096 | −0.002 to +0.162 | +0.095 |
| Influenza 60 | 4 / 4 | +0.120 | +0.032 | +0.003 to +0.051 | +0.022 |

The first estimate is a mean log₂(CPM + 1) difference. The rank correlations compare the origin differences with Pestal KO minus WT log₂(TPM + 1) across 10,545 complete genes with mean ≥1 CPM in each reference stratum. Both KLFs and five sorting markers were excluded from those correlations. The filter retained 9,946 genes after excluding strong shared temporal shifts in either injury. Restricting instead to genes with stable signs on omission and at least one log unit of origin difference gave ρ from −0.017 to +0.147 on 40–156 genes per stratum.

**Implication for Q6.** The early comparisons are both weakly positive, but *Klf2* itself moves in opposite directions. A single origin shift fits the Pestal pattern poorly. The early gates selected Siglec-F-low donors and Siglec-F-high residents, while both recovery gates selected high cells. The knockout itself alters Siglec-F. The 38 libraries come from different injury contexts and ages of response. Shared SC labels define omission blocks only. Recipient-level pairing and longitudinal tracking are unverified. A change in cellular composition, preferential survival or altered expression within one origin could each contribute. Demonstrating compensation requires a functional consequence of KLF2 within verified Klf4-deficient cells.

[Library labels and totals](../../analysis/research/runs/pestal_dialogue_phase6_v1/libraries.tsv) · [Marker responses and omissions](../../analysis/research/runs/pestal_dialogue_phase6_v1/markers.tsv) · [Gene universe](../../analysis/research/runs/pestal_dialogue_phase6_v1/genes.tsv) · [All sensitivity analyses](../../analysis/research/runs/pestal_dialogue_phase6_v1/comparison.tsv)

## Phase 7 · Which cavity responses separate?

The original KLF2 and GATA6 overexpression arms raised the possibility of a distinct KLF2 contribution to clearance. We asked a narrower question. When a perturbation reduces *Gata6*, do the same clearance-associated transcripts always move with it?

| RNA | Gata6 loss, Rosas | Gata6 loss, Okabe | Culture vs fresh LCM | ATRA vs culture | Stroma vs culture | BMS493 vs stroma |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| *Gata6* | −0.88 | −0.58 | −3.41 | +3.43 | +2.94 | −3.07 |
| *Icam2* | −0.56 | −0.56 | −5.90 | +1.25 | +2.12 | −1.70 |
| *Timd4* | −0.70 | −0.08 | −5.57 | +2.33 | +0.79 | −3.29 |
| *Marco* | +4.09 | +0.51 | +1.37 | +0.53 | +0.75 | −2.56 |
| *Socs3* | −1.17 | −0.69 | −1.32 | +0.52 | +1.84 | −1.53 |
| *Rarb* | −0.61 | −0.77 | −4.90 | +3.08 | +2.89 | −3.56 |

**Genetic loss.** [Rosas et al., Figs. 1–2](https://doi.org/10.1126/science.1251414) reported residual TIM-4 surface staining. [GSE47049](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE47049) has three MAS5 arrays per group, each pooled from two or three mice. [Okabe and Medzhitov, Fig. 2](https://doi.org/10.1016/j.cell.2014.04.016) provide two quantile-normalized arrays per group in [GSE56684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE56684). Each entry is the median probe difference in mean log₂(normalized signal + 1) within a platform. *Marco* rose in both, while *Timd4* fell by differing amounts. These contrasts concern recovered populations. Changes in composition or survival can produce the same pattern. RNA and residual surface protein can also differ.

**Maintenance.** [Buechler et al., Fig. 5A–C](https://doi.org/10.1016/j.immuni.2019.05.010) already established RAR-sensitive stromal maintenance. The last four columns use [GSE130815](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130815), mean log₂(unique-read CPM + 1) in established LCMs. The six conditions each have one macrophage library per batch (mbb336, mbb339 and mbb340). We used the LCM side of PDPN-positive stromal cocultures. We compared the BMS493 arm with direct coculture following the study design. The series labels alone do not prove identical donors or starting cell mixtures. *Timd4* and *Marco* both fell in that comparison. The separately deposited normalized values give the same directions (−3.01 and −2.62). *Tlr9* has zero count signal in several arms, so near-zero changes there are uninformative.

**Initiation.** [Okabe and Medzhitov, Fig. 6 and GSE56683](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE56683) allow a 24-hour factorial comparison in bone marrow-derived macrophages with two arrays per condition. The interaction subtracts the ATRA response without omental supernatant from that with supernatant. Both *Gata6* probes failed the Illumina detection criterion in every array. Their near-zero differences cannot decide whether ATRA initiates expression. *Socs3* had detectable signal on all eight arrays and rose with supernatant (+4.23) and with both cues (+3.82) relative to untreated cells. The interaction was −0.11. Simultaneous exposures cannot determine which signal has to arrive first.

**Implications for Q1, Q5 and Q8.** Retention of *Marco* after Gata6 loss can coexist with sensitivity to the stromal environment. The populations and interventions differ too much to attribute that contrast to a direct RAR pathway or to GATA6 independence. Distinguish an early endogenous response from later maintenance, and receptor RNA from uptake by a surviving cell. For Q2 and Q3, none of the arrays follows individual cells between compartments.

[Sample key](../../analysis/research/runs/pestal_dialogue_phase7_v2/samples.tsv) · [All probes and detection](../../analysis/research/runs/pestal_dialogue_phase7_v2/probes.tsv) · [All 13 genes and 11 contrasts](../../analysis/research/runs/pestal_dialogue_phase7_v2/contrasts.tsv) · [Counts, positive libraries and deposited values](../../analysis/research/runs/pestal_dialogue_phase7_v2/stromal.tsv)

## Phase 8 · When do the shared AM changes first become visible?

[Dörr et al., Fig. 2A–D](https://doi.org/10.1126/sciimmunol.abj0140) already distinguished prenatal and adult C/EBPβ requirements. The extension selects the genes that converged or diverged with the Pestal Klf4 contrast. We reused the adult [complete pairs](../../analysis/research/runs/pestal_dialogue_verify_v2/joined.tsv) and added E18 precursor RNA and adult chromatin from [GSE173970](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173970).

| Gene | E18 Cebpb loss | Adult Cebpb loss, low / high CD11b | Adult Klf4 loss | Adult WT C/EBPβ IPs with a local peak | Adult ATAC, Cebpb loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| *Car4* | −5.44 | −4.71 / −5.58 | −5.49 | 0/2 | −3.20 |
| *Perp* | −6.47 | −1.76 / −3.95 | −2.32 | 2/2 | −3.14 |
| *Cpne5* | −1.66 | −2.96 / −4.40 | −4.01 | 2/2 | −1.74 |
| *Fcgr2b* | +2.50 | +2.95 / +3.88 | −4.28 | 2/2 | +1.18 |
| *Klf2* | +0.37 | −1.11 / −1.36 | +1.89 | 2/2 | +0.05 |
| *Pparg* | −4.35 | −1.83 / −2.78 | +0.06 | 0/2 | +0.00 |

RNA effects compare KO to its own WT group on mean log₂(CPM + 1) for Cebpb or log₂(TPM + 1) for Klf4. Seven E18 libraries (three WT, four KO) were separate from adult AMs. Embryo and litter nesting remain unknown. Both adult Cebpb strata reuse the same four controls. The ATAC contrast uses three WT and three KO adult libraries without a corresponding CD11b split. Differences in surviving cells can affect all these measurements.

For each unique Ensembl release 90 gene, we tested the annotated start ±2 kb in GRCm38. We converted inclusive peak annotations to half-open intervals. The two WT ChIP peak sets (GSM6138980 and GSM6138982) were scored separately. Both can hit a window at different positions. We summed normalized counts from all intersecting ATAC peaks per library before taking log differences. A peak can contribute to multiple genes. An empty window would have no ATAC estimate. **+0.00 for Pparg is a measured +0.0037 after rounding.** Alternative promoters, distal regulation and isoform usage remain outside this comparison.

**Implication for Q7.** The three shared decreases are already visible at E18 under Cebpb loss. Two have local adult binding support while *Car4* loses local accessibility without a called peak nearby. Among 100 non-panel genes closest in adult WT expression to each of the six examples, 33–52% had a peak in both IP windows. Local binding alone is therefore a weak discriminator. *Fcgr2b* provides a useful counterexample with binding in both IPs and opposite RNA directions between knockouts. The data support examining these loci separately. They contain neither early Klf4 loss nor matched KLF4 occupancy, so they cannot order the factors or establish cooperation.

[Marker panel](../../analysis/research/runs/pestal_dialogue_phase8_v2/stage.tsv) · [11,121 genes](../../analysis/research/runs/pestal_dialogue_phase8_v2/features.tsv) · [Peak-to-window links](../../analysis/research/runs/pestal_dialogue_phase8_v2/peak_links.tsv) · [Expression-matched context](../../analysis/research/runs/pestal_dialogue_phase8_v2/context.tsv)

## Reproduction and corrections

The [pre-run plan](EXTENSION_PLAN.md) covers Phases 5–8. The additional track comparison was specified separately after observing Phase 5. Raw inputs remain outside Git. Each contract fixes paths and SHA-256 hashes. Receipts identify the committed code and exact outputs. The checks verify arithmetic or input structure on the same data. No result changes a scientific acceptance decision.

| Phase | Frozen contract and entrypoint | Run record | Readback |
| --- | --- | --- | --- |
| 5 | [Contract](dialogue_phase5_v1.json) · [Script](dialogue_phase5.py) | [Receipt](../../analysis/research/runs/pestal_dialogue_phase5_v1/receipt.json) | [Checks](../../analysis/research/runs/pestal_dialogue_phase5_v1/checks.tsv) |
| 5b | [Contract](dialogue_phase5b_v1.json) · [Script](dialogue_phase5b.py) | [Receipt](../../analysis/research/runs/pestal_dialogue_phase5b_v1/receipt.json) | [Checks](../../analysis/research/runs/pestal_dialogue_phase5b_v1/checks.tsv) |
| 6 | [Contract](dialogue_phase6_v1.json) · [Script](dialogue_phase6.py) | [Receipt](../../analysis/research/runs/pestal_dialogue_phase6_v1/receipt.json) | [Checks](../../analysis/research/runs/pestal_dialogue_phase6_v1/checks.tsv) |
| 7 | [Contract](dialogue_phase7_v2.json) · [Script](dialogue_phase7_v2.py) | [Receipt](../../analysis/research/runs/pestal_dialogue_phase7_v2/receipt.json) | [Checks](../../analysis/research/runs/pestal_dialogue_phase7_v2/checks.tsv) |
| 8 | [Contract](dialogue_phase8_v2.json) · [Script](dialogue_phase8_v2.py) | [Receipt](../../analysis/research/runs/pestal_dialogue_phase8_v2/receipt.json) | [Checks](../../analysis/research/runs/pestal_dialogue_phase8_v2/checks.tsv) |

- **Source files.** Use GEO series and sample supplementary files named in the contracts. For the arrays, the local numbered matrix files are GEO series matrices, and platform annotations are GPL1261 and GPL6887. The [Ensembl GRCm38 release 90 annotation](https://ftp.ensembl.org/pub/release-90/gtf/mus_musculus/Mus_musculus.GRCm38.90.gtf.gz) also supports the RNA joins. Use the [forward](https://hgdownload.soe.ucsc.edu/goldenPath/mm10/liftOver/mm10ToMm9.over.chain.gz) and [return](https://hgdownload.soe.ucsc.edu/goldenPath/mm9/liftOver/mm9ToMm10.over.chain.gz) UCSC chains.
- **Supplementary search, 26 December 2026.** Query `GSE63338 GSM1545949 peritoneal cavity ATAC macrophages Lavin Figure 5 enhancer`. Checked the published [Lavin Fig. 5A](https://pubmed.ncbi.nlm.nih.gov/25480296/), the [GEO series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE63338), [Perit1](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1545949) and [Perit2](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1545950) sample descriptions and mm9 processing. The reader checks covered bases and total signal against each BigWig header and verifies window integration by a separate cumulative calculation. [Earlier literature and query record](DIALOGUE_EXTENSIONS.md#search-and-source-record).
- **Phase 7 amendment.** [Version 1](dialogue_phase7_v1.json) [stopped](../../analysis/research/runs/pestal_dialogue_phase7_v2/failed_receipt.json) on repeated blank probe IDs. Version 2 drops unkeyed raw rows and requires unique matches for every analyzed Illumina probe. Detection support means P < 0.05 in at least two arrays in that series. Probe medians retain weak probes and show detection flags and supported-only estimates separately. A detection flag takes precedence over a mixed-sign dot in Figure 10.
- **Phase 8 amendment.** [Version 1](dialogue_phase8_v1.json) [stopped](../../analysis/research/runs/pestal_dialogue_phase8_v2/failed_receipt.json) on 55 count IDs without matching annotation IDs on noncanonical scaffolds. Version 2 checks all 83,385 canonical peak IDs against their coordinates and keeps all 83,508 count rows for normalization. The reported windows are confined to chromosomes 1–19, X and Y.
- **Audit.** From the repository root, run `python analysis/scripts/research_gate.py verify analysis/research/runs/pestal_dialogue_phase8_v2/receipt.json` or substitute another successful receipt above. A fresh execution requires the contracted inputs and a new run directory. The failed receipt copies record the earlier attempts.
