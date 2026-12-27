# WTAP in skin differentiation, recovery and tissue architecture

**Di26-P01 · 27 December 2026 · Exploratory follow-up to [the Tan comparison](DIALOGUE_TAN.md) and [Phase 8](DIALOGUE_SKIN.md)**

## What could explain the difference across cohorts?

[Tan et al., Fig. 2](https://www.jidonline.org/article/S0022202X23031135/pdf#page=3) reported higher lesional WTAP. Reusing the whole-skin data preserved the positive contrast. In the [atlas summary](../../analysis/research/runs/dv26_tan_v1/atlas.tsv), the two author-labelled granular states differ in direction and donor eligibility. Broad regional context could account for the stromal association with S100A9 in [8B](../../analysis/research/runs/dv26_adspace_v1/spatial.tsv). We have seen those outcomes, the counts determining eligibility and the published relapse comparisons. These are exposed, shared-source analyses. Neither state names nor RNA counts establish transcriptional regulation, protein abundance or writer activity.

## 9A · Compare like donors and library depth

Use the [atlas labels, Fig. 2a](https://www.nature.com/articles/s41467-026-69587-7#Fig2) in GSE204762. Pool libraries for each person and site. Retain donors with ≥20 cells in each of KC 4 and KC 5 at both sites, matching the previous eligibility rule. Within each donor compare the lesional minus nonlesional difference in log₂(1 + pseudobulk CPM) between KC5 and KC4. Positive means a relatively larger lesion contrast in KC5, even if both states decline. Report the component contrasts, all keratinocytes, captured WTAP counts per cell, detection, matched cell numbers and leave-one-person-out median range. KRT2, DSC1, CNFN and KLK7 provide a descriptive check on state labels. FLG and KRT1 provide differentiation context.

To test depth sensitivity use the smallest cell count across the four groups in each half-log₂ bin of total cell UMIs as the common distribution. Use deterministic weights, preserving all cells in supported bins. Repeat using whole-log₂ bins. Require ≥20 matched cell equivalents overall for each donor under each rule. Record unsupported donors. No resampling of cells for donor inference. A contrast that disappears or changes sign with common support weakens a state interpretation. The same sign would justify checking a second cohort with harmonized states. Lesion status, biopsy site and capture remain entangled.

## 9B · From recovery to recurrence

[Subclinical inflammation precedes atopic dermatitis relapses, Fig. 1, Table I and Figs. 3–5](https://www.sciencedirect.com/science/article/pii/S0091674925006864) motivates a comparison of previously affected skin before subsequent relapse. Require sample-linked expression, cell identity, patient, treated site, timing, treatment and same-site outcome with follow-up. Check residual inflammation and treatment mix before interpreting epithelial RNA. Group averages cannot support an individual estimate. A relapse association would still require a separate challenge after recovery to test memory. No substitution of active lesion severity for relapse.

## 9C · Tissue context

[Mitamura et al., spatial methods, limitations and data availability](https://onlinelibrary.wiley.com/doi/10.1111/all.15781) used multicellular spots. Use released H&E and positions in [GSE197023](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE197023) to check how far location can be resolved independently of expression. Predefine any image traces and comparisons before examining new RNA associations. Do not infer a cell layer, physical contact or functional barrier from marker-enriched spots.

## Search and exposure

On 27 December 2026, searched indexed primary papers and GEO with a recent 2025–26 focus plus unrestricted precedents. Queries included “atopic dermatitis keratinocyte granular KC4 KC5 skin single cell genes paired lesional nonlesional data WTAP human skin atlas markers”, “single cell atopic dermatitis granular keratinocytes independent atlas epidermis adult paired single cell GEO data KC differentiation granular loss 2025 2026”, “GSE197023 histologic epidermis annotation spatial paired dermis lesion 10x location data github mitamura” and the relapse paper title with GEO, EGA, accession, Figshare and Zenodo. [GSE328048, series summary and sample list](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE328048) and its [keratinocyte study, panel D, annotated subclusters](https://www.nature.com/articles/s41467-026-75407-9) describe an alternate differentiation scheme. DK numbers cannot be equated with KC numbers. Reuse the earlier [Tan search](DIALOGUE_TAN_PLAN.md) for contrary evidence. Public article text, figures as indexed and series records inform the design. No novelty, causality or independent validation claim.
