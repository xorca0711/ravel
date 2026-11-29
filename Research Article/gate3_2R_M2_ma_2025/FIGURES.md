# Ma25-P01 · Figure gallery

## S1 · B16-GP33 acetylation signal

Each point represents a deposited track from pooled CD8 TILs. The legend preserves the GEO rep labels. The paper reports six mice pooled per arm and mark. Each arm has two tracks with unresolved independence. EV is the empty-vector control. Top rows above the divider are the named progenitor sentinels and bottom rows are the terminal sentinels. Values are author-processed bigWig signal re-expressed as 10⁹ times the mean per base divided by the full track signal sum. Spans come from the mm10 FPKM annotation and were frozen before signal extraction. [Intervals](source/intervals_v1.tsv) · [Track values](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/interval_signal.tsv) · [Script](replay_v1.py) · [Receipt](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/receipt.json)

**H3K27ac · GSM7493083–GSM7493086.** Tcf7 was higher on the relative scale. Havcr2 was also higher.

![H3K27ac measured whole-gene relative signal](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/H3K27ac.png)

**H3K9ac · GSM7493087–GSM7493090.** Tcf7 was higher, while Bach2 was slightly lower and Havcr2 was lower.

![H3K9ac measured whole-gene relative signal](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/H3K9ac.png)

**H4ac · GSM7493091–GSM7493094.** Tcf7 and Bach2 were higher and Havcr2 was lower.

![H4ac measured whole-gene relative signal](../../analysis/research/runs/m2_ma_2025_s1_relative_track_v1/H4ac.png)

## S2 · Fig. 5A chromatin perturbation

**Author-processed GSE235005 tracks, GSM7493071–GSM7493082.** Lines show each track with its GEO replicate label. The in vitro exhausted CD8 preparations are distinct from the S1 TIL cohort, and the replicate-to-preparation crosswalk is unresolved. Bins are 250 bp at Tcf7 and 50 bp at Il10, clipped to the declared gene bodies. Missing coverage produces a gap. Mark labels identify row-specific scales. The applied normalization is 10⁹ times the bin signal per base divided by the track sum. [Bin table](../../analysis/research/runs/m2_ma_2025_s2_fig5_v1/fig5_profiles.tsv) · [Whole-gene values](../../analysis/research/runs/m2_ma_2025_s2_fig5_v1/fig5_whole_gene.tsv) · [Script](fig5_profiles_v1.py) · [Receipt](../../analysis/research/runs/m2_ma_2025_s2_fig5_v1/receipt.json)

![Tcf7 and Il10 track-derived profiles for sgAcly and control](../../analysis/research/runs/m2_ma_2025_s2_fig5_v1/fig5_profiles.png)

## S3 · Bulk TIL RNA and MC38 context

**Author-processed GSE235006 FPKM, GSM7493095–GSM7493098.** Each point is one FPKM column, with two mice per pool per the legend. Displays use log₂(1 + FPKM). The contrast table uses untransformed FPKM. The divider marks the two sentinel programs as above. [Source values](../../analysis/research/runs/m2_ma_2025_s3_bulk_v1/bulk_fpkm.tsv) · [Script](replay_v1.py) · [Receipt](../../analysis/research/runs/m2_ma_2025_s3_bulk_v1/receipt.json)

![All four deposited bulk TIL FPKM columns at named markers](../../analysis/research/runs/m2_ma_2025_s3_bulk_v1/bulk_fpkm.png)

**Deposited integer UMI counts, GSE235195, GSM7496651 and GSM7496652.** These author-generated count matrices are a separate MC38 immune-cell reference. Histograms count barcodes after displaying per-barcode sums or detected feature counts on log₁₀(1 + value) scales. Each line represents an accession. [QC table](../../analysis/research/runs/m2_ma_2025_s3_mc38_v1/mc38_summary.tsv) · [Script](mc38_reference_v1.py) · [Receipt](../../analysis/research/runs/m2_ma_2025_s3_mc38_v1/receipt.json)

![MC38 accession-level barcode-count distributions](../../analysis/research/runs/m2_ma_2025_s3_mc38_v1/mc38_qc.png)

## S4 · Subset recovery and tumor burden

**Published-panel digital readback, Ma et al. Fig. 7A/C/E/F/G, PMC11881194.** These are approximate published group means from axis-calibrated pixel heights. The 7A/E denominator is PD-1+ CD8 TILs. The 7F unit is millions of CD8 TILs per gram. The 7C/G points are final plotted group mean volumes for the two separate cohorts, without SEM. The published biological unit is the mouse, and the digital unit is the arm-level summary. The readback forms no mouse-level series, biological reproduction or replicated inference. No raw source table was recovered. [Published image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/82a1/11881194/2a2f188c9c2b/nihms-2055243-f0007.jpg) · [Pixel coordinates](source/fig7_pixel_readback_v1.tsv) · [Approximate values](../../analysis/research/runs/m2_ma_2025_s4_fig7_v1/fig7_panel_readback.tsv) · [Script](fig7_readback_v1.py) · [Receipt](../../analysis/research/runs/m2_ma_2025_s4_fig7_v1/receipt.json)

![Approximate Fig. 7 group means from published pixels](../../analysis/research/runs/m2_ma_2025_s4_fig7_v1/fig7_readback.png)
