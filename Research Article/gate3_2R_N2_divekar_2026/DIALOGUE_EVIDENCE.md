# Divekar extension evidence and reproducibility

[Phase 9 execution records](DIALOGUE_NINE.md#execution-records) · [Clinical linkage and access](DIALOGUE_RELAPSE.md)

For the later analyses, see the [Phase 6–8 source audit and execution ledger](DIALOGUE_AUDIT.md). Earlier print editions remain archived. The [current gallery](DIALOGUE_FIGURES.md) includes [Figure 16](../../analysis/research/runs/dv26_tanplot_v1/Di26_F16.pdf). The [Tan comparison](DIALOGUE_TAN.md#evidence-and-reproduction) links the follow-up contracts, scripts and receipts. The [skin analysis ledger](DIALOGUE_SKIN.md#reproduction) covers the three paired comparisons.

[Results](DIALOGUE_RESULTS.md) · [Gallery](DIALOGUE_FIGURES.md) · [Proposal](DIALOGUE_PLAN.md) · [Literature and source search](DIALOGUE_SOURCES.md)

## Execution ledger

The owner is Di26-P01. These are exploratory article-local estimates after exposure to the preprint, prior Ravel results, external reports, source headers and selected input values. Later steps also had access to completed earlier phases. Every numerical run had a registered, committed specification before execution. The [registry](../../analysis/research/registry.json) lists contracts and receipts. A successful execution leaves scientific acceptance unassessed.

| Analysis | Frozen contract and input hashes | Entrypoint | Record |
|---|---|---|---|
| Shared target and score audit | [screen_v1](Di26.screen_v1.json) | [Python](dialogue_screen.py) | [Receipt](../../analysis/research/runs/dv26_screen_v1/receipt.json) |
| Cytokine responses | [acute_v1](Di26.acute_v1.json) | [Python](dialogue_acute.py) | [Receipt](../../analysis/research/runs/dv26_acute_v1/receipt.json) |
| Repeat RNA and concentration | [repeat_v1](Di26.repeat_v1.json) | [Python](dialogue_repeat.py) | [Receipt](../../analysis/research/runs/dv26_repeat_v1/receipt.json) |
| Clinical biopsy gaps | [recovery_v1](Di26.recovery_v1.json) | [Python](dialogue_recovery.py) | [Receipt](../../analysis/research/runs/dv26_recovery_v1/receipt.json) |
| Host and chromatin controls | [host_v1](Di26.host_v1.json) | [Python](dialogue_host.py) | [Receipt](../../analysis/research/runs/dv26_host_v1/receipt.json) |
| Skin source summaries | [cells_v1](Di26.cells_v1.json) | [Python](dialogue_skin_cells.py) | [Receipt](../../analysis/research/runs/dv26_cells_v1/receipt.json) |
| CpG dyad coverage | [pbat_v1](Di26.pbat_v1.json) | [Python](dialogue_pbat.py) | [Receipt](../../analysis/research/runs/dv26_pbat_v1/receipt.json) |
| Common-coordinate summaries | [joint_v1](Di26.joint_v1.json) | [Python](dialogue_capacitation.py) | [Receipt](../../analysis/research/runs/dv26_joint_v1/receipt.json) |
| Original plots | [gallery_v1](Di26.gallery_v1.json) | [Python](dialogue_figures.py) | [Receipt](../../analysis/research/runs/dv26_gallery_v1/receipt.json) |
| Reviewed print edition | [gallery_v2](Di26.gallery_v2.json) | [Python](dialogue_print_v2.py) | [Receipt](../../analysis/research/runs/dv26_gallery_v2/receipt.json) |

The first print run emitted a Matplotlib legend warning. The [second specification](Di26.gallery_v2.json) preserves v1, aligns marker shapes, limits legend handles to labels, moves a scatter annotation outside the data area and adds the overview and bookmarks. The panels use the same tables. A SciPy warning in the cell-source run concerns the future sparse return type of mmread. Current arrays were converted to CSR and all cell and count checks passed. Generated SVG path spacing and captured warnings are preserved byte for byte.

## Phase 0 · Checks that governed the remaining phases

Public files were recovered and decisions updated on 25 December 2026, Asia/Seoul. The [initial search](DIALOGUE_SOURCES.md) records unsuccessful direct access to PRJNA1477060, the input inventory and original literature comparisons. Phase 4 ended at source inspection. The remaining numerical tasks used the released data as follows.

| Inputs | Qualification and handling |
|---|---|
| Original pooled screens and APEX lists | Use the corrected shared-source v2 extraction. Exclude ambiguous rows in priority order. Check the shared pool by gene. Do not convert missing APEX entries into numerical fold changes. |
| [GSE243634](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243634) | The file ending in CSV is tab separated. Raw gene counts use Ensembl identifiers. Matrix order differs from SOFT. Join by exact title. Control appears in a second condition field and other arms in treatment. Verify the five stable identifiers by GENCODE v47. The original alignment used Ensembl 103. |
| [GSE274217](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274217) | Each matrix contains 32 data columns versus 28 public sample records. Use only the twelve explicit EPSC num1 and num15 P0, P2 and P3 columns outside allRNA. Do not assign num15 to a named GSM by guessing. Fractional count values are preserved. All 558 LTR5_Hs, 204 HERVK-int, 1,719 LTR7 and 1,258 L1HS row intervals matched hg38 RepeatMasker coordinates and family labels. |
| [GSE275948](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275948) and [GSE276022](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE276022) | P0 and P2 ATAC tracks merge replicates. The later six individual tracks have two labels per arm. WT control, WT STM2457 and knockout STM2457 support two separate contrasts. No untreated KO. The P2 4C file is an aggregate viewpoint track. It cannot provide independent source-to-target links per LTR. |
| [GSE276023](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE276023) | The archive contains 16 strand-specific bigWigs, with IP and input records. [Zhang, MeRIP methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC12038396/) describes strand-specific visualization and separate consensus-based TE analysis. Copy-specific IP assignments and read-count scaling were not established. No per-copy m⁶A enrichment was calculated. |
| [GSE218511](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218511) and [GSE218509](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218509) | Fifteen PBAT files cover HNES1 (4 and 4 preparations) and reset H9 (3 and 4). Bismark uses 1-based positions on hg38. Pool methylated and total counts across complementary cytosines at reference CpG dyads. Each ATAC line and stage has two biological tracks, with split source labels. Coordinate alignment does not pair cultures across assays. |
| [GSE123055](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE123055) | The [capacitation article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10541016/) identifies this previously published RNA study. The released count table has Ensembl gene IDs. It lacks LTR5_Hs and HERVK-int features. No temporal repeat transcription estimate was derived. |
| [Primary T cells, Fig. 1b–c and data availability](https://pmc.ncbi.nlm.nih.gov/articles/PMC13336058/) | Check the full XML and four-file supplement package. The workbook contains flow and western blot antibodies, HDRT sequence, sgRNAs and UTRs. The source-data PDF contains Fig. 5 blots. Neither has donor-level Fig. 1 values. Confirmed CD55 and CD81 RNA and WGBS donor-label mismatch from [GSE306915](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306915) and [GSE306917](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306917). |
| [GSE130588](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130588) | Check the 208 array columns against GSM sequence. Parse visits and treatment from the series matrix. Twelve single-symbol probes across five genes matched GPL570. WTAP uses a within-sample median with suffix-flagged probes excluded, SERPINB3 uses both flagged probes because there was no unflagged option. Display all individual probes. No clinical identifiers were needed in the reported table. |
| [GSE158432](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158432) | Ten processed matrix, feature and barcode sets. One untreated sample, five at 16 weeks, four at one year. No matched longitudinal comparison. The four [GSE162054](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE162054) records describe healed samples without the necessary comparison key. No cross-cohort substitution. |

**Further searches on 25 December.** Searches included “Integrated epigenetic and genetic programming source data Fig. 1 CRISPRoff CD55 28 days donor”, “naive pluripotency human markers KLF17 TFCP2L1 DNMT3L ALPG DPPA3 KLF4” and “dupilumab atopic dermatitis single cell keratinocytes before after skin 16 weeks”. The [human naïve marker study, Fig. 6C](https://pmc.ncbi.nlm.nih.gov/articles/PMC5459756/) supplied five marker names. ALPG was added from Zhang. The [independent skin paper](https://pubmed.ncbi.nlm.nih.gov/33483337/) identified cellular persistence as a plausible rival. Its GEO series supports descriptive source analysis. No cell label was taken as an assignment of tissue-wide signal to a particular cell type.

## Reproduction notes

- Files named in contracts are relative to the worktree. Download public source files under the ignored `raw_data/dv26/` folder. Use the GEO series links above for supplementary files, individual GSM records for PBAT and the six ATAC condition files, the series matrix for GSE130588 and [GPL570](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570) for probe annotation. SOFT records used the accession with `targ=gsm&form=text&view=full`. Match original byte digests before execution. Metadata can change.
- Reference files came from [UCSC hg38 tables](https://hgdownload.soe.ucsc.edu/goldenPath/hg38/database/) (rmsk.txt.gz, wgEncodeGencodeCompV47.txt.gz and wgEncodeGencodeAttrsV47.txt.gz, stored as rmsk.gz, gencode47.gz and attr47.gz), [hg38.2bit](https://hgdownload.soe.ucsc.edu/goldenPath/hg38/bigZips/hg38.2bit), [Umap k100](https://bismap.hoffmanlab.org/raw/hg38/k100.umap.bed.gz) and the [ENCODE blacklist](https://github.com/Boyle-Lab/Blacklist/blob/master/lists/hg38-blacklist.v2.bed.gz). Single-read mappability is a proxy. It cannot resolve ambiguity in a particular library.
- The local machine handled concurrent, memory-bounded jobs. The analysis used Python 3.12, pandas, NumPy, SciPy and Matplotlib. Track operations used pybigtools 0.3.0 in x64 Python, verified primary chromosome length and converted chromosome prefixes. The report used ReportLab 5.2.0 and pypdf 6.14.2. Scripts receive a new output directory from the [repository runner](../../docs/RESEARCH_GOVERNANCE.md). Never reuse an existing run ID. The earlier evidence remains frozen.
- The [independent check script](verify_dialogue.py) checks both library totals from screen rows, all 80 acute expression values and 30 contrasts, 10 patient-arm changes, transfer and largest-locus omissions for both focal repeat families, eight host contrasts, two ATAC comparisons, single-cell count conservation and stratum medians. It reconstructs a 22-dyad HNES1 LTR5_Hs example at chr1 start 1,409,806 (zero-based) from the raw PBAT files for both stages. It also checks stage means and quadrant totals. The checks were run in sections as phases completed. BigWig slices were cross-checked against overlap-weighted records. These are numerical checks on shared data.
- Repeat-coupled genes are nearest-start-site assignments, separate from the preselected gene panel. Offsets, normalization and comparisons are specified in the frozen contracts. The initial setup and selected outcomes informed later steps. No new A identifier, hypothesis acceptance or claim-grade change is implied.

## Additional source-inspection digests

The numerical contracts contain the hashes for all computational inputs. These additional files informed qualification and interpretation only. XML and the supplement ZIP came from Europe PMC for PMC13336058, PMC12038396 and PMC10541016. The GEO archive and sample descriptions came from the accessions above.

| Local name | SHA-256 |
|---|---|
| tc.xml | ed33454560b06fcc96923de979c886428c9b7edac8196f804d7ee743c7fff563 |
| tc_bundle.zip | 8e3340ebb1f32d23a55f26c7d5577f8692a9ddad7c37645b406c73db6e326c24 |
| 306915.soft | 4a3e42a0268f8eb2081d2e5cf610dd5a19b8d6a31895251525dbc2aea50c7ada |
| 306917.soft | 76b165d90c7adeda6f2a5a87b1c0e19cb2f118ef4b50b03631a223c3126cf079 |
| GSE276023_RAW.tar | 3dedd62c0f2b1405fe75d3a6a6b45a396b1b0b739f939626f5b47bf2009e2c54 |
| 276023.soft | 18b9ebd928d9e51c116209a147c82f28d3f3b250c468a75563ef8d7612cac5ea |
| GSE123055_counts.txt.gz | 3f8eaa4c42aa3649a802bc85dd2c5b461bd7f0cd8e8020a91a1c3c3b6fa15885 |
| 162054.soft | d0d9bf10ee8ec3994b7c8cfb79aa5c5f6274a2553167e1d852cf0cfd48a71e50 |
| zhang.xml | 8a8f35e2559ff4dc32f9fc1cf8299e692cf5215076df8f3c52eddd2263370cf9 |
| cap.xml | 8bb068ec1a8efefa7b140018a5f8a48d220a83cec343138cd1ebcbffad559006 |
