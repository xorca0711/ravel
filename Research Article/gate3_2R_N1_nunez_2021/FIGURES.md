# Nu21-P01 figure gallery

The reporter trajectories and clone counts below were read from the paper. The remaining panels were recalculated from deposited RNA counts, chromatin tracks, methylation calls or released supplementary tables. The [article README](README.md) opens with the count-derived RNA figure.

## S1 · Three-locus trajectories from the published panel

![Fig. 5F–H published means read from marker centers](../../analysis/research/runs/nu21_readback_v1/trajectory_readback.png)

Original rendering of a published-panel readback, using linear pixel calibration of visible marker centers from PMC8376083 Fig. 5. Points are approximate group means in percent reporter off. The source legend reports three independent cultures per condition, with SD. Hidden markers and exact culture measurements remain unavailable. [Source manifest](../../analysis/research/runs/nu21_validation_v1/sources.tsv) · [Calibration](../../analysis/research/runs/nu21_readback_v1/trajectory_readback.tsv) · [Script](readback_v1.py) · [Receipt](../../analysis/research/runs/nu21_readback_v1/receipt.json)

## S2 · Clone denominators from the published panels

![Published CLTA and DYNC2LI1 clone denominators](../../analysis/research/runs/nu21_readback_v1/clone_readback.png)

Reported counts among selected initially silent clones in PMC8376083 Fig. 1L and 5I. Red indicates the one reported CLTA reactivation. CD81 retention during differentiation and MAPT/Tau induction are separate published measurements, listed with individual panel locators and calibration in the endpoint table. [Clone source values](../../analysis/research/runs/nu21_readback_v1/clone_readback.tsv) · [Differentiation and reversal readback](../../analysis/research/runs/nu21_readback_v1/endpoint_readback.tsv) · [Script](readback_v1.py) · [Receipt](../../analysis/research/runs/nu21_readback_v1/receipt.json)

## S3 · Deposited RNA at harvest

![RNA comparisons from GSE168012 gene counts](../../analysis/research/runs/nu21_rna_v1/rna.png)

All nine descriptive comparisons from both deposited GSE168012 featureCounts files, GSM5123390–GSM5123415. Points are genes with mean CPM ≥1 in either arm, plus the labeled loci. Values use assigned count CPM, arm means and a 0.5 CPM pseudocount. Each arm has two libraries, with controls reused within the WT and applicable tagged blocks. [Sample key](rna_libraries.tsv) · [All gene values](../../analysis/research/runs/nu21_rna_v1/all_genes.tsv) · [Target count and CPM by GSM](../../analysis/research/runs/nu21_rna_v1/target_libraries.tsv) · [Script](rna_v1.py) · [Receipt](../../analysis/research/runs/nu21_rna_v1/receipt.json)

## S3 · Day-5 and day-30 H3K9me3

![HIST2H2BE signal at day 5 and 30](../../analysis/research/runs/nu21_chromatin_v1/chip.png)

Author-processed GSE168012 IP tracks, GSM5123374–GSM5123389 excluding four input DNA controls. Plotted points are covered-base means in 100-bp hg19 bins. Tracks use the released 1× average coverage normalization. Each guide, editor and day has one track. [Bin values and accessions](../../analysis/research/runs/nu21_chromatin_v1/chip_bins.tsv) · [Script](chromatin_v1.py) · [Receipt](../../analysis/research/runs/nu21_chromatin_v1/receipt.json)

## S3 · Day-30 DNA methylation

![CLTA and DYNC2LI1 WGBS](../../analysis/research/runs/nu21_chromatin_v1/wgbs.png)

GSE168012 author-processed calls, GSM5123416–GSM5123427. The plotted fraction is methylated divided by total counts at each hg38 source call with depth ≥5. The six libraries at each locus comprise two per arm. The Fig. 2F legend identifies CLTA replicates as technical. Dots and crosses distinguish libraries. The shaded interval marks ±750 bp. [Call-level values](../../analysis/research/runs/nu21_chromatin_v1/wgbs_sites.tsv) · [Promoter summaries](../../analysis/research/runs/nu21_chromatin_v1/wgbs_promoters.tsv) · [Script](chromatin_v1.py) · [Receipt](../../analysis/research/runs/nu21_chromatin_v1/receipt.json)

## S3 · Author's selected fits and regions

![Table S1 gene fits and Table S2 region estimates](../../analysis/research/runs/nu21_supplement_v1/author_tables.png)

Original plot from author-processed BioStudies S-EPMC8376083 Tables S1 and S2 using the same RNA and WGBS source series. Left shows selected fitted effects and reported SE, with the missing HIST2H2AB fit retained in the table. Right shows each selected region and its released mean methylation difference, oriented targeting minus NT in percentage points. The marks represent genes or regions. [RNA fits](../../analysis/research/runs/nu21_supplement_v1/author_rna_fits.tsv) · [Regions](../../analysis/research/runs/nu21_supplement_v1/author_clta_regions.tsv) · [Script](supplement_v1.py) · [Receipt](../../analysis/research/runs/nu21_supplement_v1/receipt.json)

## S4 · Genome-wide growth screen

![Growth depletion by editor and CGI flag](../../analysis/research/runs/nu21_screen_v1/growth_screen.png)

BioStudies S-EPMC8376083 Table S3, Phenotype scores sheet. Each point is one eligible gene/guide-pair row. Means use two technical screen scores per editor, from author-normalized log₂ guide enrichment per cell doubling. Lines show the γ ≤ −0.2 descriptive cutoff. [Source values and class](../../analysis/research/runs/nu21_screen_v1/phenotypes.tsv) · [Threshold counts](../../analysis/research/runs/nu21_screen_v1/threshold_counts.tsv) · [Script](screen_v1.py) · [Receipt](../../analysis/research/runs/nu21_screen_v1/receipt.json)
