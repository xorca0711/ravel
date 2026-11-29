# N1 · Nuñez 2021 · Persistence after a transient silencing signal

What makes a transient instruction heritable at one gene and reversible at another? An early RNA decrease and a late silent clone measure different things. Fig. 5 follows three endogenous loci after the same type of exposure. Fig. 1L supplies a much longer observation at a different locus.

**Starting evidence.** The owner completed the reading on 29 November 2026. This is a prospective, article-local reproduction and interpretation plan. The published outcomes were known when it was written. [Source paper](https://doi.org/10.1016/j.cell.2021.03.025) · [Literature context and source scope](README.md) · [Execution and output requirements](../../docs/handoffs/2026-11-29-nunez-mann/README.md)

**Biological unit and endpoint.** For the primary time course use independently prepared HEK293T cultures, the off fraction among gated reporter cells, the observed day, arm and locus. The Fig. 5F–H legend reports three replicates. Establish whether the same cultures were followed before connecting individual points. Treat clones followed after selection as a conditional population with their own denominator.

## S0 · Find which experiments actually measure persistence

Inventory Fig. 1L, Fig. 5C–I and Fig. 7B–H. Record reporter, genotype, population gate, time since transfection, initial sorting, independent preparation and clone recovery. Seek source values or FCS and its gating definition from the article supplements. GEO GSE168012 is public with 54 sample records and two named RNA read-count matrices. Its RNA, ChIP and WGBS libraries address expression or chromatin at sampling. They cannot recover the fraction of cells that stayed off over 15 months.

## S1 · Replay durable and transient responses on the same axes

For DYNC2LI1, LAMP2 and MYL6, compare active editor and mutant at each released time point in Fig. 5F–H. Plot every qualified culture and report the percentage-point gap at early and late days. Show the days actually observed. A narrowing late gap despite an early response supports reactivation at the population level. If early repression also differs, distinguish weak establishment from later loss. If only plotted means and SD are public, record their provenance in a separate readback. An independent culture cannot be recovered from an error bar.

## S2 · Ask what survives selection and a change of identity

Reproduce the reported CLTA denominator (38 of 39 initially silent clones retained repression at 15 months) and the DYNC2LI1 clonal readout at day 50, keeping the two experiments separate. Account for any missing clones and growth-dependent sampling. Then compare CD81 in differentiating and undifferentiated iPSCs at matched times. Analyze MAPT/Tau separately since differentiation induces the expression being challenged. A response in surviving neurons supports persistence across that transition. Sorting, differential growth and escape leave other trajectories plausible.

## S3 · Relate expression to local chromatin and reversibility

Match RNA libraries to their own targeting and non-targeting controls using the two GEO count files. Inspect target expression, library totals and other transcribed genes as a specificity check within each experiment. Use release-matched WGBS coverage and chromatin tracks at the named loci and their own controls to interpret Fig. 2 and Fig. 5E/J/K. Keep promoter CpGs as sites within a library. In Fig. 3 and Fig. 5D, compare reactivation after targeted demethylation with its matched control. Ask whether early methylation can coexist with subsequent expression recovery.

## S4 · Interpret locus dependence

Compare the genome-wide growth screen to the locus trajectories only after separating growth selection from direct reporter expression. Examine the claim concerning genes without annotated CpG islands, including MYL6 and the growth-sensitive VPS25 timing exception. Conditional on an initial response, discuss why some loci escape. Integrate the primary literature below. End with the scope of evidence for memory in a clone, a population and a differentiating lineage.

## Figures and closeout

A three-locus time course, a separate clone-denominator panel and a matched expression/chromatin panel. Label CD81 differentiation and MAPT/Tau as separate tests. Each new plot must link its input values, labels, transformation, script and run receipt. Return the [shared closeout package](../../docs/handoffs/2026-11-29-nunez-mann/README.md#paper-package) with the biological result, consequential alternative and missing discriminator for each eligible comparison.
