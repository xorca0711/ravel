# Q1 · Does Becn1 targeting resemble other autophagy perturbations?

Phase 7 · Nb3-D7 · 23 December 2026 · Exploratory, before new endpoint calculations

[Phase 2](DIALOGUE_RESULTS.md) yielded a gastric panel change of +2.60 but a −0.024 difference for AT2-linked genes after *Becn1* targeting. The measurements reflect entire wells. Different subpopulations can contribute the two signals. The [previous support check](PHASE34_RESULTS.md) did not yield a growth-matched *Becn1* contrast. Retain growth as a limitation.

## Context and comparator choice

[Yeganeh et al., Fig. 9](https://www.jci.org/articles/view/127307/figure/9) observed lower NKX2-1 staining in developing *Becn1*-deficient epithelium. [AT2 autophagy study, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7066233/) links Atg5 loss to progenitor metabolism. [The GLS1 study, abstract](https://pubmed.ncbi.nlm.nih.gov/42581588/) reports differentiation defects with excessive autophagy. [McKnight et al.](https://pubmed.ncbi.nlm.nih.gov/25275521/) identify a Beclin-dependent endosomal role in neurons. [Snyder et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3721642/) describe gastric lineage repression in lung adenocarcinoma. The latter two mechanisms are hypotheses here. Neither tissue context establishes an adult AT2 mechanism.

## Comparison and decisions

Use [GSE307112](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307112) day-14 mouse RNA, archived library normalization and Phase 2 promoter pairs. Retain technical wells within their plate. Compare *Becn1* with *Ulk1*, *Atg16l1*, *Tfeb*, *Lamp2*, *Xbp1*, *Eif2ak3*, *Keap1*, *Nkx2-1*, *Trp53* and *Slc34a2*. Use plate TIGIT as primary and tdTomato and pooled controls as checks. Direct technical comparisons use same-repeat plate 1 wells. Keep plate 4 effects relative to their own controls. Check target RNA and missingness without calling editing efficiency.

1. Use the published four gastric genes Hnf4a, Onecut2, Vsig1 and Tff1. Show individual genes, the median log₂ change, omission of individual wells and gastric genes, and a second reference. A similar, coordinated pattern with multiple autophagy targets would favor a shared mechanism. A divergent profile motivates a Beclin-specific question, conditional on editing and survival.
2. Check ER and oxidative stress panels, AT2 and transition markers, and the [Q6](Q6_PLAN.md) transcript context. Compare responses across the declared targets and repeat within plate 1 excluding *Nkx2-1*. Target RNA is excluded from a panel when directly perturbed. These descriptive associations have few targets and shared controls. They cannot distinguish stress or mixtures from mediation.
3. Compare the gastric response with matched NKX2-1-linked expression and the chromatin subset in Q6. Check *Nkx2-1* calibration and preserve discordant evidence. No equivalence threshold, fate or autophagic flux is measured.

Search on 23 December 2026 covered PubMed, PMC, GEO and original journals. Terms included “AT2 autophagy 2026 Becn1 ATG16L1 gastric”, “Becn1 epithelium Nkx2-1 fetal deletion” and “Beclin UVRAG endosome”. The prior small group of highlighted outcomes was already exposed. This is a shared-screen comparison with no confirmatory family or independent preparations claimed.
