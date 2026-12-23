# Q7 · Does stromal remodeling accompany delayed epithelial recovery?

Phase 6 · Nb3-D6 · 23 December 2026 · Exploratory, before new endpoint calculations

[Phase 4](PHASE34_RESULTS.md) gave lower surfactant RNA near CTHRC1-positive fibroblasts in 16/20 ILD donors, yet the median difference approached zero under a fixed distance split. A shared injury gradient could generate both observations. Test whether stromal and epithelial changes also coincide during recovery. This extends the human comparison into separate mouse studies. It cannot track an intact cell next to a mutant clone.

## Biological context

[Wang et al., Fig. 5C](https://www.jci.org/articles/view/165612) found persistent transitional epithelium after fibroblast-specific Fas deletion. [Hoffman et al., Fig. 6](https://www.nature.com/articles/s41467-025-63735-1) support the reverse epithelial influence on fibroblasts. [Tsukui et al., Fig. 3](https://www.nature.com/articles/s41586-024-07660-1) and the [RUNX2 study](https://www.nature.com/articles/s41586-024-08542-2) motivate separating the number of fibroblasts from their transcriptional profiles. The [Vannan study](https://www.nature.com/articles/s41588-025-02080-x) already mapped diseased niches. The proposed extension tests dependence on recovery stage and local tissue composition.

## Time course

Use [GSE264278](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264278), demultiplexed TAS-Seq matrices for untreated, low-dose bleomycin days 3–63 and LPS days 7, 14 and 42. Separate the higher dose and combined libraries. Audit tags and reject unassigned and doublet labels. The unit is the deposited condition-specific biological sample tag with no animal pairing across days. Check counts against the reported design.

Use disjoint lineage markers to enrich for alveolar epithelium and fibroblasts. Apply depth and competing-lineage exclusions and vary marker stringency. Evaluate four panels within the appropriate selection. AT2 uses Sftpc, Sftpd, Slc34a2, Abca3 and Nkx2-1. Transition uses Krt8, Cldn4, Clu and Sprr1a. Remodeling uses Cthrc1, Postn, Col1a1 and Acta2. Resident fibroblast markers use Plin2, Tcf21 and Pdgfra with Wnt2 as a niche check. Retain individual genes. None defines a pure lineage, and loss of selection markers can hide injured cells.

Summarize each tag before taking condition medians. Compare days 14 and 42 within each injury and the day 63 bleomycin endpoint. Separate co-detection proportions from mean RNA. Check same-day associations, with elapsed time and sample depth as alternatives. Concordant persistence of remodeling and transition with low AT2 expression would support coupling. Recovery of one despite the other weakens obligatory coupling. Day and library can be confounded. Terminal collections cannot estimate a within-animal trajectory.

## Spatial extension

[Truchi et al.](https://www.nature.com/articles/s41467-025-62431-4) and [GSE234198](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234198) provide young and older mouse Visium data at days 14 and 28. Record all eight slides. Respect both author exclusions for low capture. Compare AT2 and transition RNA in spots near higher versus lower Cthrc1 signal in adjacent spots, excluding the recipient spot. Account for capture depth, alveolar representation, local fibroblast abundance and injury-associated RNA. Examine distance and marker-definition sensitivity. Show every usable slide. This measures regions in different animals. There is only one usable young section at each time. No age interaction or proof of local signaling follows.

[GSE276934](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE276934) shares a TMA with the prior human series. Do not count it as independent validation. [Weeratunga imaging mass cytometry](https://zenodo.org/records/10930946) requires compatible antigen and cell segmentation keys. These complementary sources are screened for eligibility separately from the two planned mouse comparisons.

GEO, Zenodo and primary literature search, 23 December 2026. Queries included “GSE264278 Shichino repair LPS bleomycin time course”, “GSE234198 OldD28 spatial”, “fibrosis resolution 2026 CTHRC1 fibroblast depletion epithelial” and “spatial lung IPF Vannan Visium”. The prior screen and human estimates are known. No cell-level significance tests.
