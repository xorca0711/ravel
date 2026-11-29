# M2 · Ma 2024/2025 · Nutrient routing, chromatin and the exhausted CD8 compartment

Does the source of nuclear acetyl-CoA change which gene programs remain accessible to an antigen-experienced CD8 cell? The relevant chain runs from substrate incorporation to histone acetylation at specific loci, then to gene expression, subset representation and antitumor function. Each link was measured in a different preparation.

**Starting evidence.** The owner completed the reading on 29 November 2026. This is a prospective, article-local reproduction and interpretation plan. The published outcomes were known when it was written. [Source paper](https://doi.org/10.1126/science.adj3020) · [Literature context and source scope](README.md) · [Execution and output requirements](../../docs/handoffs/2026-11-29-nunez-mann/README.md)

**Biological unit and endpoint.** Use labeled metabolic preparations, chromatin libraries or documented pools, RNA libraries and individual mice at the appropriate stage. Fig. 6C/D reports six mice pooled per group per histone mark, Fig. 6E uses two mice per RNA column, and Fig. 6B reports mouse-level flow. Identify independent pool preparations before estimating variance.

## S0 · Resolve the accession hierarchy and the actual sample units

The attached article appeared online December 12, 2024 and in the February 7, 2025 Science issue. Start with GSE235007 (SuperSeries), GSE235005 (chromatin) and GSE235006 (bulk RNA). GSE235195 is a distinct two-sample MC38 single-cell series. Read GSM protocols: the chromatin child title says ChIP-seq, its design says CnR and the paper calls the heatmaps CUT&Tag. Record assay, cell source, antibody, genome build, controls, normalization, pooling and condition before choosing an analysis. Use the deposited bulk FPKM table as normalized expression. A pool, antibody or cell is not an independent mouse.

## S1 · Reconstruct the locus-specific acetylation claim

Start with Fig. 6C/D, EV versus nuclear ACSS2 in B16-GP33 TILs. Freeze source-defined intervals at Tcf7 and Bach2, plus the published progenitor and terminal comparator sets, before examining a new contrast. Use matched-build processed signal or count intervals with comparable normalization. Display each mark separately (H3K27ac, H3K9ac, H4ac), both conditions and individual libraries or pools. If only peak coordinates are available, report overlap or presence; defer claims about magnitude. Retain every prespecified locus, including no-coverage entries. A normalized signal difference between pooled libraries is a descriptive result.

## S2 · Follow nutrient carbon and test the proposed coupling

Revisit Fig. 3 isotope tracing under its actual acute/chronic preparations. Separate labeled acetate from labeled glucose, fractional incorporation from total acetylation, and within-state input from changes in pool size. Display the weaker glucose-label result in the perturbation comparison where applicable. Fig. 4 tests nuclear localization and p300/ACSS2 or KAT2A/ACLY association. Fig. 5 connects perturbations to locus-level acetylation. Agreement across these experiments supports a routing model. It does not track a labeled carbon atom to a particular promoter.

## S3 · Distinguish locus regulation from shifts in the cells recovered

Plot the Fig. 6E bulk RNA values at the same marker genes and predeclared programs with all EV and ACSS2NLS library columns. State why nearby-peak annotation and RNA in different pools are a correspondence. Check whether an altered mixture of progenitor and terminal cells could account for both. Use GSE235195 for its documented MC38 context only. If donor keys and compatible condition labels permit a within-state comparison, summarize by sample. Otherwise record a descriptive reference and keep the sorted-versus-mixture question open.

## S4 · Relate a progenitor reservoir to protective function

Compare the matched adoptive-transfer and checkpoint-blockade arms of Fig. 7 for tumor burden and T-cell recovery. Preserve mouse identifiers and repeated tumor measurements if released. Keep cell-intrinsic and systemic drug arms distinct. More progenitor-like cells can arise through differential expansion, survival or reduced progression. Reversal of terminal fate specifically requires tracking a known terminal starting population. Contrast the chronic setting with the acute acetyl-CoA literature and retain functional results even when cell lineage stays unresolved.

## Figures and closeout

A source-derived interval or track display with separate marks, a per-library bulk RNA plot and a distinct subset/function panel. Mark pooled samples directly in legends. Each new plot must link its input values, labels, transformation, script and run receipt. Return the [shared closeout package](../../docs/handoffs/2026-11-29-nunez-mann/README.md#paper-package) with the biological result, consequential alternative and missing discriminator for each eligible comparison.
