# Which chromatin changes track accessibility during remethylation?

[Subsequent paired skin analyses](DIALOGUE_SKIN.md) · [Current integrated report](../../analysis/research/runs/dv26_adplates_v1/Divekar_integrated_report.pdf)

[Five-page review](../../analysis/research/runs/dv26_publication_v1/Divekar_followup.pdf) · [Previous 12-page edition](../../analysis/research/runs/dv26_publication_v1/Divekar_integrated_report.pdf) · [Figures 8–11](DIALOGUE_FIGURES.md#figure-8-track-agreement) · [Source audit and execution](DIALOGUE_AUDIT.md) · [Original questions and results](DIALOGUE_RESULTS.md)

**Di26-P01 · 26 December 2026 · Exploratory.** At HERV-K-associated LTR5_Hs regions, the change in H3K27ac tracked the change in accessibility in both stem-cell lines. The RNA response to METTL3 loss in expanded-potential cells gave little indication of which regions would acquire the most methylation during the transition from naïve to primed pluripotency in culture. The two results address different biological questions. The first describes chromatin changes within a transition. The second asks whether responses transfer between systems.

## What the literature already showed

[Divekar et al., Figs. 4–6](https://www.biorxiv.org/content/10.64898/2026.10.21.760774v1.full) linked METTL3 inhibition to reduced methylation establishment during human stem-cell repriming. [Zhang et al., Figs. 4, 5 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC12038396/) reported weak m⁶A enrichment at LTR5_Hs, TFAP2C involvement and effects on selected nearby genes in another system. [The capacitation study, Fig. 4D–F](https://pmc.ncbi.nlm.nih.gov/articles/PMC10541016/) examined epigenetic remodeling of repeat classes. We asked how individual regions behave across assays and cell states, reusing their public evidence. The activity of a specific LTR and modification of HERV-K RNA are distinct measurements.

## Phase 6A · How many exceptions survive a stricter comparison?

In [Phase 3](DIALOGUE_RESULTS.md), 136 HNES1 and 48 reset H9 methylation-gaining regions showed no decline in average ATAC signal. A change in the average could reflect two overlapping pairs of tracks. To call an increase clear, both late tracks had to exceed both early tracks. The converse defined a clear decrease. This descriptive rule makes no assumption about paired cultures.

| Day 0 to 10 | Methylation gain | Clear ATAC increase | Ranges overlap | Clear ATAC decrease |
|---|---:|---:|---:|---:|
| HNES1 | 446 | 61 | 187 | 198 |
| Reset H9 | 267 | 17 | 77 | 173 |

All 61 and 17 had detectable signal in both starting tracks. Overlap includes both signs of average change and leaves stability unresolved. Requiring three shared CpG dyads left 54/390 and 13/150 clear increases. Requiring two reads per dyad and three such sites left 7/67 and 0/3. The last H9 denominator is too small to infer disappearance of the pattern. [Coverage checks](../../analysis/research/runs/dv26_concordance_v1/coverage.tsv)

Of 250 intervals gaining methylation in both lines, **seven increased in accessibility in both, 120 decreased in both, three had opposing clear directions and 120 had overlapping ranges in at least one line**. Among the seven increases, six have no shared dyad at the higher depth in reset H9. The seventh has one. These intervals are leads for coverage verification. Describing them as a validated class of methylation-resistant enhancers would go beyond these measurements. [Agreement table](../../analysis/research/runs/dv26_concordance_v1/agreement.tsv) · [Seven intervals](../../analysis/research/runs/dv26_chromatin_v1/shared_higher.tsv)

**Decision after 6A.** Use all methylation gainers for the main histone comparison within each line. A comparison restricted to the seven shared exceptions would select the outcome twice and rely heavily on sparse sites. The magnitude of methylation gain matters. The median gain in the higher and lower ATAC groups was 16.7 versus 51.7 percentage points in HNES1 and 26.7 versus 59.7 in reset H9.

## Phases 6B–D · Histone marks, sequence context and cross-line agreement

| Feature versus ATAC change | HNES1 raw | HNES1 adjusted | Reset H9 raw | Reset H9 adjusted |
|---|---:|---:|---:|---:|
| H3K27ac change | +0.629 | **+0.560** | +0.569 | **+0.566** |
| H3K9me3 change | −0.186 | −0.167 | −0.240 | −0.169 |
| Best TFAP2C motif score | −0.051 | +0.033 | −0.127 | −0.062 |
| Starting H3K27ac | −0.219 | −0.054 | −0.270 | −0.008 |

Spearman and partial rank correlations, using 446 and 267 genomic intervals. Adjustments include starting methylation, methylation gain, starting ATAC signal, interval length, GC content, CpG density and mappability. Histone change comparisons additionally include that mark at day 0. The columns address association conditional on observed changes. They cannot establish direction or serve as a prospective prediction using baseline alone. [All coefficients](../../analysis/research/runs/dv26_chromatin_v1/associations.tsv)

**What a positive correlation means here.** A region that lost less H3K27ac tended to lose less accessibility. Even in the clear ATAC increase groups, median H3K27ac changes were −0.38 and −0.18 log₂ units. In the clear ATAC decrease groups they were −1.08 and −1.03. These are medians of changes in normalized signal transformed as log₂(1 + signal). Assay normalization can affect the scale. [Group medians](../../analysis/research/runs/dv26_chromatin_v1/directions.tsv)

- **Sensitivity.** Omitting one chromosome at a time left adjusted H3K27ac correlations of 0.552–0.575 and 0.545–0.588. Requiring at least three shared sites gave 0.567 and 0.588. Among 127 intervals with matching clear directions, they were 0.419 and 0.400. These are sensitivity analyses on related features.
- **An important discrepancy.** Day-10 H3K27ac peaks in both tracks overlapped 30/61 versus 1/198 higher and lower ATAC intervals in HNES1, and only 1/17 versus 0/173 in reset H9. The two reset H9 day-10 tracks had 47,862 and 18,470 total peaks. Binary classification is sensitive to peak detection. Quantitative co-variation reproduced more closely across lines. [Five-mark peak counts](../../analysis/research/runs/dv26_chromatin_v1/peaks.tsv) · [Track audit](../../analysis/research/runs/dv26_chromatin_v1/source_checks.tsv)
- **Sequence.** The strongest match to one human [TFAP2C motif](https://jaspar.elixir.no/matrix/MA0814.3/) did little to distinguish the changes. Motif scores measure sequence potential. Actual binding may depend on cellular state, co-factors or accessibility.

**Decision after Phase 6.** The useful signal is how the chromatin features change together. A starting H3K27ac measurement alone showed little adjusted association. Shared mapping biases, cell mixture and changes in the proportion of accessible cells could produce some of the pattern. A matched assay of the same cells or molecules would help distinguish coexisting modifications from population mixing.

## Phase 7 · Does the METTL3 response transfer across cell states?

The concurrent comparison used exact hg38 chromosome, start, end, family and strand matches. Of 558 RNA intervals, 528 passed the original RNA-side filters, 519 matched developmental intervals, 464 qualified in HNES1 and 304 in reset H9. Of these, 301 qualified in both lines. Observations are genomic regions. No samples or individual cells are paired across studies. [Join flow](../../analysis/research/runs/dv26_transfer_v1/flow.tsv) · [Matched records](../../analysis/research/runs/dv26_transfer_v1/links.tsv)

| RNA change after METTL3 loss, passage 2 versus 0 | HNES1 methylation gain | Reset H9 methylation gain | HNES1 ATAC change | Reset H9 ATAC change |
|---|---:|---:|---:|---:|
| num1 | +0.007 | −0.054 | +0.044 | +0.072 |
| num15 | +0.037 | −0.076 | +0.027 | +0.007 |

These are rank correlations. The two RNA labels are released matrix groups, with uncertain clone mapping. Adjusted RNA–methylation correlations ranged from −0.078 to +0.039. The near-zero result concerns monotonic ranking. Small effects, nonlinear relationships or specific loci may be missed.

**Why Phase 2 still stands.** Selecting 56 large linear RNA increases in one group yielded 53 same-direction increases in the other. That was a comparison within one study. Here only 37 and 36 top intervals per group qualified in HNES1 and 15 and 21 in reset H9. Their median developmental gains were 25.0 and 31.8 percentage points in HNES1 versus 33.8 and 33.5 for the remaining intervals. In reset H9, the analogous figures were 38.9 and 37.5 versus 37.5 and 37.5. The same selection did not consistently identify stronger developmental gains. [Subgroups](../../analysis/research/runs/dv26_transfer_v1/groups.tsv)

**Secondary ATAC comparisons depend on adjustment.** Expanded-potential cell ATAC change correlated negatively with methylation gain during priming (−0.273 and −0.215), weakening to −0.115 and −0.112 after adjustment. The drug and TFAP2C contrasts were sensitive to inclusion of starting signal, with some reversals of sign. They share a treated WT arm and lack untreated knockout. There is no identifiable drug-by-genotype effect. [Sensitivity and chromosome omissions](../../analysis/research/runs/dv26_transfer_v1/ranks.tsv)

**Decision after Phase 7.** Prioritize same-state comparisons with joint timing and coverage. The strong within-study RNA result offers little support for choosing future methylation targets by ranking the RNA response in a different developmental context. This places a boundary on transferability. It does not refute the original perturbation experiment or determine cis versus trans targeting.

## Phase 8 · What can be learned about inflammatory memory?

[File-level qualification](DIALOGUE_AUDIT.md#skin-studies) identifies a path to study WTAP in epithelial, immune and stromal populations. Ten donors have paired skin-site labels in GSE204762 and the two pairs inspected contain the five target genes and usable count layers. Six other spatial pairs can provide regional context. Repeated whole-skin biopsies and paired acute challenge measurements are separate studies. None follows a documented prior lesion through recovery and a second challenge.

**Most informative next analysis.** First qualify the remaining single-cell files. Within each person, compare lesional and nonlesional skin separately in matched cell populations and report the cell composition alongside the within-population changes. If bulk shifts are explained mostly by a different mixture of cells, the cellular source becomes the next question. If a within-epithelial difference recurs across donors, it motivates a subsequent test after documented resolution. Neither result establishes a lasting methylation mechanism. Functional recovery requires a later barrier readout in an appropriate history-matched design.

## Implication for the seven original questions

Q1–Q2, WTAP assembly and reader partners, still need molecular interaction evidence. Q3–Q5 gain a sharper distinction between the repeat's local chromatin context and its behavior in a different developmental system. We have no evidence of directed RNA targeting, temporal order or a causal effect on pluripotency from these comparisons. Q6–Q7, recall and skin memory, remain open. The next clinically relevant distinction is which cell population carries a difference after inflammatory signals subside.
