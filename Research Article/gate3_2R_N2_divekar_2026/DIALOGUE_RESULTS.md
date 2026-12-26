# RNA methylation, gene silencing and inflammatory memory

[Subsequent paired skin analyses](DIALOGUE_SKIN.md) · [Current integrated report](../../analysis/research/runs/dv26_adplates_v1/Divekar_integrated_report.pdf)

[Previous 12-page edition](../../analysis/research/runs/dv26_publication_v1/Divekar_integrated_report.pdf) · [Figures and plotted data](DIALOGUE_FIGURES.md) · [Source decisions and execution](DIALOGUE_EVIDENCE.md) · [Original proposal](DIALOGUE_PLAN.md) · [Follow-up across the same genomic regions](DIALOGUE_FOLLOWUP.md)

**Di26-P01 · 25 December 2026 · Exploratory reanalysis.** In the [Divekar preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/), loss of RNA writer factors interfered with the establishment of promoter methylation. An already silent reporter remained largely silent during the short maintenance assay. The seven questions ask where the effect is selective, what methylation accompanies during a change of cell state, and how a cell’s earlier history might affect its later response.

**The most informative result concerns individual repeat copies.** Most of the strongest LTR5_Hs RNA increases recurred in the second matrix group. Nearby genes also tended to increase, although comparable controls reduced the size of the difference. During normal capacitation in another study, many LTR5_Hs intervals gained methylation and lost accessibility together. A sizeable subset gained methylation without losing accessibility. Those observations narrow the question to specific genomic intervals. They cannot identify a causal path from an RNA mark to later transcription.

## What the seven questions gained

| Question | What changed after the analysis | What remains open |
|---|---|---|
| Q1 · WTAP at a promoter | Agreement between two early proximity lists enriched for a consistent CD55 phenotype. Most twice-listed genes still lacked that pattern. | Whether WTAP can help organize silencing with an intact, catalytically inactive writer. |
| Q2 · Reader partners | YTHDC1 switched direction between guide libraries. A uniform CRISPRoff preference is a weak starting assumption for this reader. | Which partners a reader engages at a particular promoter. |
| Q3 · RNA source and DNA target | Large changes concentrated at a reproducible subset of repeat intervals. | Whether their RNA affects the source copy in cis or another copy in trans. |
| Q4 · Initiation or stabilization | Methylation and accessibility often changed together, with informative exceptions. | Which event comes first, and whether synthesis or decay changes RNA abundance. |
| Q5 · Pluripotency | A nearby gene association survived tighter matching at reduced magnitude. Only ALPG from the six-gene panel entered that comparison. | Whether changing a repeat alters the transition itself. |
| Q6 · Response to a subsequent challenge | The closest public time course changes its donor count around the first stimulus. A matched individual response could not be estimated. | Whether two equally silent groups differ in the probability or duration of reactivation. |
| Q7 · Skin memory | Barrier RNA responses diverged between donors. WTAP RNA occurred in several cell groups and its bulk contrast varied by probe. | Whether previously inflamed epidermis retains a WTAP-dependent change that affects later barrier repair. |

## Phase 1 · What did the two screens agree on?

A positive difference here means more enrichment in the CRISPRoff CD55-positive sort than in CRISPRi. These are author log₂ enrichment differences, separate from the arrayed fluorescence ratio. The [eligibility audit](../../analysis/research/runs/dv26_screen_v1/eligibility.tsv) retained 18,149 and 18,551 labels in libraries A and B, with 17,498 shared. The width filter conservatively excludes labels of at least 11 characters because of S2 clipping. This leaves some genuine long symbols out.

| In 24-hour APEX2 lists | Both differences positive | Fraction |
|---|---:|---:|
| Both | 82 / 223 | 36.8% |
| One | 254 / 876 | 29.0% |
| Neither | 4,299 / 16,399 | 26.2% |

The first two groups differed by **7.8 percentage points**. Standardizing the one-list group to the score distribution of the two-list group raised its fraction to 30.4%, leaving a 6.3-point gap. This sensitivity analysis reuses both editor scores. Both individual libraries favored the two-list group and deleting one gene could not reverse the ordering. [Group estimates](../../analysis/research/runs/dv26_screen_v1/groups.tsv) · [Decile weights](../../analysis/research/runs/dv26_screen_v1/adjustment.tsv)

WTAP and VIRMA favored CRISPRoff in both libraries. METTL3 and YTHDC1 changed sign. SETDB1 can be essential to both editors even when their difference is small or negative. APEX2 lists reflect CLTA in HEK293T cells and the pooled screens measure CD55 in K-562 cells. A missing list entry cannot be interpreted as zero protein. METTL3 remains in S5 and the late bait label is ambiguous, as documented in the [earlier S2 analysis](RESULTS.md).

**Review.** Proximity can help select factors worth examining. The screen provides limited specificity for reader action. Continue to examine individual repeats and different contexts without assuming the same protein mechanism.

## Phase 2 · Is the HERV-K response concentrated?

[Zhang et al., Figs. 2, 3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12038396/) had already reported effects of METTL3 loss on LTR5_Hs activity and nearby genes. We examined how reproducible and concentrated the changes were within their data. GSE274217 contains two expanded-potential groups labeled **num1** and **num15**. The released names do not establish the exact mapping to GEO clones 1 and 2. Report them separately. The naïve and primed libraries differ in clone identity.

| RNA feature | P2 vs. P0, num1 / num15 (log₂) | P3 vs. P0, num1 / num15 (log₂) |
|---|---:|---:|
| LTR5_Hs | +1.49 / +1.64 | +2.53 / +2.45 |
| HERVK-int | +1.89 / +3.08 | +2.55 / +3.95 |
| LTR7 | −0.35 / −0.37 | −0.92 / −0.76 |
| HERVH-int | −0.11 / +0.40 | −1.18 / +0.05 |
| L1HS | +0.04 / +0.85 | +0.18 / +1.25 |

P2 and P3 are successive passages after doxycycline withdrawal. P3 measures continuing exposure. Dose withdrawal, passage, composition and cell state may all contribute. The separate [family table](../../analysis/research/runs/dv26_repeat_v1/family.tsv) and [sums of assigned intervals](../../analysis/research/runs/dv26_repeat_v1/reconcile.tsv) agree to the reported precision. They share source reads.

### Large increases recur within a subset

Of 558 assigned LTR5_Hs intervals, 256 increased in num1 and 252 in num15. Select the largest 56 increases by linear change in num1 and **53/56** increased in num15, against 252/558 overall. Reverse the selection and **50/56** increased in num1, against 256/558. The overall rank correlation was 0.39. The largest interval accounted for about 26% of the sum of absolute changes in each group. Omitting it left positive net changes in both. For HERVK-int, 21/21 top intervals increased in the other group in either direction. [Selection and influence table](../../analysis/research/runs/dv26_repeat_v1/concentration.tsv)

High expression and shared mapping rules may favor the same intervals. Read assignment by SQuIRE does not certify a unique RNA origin. The sense-RNA enrichment in the original study used a consensus sequence. We could not use it to assign m⁶A to a specific copy.

### What changes near these intervals?

Of 558 LTR5_Hs intervals, 528 remained after excluding blacklist overlap and absence of single-read mappability. Requiring baseline expression in both groups and an annotated start site within 100 kb left 184, representing 172 distinct nearest genes. The control pool had 9,135 genes assigned to other expressed LTRs. A control gene could be reused, so a pair count exceeds the number of distinct controls. The comparison is conditional on baseline detectability.

| Host-gene comparison | Focal genes / distinct controls | num1 | num15 |
|---|---:|---:|---:|
| All eligible focal genes versus entire control pool | 172 / 9,135 | +0.17 | +0.30 |
| Nearest matched controls | 172 / 126 | +0.23 | +0.35 |
| Close matches only | 103 / 92 | +0.10 | +0.24 |
| Both repeat RNA changes positive, exploratory subset | 75 / 58 | +0.39 | +0.69 |

Values are differences in **mean P2-versus-P0 log₂ host response**. The 103 close matches had residual standardized differences below 0.06 across all six covariates. For that subset, omitting each chromosome in turn gave +0.03 to +0.19 and +0.18 to +0.38. These are sensitivity ranges. The close-match median in num15 was only +0.04. The smaller comparison changes both the retained genes and balance. Restricting to repeats that increased in both groups selects on observed outcomes. [Selection](../../analysis/research/runs/dv26_host_v1/selection.tsv) · [Balance](../../analysis/research/runs/dv26_host_v1/balance.tsv) · [Host differences](../../analysis/research/runs/dv26_host_v1/host.tsv)

Only ALPG from the external panel qualified. Removing this gene left the full matched comparison nearly unchanged. P2-only 4C signal at ALPG and DNMT3L cannot show contact gain or identify the source repeat. A nearby HERVK-int annotation within 2 kb is an adjacency flag. Integrity and solitary-LTR status remain unresolved.

### Accessibility as a separate readout

Across 528 eligible intervals the median log₂ accessibility change was +0.81 in P2 versus P0. In the separate drug series, WT with inhibitor versus WT control gave +0.26. Under inhibitor, TFAP2C knockout versus WT gave −0.30. The two comparisons are compatible with a role for TFAP2C. The absent untreated knockout prevents estimating a genotype-by-drug interaction. [Per-interval measurements](../../analysis/research/runs/dv26_host_v1/element.tsv)

**Review.** The repeat-family change survives removal of the largest locus. The nearest-gene comparison is suggestive and sensitive to matching. It cannot support a broad pluripotency claim. The next comparison asks about normal chromatin changes in different cells.

## Phase 3 · Does methylation gain coincide with lower accessibility?

We compared day 0 with day 10 of normal capacitation in [GSE218512](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218512). Within each line, a CpG dyad had to be covered in at least two preparations per stage. Methylation fractions give each retained dyad equal weight within a repeat and each eligible repeat equal weight in the family mean. ATAC tracks were combined within stage. The assays align by line, genomic interval and stage.

| Line | Family | Intervals | Mean methylation, day 0 → 10 | Mean accessibility change (log₂) | Intervals losing access among those gaining methylation |
|---|---|---:|---:|---:|---:|
| HNES1 | LTR5_Hs | 508 | 12.4% → 46.1% | −0.24 | 310 / 446 |
| Reset H9 | LTR5_Hs | 332 | 13.4% → 52.3% | −0.48 | 219 / 267 |
| HNES1 | LTR7 | 1,945 | 36.5% → 62.7% | +0.34 | 496 / 1,547 |
| Reset H9 | LTR7 | 1,305 | 40.8% → 70.1% | +0.20 | 382 / 990 |
| HNES1 | L1HS | 776 | 31.4% → 65.0% | −0.002 | 356 / 679 |
| Reset H9 | L1HS | 442 | 29.5% → 66.9% | −0.05 | 255 / 390 |

The within-family pattern differs from the shift in the average. Among LTR5_Hs copies, rank correlations of methylation gain with change in accessibility were −0.56 and −0.50. After matching on starting methylation, accessibility, CpG density and mappability, the higher-gain half lost an additional 0.58 and 0.57 log₂ units relative to matched lower-gain intervals. Even LTR7 showed a negative within-family association although its mean accessibility rose. [All coverage rules](../../analysis/research/runs/dv26_joint_v1/stages.tsv) · [Matched sensitivity](../../analysis/research/runs/dv26_joint_v1/matched.tsv)

**Coverage matters.** With at least two reads per dyad, 217 HNES1 and 37 reset H9 LTR5_Hs intervals survived. With three such dyads required, only 75 and 3 survived. Direction at the less stringent settings was similar. The strict H9 subset is too sparse for a broad conclusion. Very small changes count in the sign summaries. Overlapping segments, starting-state dependence, subpopulation shifts and sparse measurements restrict interpretation.

**Review.** Lower accessibility often accompanies a gain, but 136 and 48 methylation-gaining LTR5_Hs intervals lacked that decrease. This is a reason to examine discordant loci. The linked RNA series has gene counts without repeat-specific rows. Temporal order, RNA degradation, an m⁶A effect and cell-level coupling remain unresolved.

## Phase 4 · Does a later challenge reveal different silencing histories?

The [primary T-cell study, Fig. 1b–c](https://pmc.ncbi.nlm.nih.gov/articles/PMC13336058/) reports restimulation on days 9, 18 and 27. Panel b averages four donors except day 10, when it averages two. The supplementary workbook lists reagents. The source-data file covers Fig. 5. The published surface-expression profiles provide a precedent for observing silencing through stimulation, without the donor-level measurements needed here. Day-28 RNA labels 1 and 2 differ from WGBS labels 3 and 4.

**Decision.** Close this phase as a qualified source assessment. No reactivation estimate is warranted. The decisive evidence would compare both CLTA writer fusions after editor clearance at matched initial expression, with a common stimulus, unstimulated samples and measurements separating initial activation from return to silence.

## Phase 5 · What can skin data reveal about inflammatory memory?

### 5A. Acute cytokines

The [3D skin models](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243634) gave contrasting donor responses. Under combined IL-4 and IL-13, WTAP RNA changed by −0.025 and −0.058 log₂ units after median-ratio normalization. With library-size normalization the changes were −0.190 and +0.034. FLG changed by **+0.51 and −3.13** and KRT1 by +0.23 and −1.45. The two FLG repeats from donor 1 even differed in sign. S100A9 decreased and SERPINB3 increased in both donors. No single inflammatory marker represents the entire response. [Donor estimates and sensitivity](../../analysis/research/runs/dv26_acute_v1/acute.tsv)

### 5B. Paired biopsy changes during treatment

The [trial series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130588) contained 27 treated and 25 placebo participants plus 20 normal samples. Only 14 treated and 7 placebo participants had lesional and nonlesional samples at both baseline and week 16. The gap is the lesional value minus the nonlesional value for each person. Each change is the week-16 gap minus the baseline gap, in released GCRMA units.

| Transcript | Treated gap, baseline → week 16 | Placebo gap, baseline → week 16 | Treated minus placebo change |
|---|---:|---:|---:|
| FLG | −0.11 → +0.03 | −0.33 → +0.01 | −0.19 |
| KRT1 | +0.01 → −0.05 | +0.01 → +0.05 | −0.10 |
| S100A9 | +1.73 → +1.28 | +0.92 → +2.19 | −1.72 |
| SERPINB3 | +1.27 → +1.09 | +0.70 → +1.77 | −1.24 |
| WTAP | −0.12 → −0.05 | −0.02 → +0.27 | −0.22 |

The largest contrast needs careful interpretation. Treated S100A9 declined by 2.98 units in lesional and 2.53 in nonlesional tissue. In placebo, the corresponding declines were 0.88 and 2.15. The reference biopsy changed substantially. Using medians reduced the between-arm contrast from −1.72 to −0.41. Dropout may select the groups. Treated patients with baseline FLG pairs but incomplete follow-up averaged −0.54 at baseline versus −0.11 among complete cases. The week-4 lesional comparison had different denominators (23 and 20).

The seven individual WTAP probe contrasts ranged from −0.20 to +0.08, including both signs. The sample-level median of the selected probes is a different estimand and does not resolve this disagreement. Both SERPINB3 probes carry specificity flags. FLG was represented by one probe and measures RNA. [Availability](../../analysis/research/runs/dv26_recovery_v1/availability.tsv) · [Probe and site estimates](../../analysis/research/runs/dv26_recovery_v1/estimates.tsv) · [Sensitivity](../../analysis/research/runs/dv26_recovery_v1/between.tsv)

### 5C. Cellular sources

The [independent single-cell study](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158432) yielded 17,318 of 26,635 released barcodes after quality filtering. With at least two markers and 20 cells per group, median WTAP counts per million UMIs were 67.9 in epidermal groups (10 samples), 90.1 in immune groups (10), and 50.3 in stromal groups (9). A three-marker requirement retained WTAP in each group but reduced stromal eligibility to four samples. Leave ambiguous cells unassigned. Detection can include ambient RNA or doublets. These are broad expression profiles in captured cells. They cannot decompose the clinical trial samples. [Source summaries](../../analysis/research/runs/dv26_cells_v1/summary.tsv)

**Review.** The evidence weakens a simple expectation that WTAP RNA will closely track barrier RNA. It leaves epithelial memory open. The relevant outcome would be the restoration of filaggrin protein and barrier function after a matched later challenge in previously affected and never-affected regions from the same person. Persistent cell composition and ongoing immune signals remain competing explanations. Neither a higher relapse risk nor WTAP-dependent DNA methylation in skin follows from these data.

## Conclusion after Phase 5

The strongest next question is why some LTR5_Hs intervals gain methylation while retaining accessibility. A comparable test across the same copies, cell states and time points would help separate chromatin context from common assay effects. The skin results identify a complementary requirement for inflammatory-memory research. Separate the cellular source of a signal from the response it predicts after recovery. None of the datasets connects all of these steps in a single system.

[Evidence, numerical checks and limits](DIALOGUE_EVIDENCE.md) · [Source literature](DIALOGUE_SOURCES.md) · [Original reproduction](RESULTS.md)
