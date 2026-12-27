# Sources, analysis units and verification

**25 December 2026 · Pe25-P01.** [Results](DIALOGUE_RESULTS.md) · [Reading questions](DIALOGUE_FEASIBILITY.md) · [Earlier analysis](RESULTS.md)

## Public data and scope

The contracts below bind the exact input and code hashes. Deposits were retrieved on 25 December 2026. Local copies of public input files live under the ignored directory `raw_data/barton`. The repository includes the calculated tables and figures. Source files remain with their data providers.

| Comparison | Inputs and series | Interpretation boundary |
| --- | --- | --- |
| 1 · Acquisition | The two [release 84 Roberts withdrawal runs](../gate3_2R_B1_roberts_2017/REFERENCE_AMENDMENT.md) and prior [Pestal RNA and occupancy tables](RESULTS.md). The supplied Tables S1–S5 matched their recorded hashes. | Fresh versus two 60-hour cultures per experiment. Donor or pool crosswalks unresolved. Three WT and two KO transfer libraries at day 7 despite the caption. Two libraries per overexpression arm share an empty-vector comparison. |
| 2 · Lung | [GSE288281](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288281), Kallisto H5 for GSM8763481–84 in WT1, KO1, WT2, KO2 order, plus [Ensembl release 90 GRCm38](https://ftp.ensembl.org/pub/release-90/gtf/mus_musculus/Mus_musculus.GRCm38.90.gtf.gz) saved as GRCm38.gtf.gz. All five hashes match the lung contract. [GSE82158](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE82158) supplies shielded_chimera_norm_counts, GSM2185112–19. | Counts divided by effective length, normalized to one million across all transcripts, then summed over mapped symbols. External SH_B labels have four libraries per group in batch C. GEO sample records list a compound strain and do not independently settle all time and host details. Use the deposited labels and Fig. 7 as context. Neither the injury model nor a sample number gives a matched origin label for Pestal. |
| 3 · Peritoneal binding | [GSE288282](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288282) combined anti-GFP versus IgG BED, three libraries per antibody. [GSE62826](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE62826) untreated C57BL/6 LPM calls from [PU.1](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1533894), [H3K4me2](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1533892) and [H3K27ac](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1533890). GSM1533895 is the PU.1 input. | Use the deposited calls. No new peak calling or per-mouse estimates. The cultured GSM1533966 is excluded. An interval is a genomic feature. |
| 4 · C/EBPβ | [GSE173970](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173970) RNAseq_samples_gene_counts, adult BAL RNA-seq only. WT GSM5283638–41, low GSM5283642–45 and high GSM5283646–49. Metadata confirm a fourth low library. | [Dörr Fig. 2D](https://pubmed.ncbi.nlm.nih.gov/36112694/) reports four mice per genotype. Two sorted KO strata may share donors and both use the same WT. Counts are normalized by all gene counts before excluding ambiguous symbols. Age and gating differences, unknown sample pairing and unresolved batch effects limit cross-study comparison. |

**Coordinate verification, 26 December 2026.** The GEO processing notes for
GSM1533894, GSM1533892 and GSM1533890 (comparison 3) specify mm10
(NCBI 38) for the deposited genomic coordinates. All three compressed
files matched the SHA-256 values in the [phase 3 contract](dialogue_phase3_v1.json)
and [execution record](../../analysis/research/runs/pestal_dialogue_phase3_v1/receipt.json).
The sample records establish the assembly. The hashes identify the files used.

**Second source, 27 December 2026.** The [source paper](https://doi.org/10.1016/j.cell.2014.11.023)
(Gosselin et al. 2014, Data Analysis) maps ChIP-seq reads to the genome of each
mouse strain and builds its two non-reference strain genomes from the mm10
sequence. This agrees with mm10. The three samples used here are C57BL/6, the
reference strain, so no strain conversion is expected, although the paper does
not state the build of each deposited file. The GEO sample pages could not be
reopened on this date, and the [GSE62826](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE62826)
series page names no build. The per-file statement therefore rests on the
26 December reading above.

## Reproducing the comparisons

The [plan](ANALYSIS_PLAN.md) defines contrasts and library sensitivities. All logged RNA contrasts use log₂(value + 1) before group averaging. Compute within-study differences and compare directions or ranks. The studies share neither an absolute expression scale nor interchangeable experimental conditions. No new significance tests were performed.

**Lung.** The origin reference excludes *Klf2*, *Klf4*, *Itgax*, *Itgam*, *Siglecf*, *Cd24a* and *Ptprc*. Four normalized counts per side determine stability under each single-library omission. Pestal omissions are separate. In phase 4 each reference KO stratum is compared with the four littermate WT libraries. The two strata are never pooled. Count stability under omission describes the observed samples only.

**Coordinates.** Use [mm39 to mm10](https://hgdownload.soe.ucsc.edu/goldenPath/mm39/liftOver/mm39ToMm10.over.chain.gz) and [reverse UCSC chains](https://hgdownload.soe.ucsc.edu/goldenPath/mm10/liftOver/mm10ToMm39.over.chain.gz). Retain single, collinear, same-chromosome positive-strand blocks spanning the entire peak and returning exactly to its original position. Treat calls as half-open intervals. Center a 200 bp window within 2 bp of the peak midpoint for packed [mm10 sequence](https://hgdownload.soe.ucsc.edu/goldenPath/mm10/bigZips/mm10.2bit) access.

Require complete coverage by a [50-mer Umap span](https://bismap.hoffmanlab.org/raw/mm10/k50.umap.bed.gz), exclude N blocks and the [mm10 blacklist](https://github.com/Boyle-Lab/Blacklist/blob/master/lists/mm10-blacklist.v2.bed.gz), and require H3K4me2 at the center. Controls are a 200 bp grid starting at H3K4me2 boundaries, excluding overlap with reciprocally placed KLF2 intervals. Match without replacement by chromosome, 5 percentage point GC bins, H3K27ac center status and distance to the nearest [RefGene TSS](https://hgdownload.soe.ucsc.edu/goldenPath/mm10/database/refGene.txt.gz) with cuts at 500, 2,000, 10,000 and 50,000 bp. The figure uses rounded proximity labels. The exact split is <2,000 versus ≥2,000 bp. Repeated control-pool means weight each stratum by matched case count. Seed 20261225 fixes the sampled pairing. Histone marks do not provide direct accessibility measurements.

**Runtime.** Python 3.12.10, NumPy 2.5.1, pandas 3.1.1, SciPy 1.18.0, h5py 3.16.0 and Matplotlib 3.11.1. Use the [repository preflight and runner](../../docs/RESEARCH_GOVERNANCE.md) with fresh run IDs and verified inputs. Keep original run paths intact. The final verification contract also preserves the failed receipt. Its input can be restored verbatim from [this copy](../../analysis/research/runs/pestal_dialogue_verify_v2/failed_receipt.json) to `raw_data/barton/failed_verify_v1/receipt.json`.

## Run history

| Step | Specification | Receipt |
| --- | --- | --- |
| Acquisition | [Phase 1](dialogue_phase1_v1.json) | [Results](../../analysis/research/runs/pestal_dialogue_phase1_v1/receipt.json) |
| Lung, first attempt | [Phase 2 v1](dialogue_phase2_v1.json) | [Empty gene join, superseded](../../analysis/research/runs/pestal_dialogue_phase2_v1/receipt.json) |
| Lung, corrected | [Phase 2 v2](dialogue_phase2_v2.json) | [Results](../../analysis/research/runs/pestal_dialogue_phase2_v2/receipt.json) |
| Occupancy | [Phase 3](dialogue_phase3_v1.json) | [Results](../../analysis/research/runs/pestal_dialogue_phase3_v1/receipt.json) |
| C/EBPβ, initial | [Phase 4](dialogue_phase4_v1.json) | [Initial denominator, superseded](../../analysis/research/runs/pestal_dialogue_phase4_v1/receipt.json) |
| Post hoc checks | [Detection, domain interior and loci](dialogue_detail_v1.json) | [Results](../../analysis/research/runs/pestal_dialogue_detail_v1/receipt.json) |
| Arithmetic check | [Verification v1](dialogue_verify_v1.json) | [Failed complete-pair check](../../analysis/research/runs/pestal_dialogue_verify_v2/failed_receipt.json) |
| Authoritative phase 4 and checks | [Verification v2](dialogue_verify_v2.json) | [Corrected results and verification](../../analysis/research/runs/pestal_dialogue_verify_v2/receipt.json) |

**Two corrections matter.** GSE82158 labels Ensembl gene identifiers as Symbol. The original join found zero matched genes. Version 2 uses the [release 90 crosswalk](../../analysis/research/runs/pestal_dialogue_phase2_v2/id_map.tsv) and requires both reference directions. Separately, phase 4 initially counted 11,123 gene rows. *Dpp3* and *Klhl17* lacked local Pestal effects. An independent rank calculation returned a nonfinite result. The original pandas correlation omitted missing values after ranking, while the reported row count included them. The final calculation removes both before ranking and counting. The resulting 11,121 complete pairs leave the rounded interpretation unchanged. The retained marker panel and detection sensitivity did not contain either missing comparison.

[Arithmetic verification](../../analysis/research/runs/pestal_dialogue_verify_v2/verification.tsv) checked the two culture log ratios and Pestal column joins, summed Klf2 targets directly from four H5 files, reconstructed reference directions using geometric means, counted PU.1 overlaps with separately sorted endpoints and recomputed adult CPM contrasts and ranks with SciPy. These checks reuse the original observations. They establish computational consistency only.
