# Evidence and source decisions for Phases 6–8

[Subsequent paired skin analyses](DIALOGUE_SKIN.md) · [Current integrated report](../../analysis/research/runs/dv26_adplates_v1/Divekar_integrated_report.pdf)

[Findings](DIALOGUE_FOLLOWUP.md) · [Prospective rationale](DIALOGUE_CONTINUATION.md) · [Figures and source tables](DIALOGUE_FIGURES.md) · [Earlier inputs and evidence](DIALOGUE_EVIDENCE.md)

**Di26-P01 · 26 December 2026, Asia/Seoul.** The owner requested parallel comparisons of chromatin context and transfer of METTL3 response across systems, plus a source assessment for skin memory. Numerical comparisons are exploratory. Previously seen tables and published observations are recorded in the contracts.

## Run ledger

| Comparison | Frozen design | Implementation | Execution receipt |
|---|---|---|---|
| 6A · Track agreement | [Contract](Di26.concordance_v1.json) | [Python](dialogue_concordance.py) | [Receipt](../../analysis/research/runs/dv26_concordance_v1/receipt.json) |
| 7 · Coordinate transfer | [Contract](Di26.transfer_v1.json) | [Python](dialogue_transfer.py) | [Receipt](../../analysis/research/runs/dv26_transfer_v1/receipt.json) |
| 6B–D · Histones, motif and line consistency | [Contract](Di26.chromatin_v1.json) | [Python](dialogue_chromatin.py) | [Receipt](../../analysis/research/runs/dv26_chromatin_v1/receipt.json) |
| 8 · File qualification | [Amended contract](Di26.skinaudit_v2.json) | [Python](dialogue_skin_audit_v2.py) | [Receipt](../../analysis/research/runs/dv26_skinaudit_v2/receipt.json) |
| Follow-up layout archive | [Contract](Di26.followup_v1.json) | [Renderer](dialogue_followup_print.py) | [Receipt](../../analysis/research/runs/dv26_followup_v1/receipt.json) |
| Current publication figures 1–11 | [Contract](Di26.publication_v1.json) | [Renderer](dialogue_publication.py) | [Receipt](../../analysis/research/runs/dv26_publication_v1/receipt.json) |

Parallel runs 6A and 7 use prior inputs directly. The histone comparison followed review of both results. The first four-figure report and earlier seven-figure report remain frozen. The [publication edition](../../analysis/research/runs/dv26_publication_v1/Divekar_integrated_report.pdf) redraws the same numerical results in the [Nb3 gallery style](../gate2_N2_nabhan_2026/FIGURES.md). Its checks include [independent arithmetic verification](verify_continuation.py) of pairwise track inequalities, coordinate keys, prior denominators, raw correlations and partial correlations via inversion of a rank correlation matrix.

## Chromatin and RNA source qualification

- [GSE218512](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218512) links the same [ATAC and PBAT intervals](../../analysis/research/runs/dv26_joint_v1/joint.tsv) to [GSE218510](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218510). Consult the [original capacitation study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10541016/), Fig. 4D–F and the ChIP, PBAT and ATAC methods. Only day 0 and 10 in HNES1 and chemically reset H9-EOS qualify. Each group has two ChIP tracks. Count all strict comparisons across stages without assuming a pair key.
- Download the series SOFT and the GEO archives ending in `peaks.tar.gz`, `H3K27ac.tar.gz` and `H3K9me3.tar.gz`. Under `raw_data/dv26/hmod/` use only the 16 direct bigWig members matching the contract, with original names. MACS2 text coordinates are 1-based inclusive, verified against interval length. The 40 R1 and R2 peak tables cover H3K27ac, H3K9me3, H3K4me1, H3K4me3 and H3K27me3. ChIP track intensity was assessed for the first two marks. The remaining three have peak overlap evidence only. Track extraction verifies hg38 chromosome length and selected values against width-integrated records.
- [JASPAR MA0814.3](https://jaspar.elixir.no/matrix/MA0814.3/) is a human ChIP-derived TFAP2C motif. Use the [four-row profile](https://jaspar.elixir.no/api/v1/matrix/MA0814.3.pfm) with the frozen UCSC hg38 two-bit reference. Scan both strands with a uniform nucleotide background and 0.5 pseudocount per base per position. The maximum score can depend on length and composition. One profile cannot capture all binding modes.
- Phase 7 uses the [prior element table](../../analysis/research/runs/dv26_host_v1/element.tsv) derived from [GSE274217](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274217) and [GSE275948](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275948). The [Zhang study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12038396/), Figs. 4, 5 and 7, is the source of the METTL3 comparison. Matrix labels num1 and num15 remain separate. Exact coordinate and strand matches prevent fuzzy joins, but short-read copy assignments remain uncertain. A drug contrast and a knockout contrast under drug share an arm. No independent interaction or causal estimate follows.

## Skin studies

### Search and coverage

On 26 December 2026, NCBI ESearch in GDS used `"atopic dermatitis"[Title] AND ("skin" OR dupilumab) AND "Homo sapiens"[Organism] AND gse[ETYP]`, retmax 400. ESummary returned the [113 matching titles](../../analysis/research/runs/dv26_skinaudit_v2/screened_titles.tsv). These are a search inventory. Fourteen selected [GEO family records](../../analysis/research/runs/dv26_skinaudit_v2/series.tsv) were parsed for sample and file availability, in addition to earlier sources. Targeted web searches included “atopic dermatitis skin challenge patch mite allergen acute biopsy re-exposure”, “atopic dermatitis longitudinal before after dupilumab single cell skin paired skin patients resolution dermatitis”, “GSE193309 spatial temporal transcriptomic profiles longitudinal epithelial AD biopsies sites persistent” and searches by series and GSM. This is a bounded source assessment. Studies outside those searches or available through controlled access may contain additional designs.

[Tan et al., 2024, abstract](https://pubmed.ncbi.nlm.nih.gov/38029838/) links WTAP to differentiation and active lesions. [The dendritic-cell study, abstract](https://pubmed.ncbi.nlm.nih.gov/41297667/) provides a plausible immune contribution. The original [skin comparisons](DIALOGUE_RESULTS.md) found divergent barrier responses, probe disagreement and several cell sources. Distinguishing a persisting epithelial change from an altered immune environment requires a history key and a later response. No new expression or disease-effect estimate was requested for this phase.

### Eligibility decisions

| Series | Verified evidence | Permitted interpretation |
|---|---|---|
| [GSE204762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204762) | 32 human AD 3′ single-cell libraries represent 11 people. Ten have both sites. P8 has lesional skin only. Two pairs at different collection sites, GSM6190740–41 and GSM6190762–63, contain nonnegative integer-valued counts, five target symbols, epithelial, immune and stromal annotations. | **8A first choice.** Check remaining matrices before a full comparison. Combine repeated tissue pieces within patient and site. Report abundance and within-population differences separately. |
| [GSE197023](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE197023) | Seven paired patient labels plus six healthy samples. The available archive has 19 spatial files, with matrix dimensions, barcodes, gene features and spatial keys verified. [GSM5907087](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM5907087) lists no processed file for AD_4_NL. | **8A regional context.** Six complete processed pairs. Spots include multiple cell types. Matching neighborhoods across patients needs separate tissue annotation. |
| [GSE193309](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE193309) | All 339 matrix columns match unique sample titles. 227 AD biopsies represent 29 observed AD subjects. Thirteen have multiple visits. Twelve have both site types at least twice. The released matrix filters low-abundance genes and includes all five targets. | **8B partial.** Repeated tissue sampling with severity and region labels. Lesion status can change across sites. A subsequent nonlesional label alone cannot identify the previously affected patch or prove recovery. |
| [GSE184509](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE184509) | Five H5AD GEX pools contain 20 distinct sample tags from ten participant identifiers with C and H labels and all five genes. Control and dust-mite patches were sampled at 48 hours. The series also contains other assay types. | **8C acute comparator only.** No resolved-site history and subsequent matched rechallenge. Do not pool sorted cells and capture assays. |
| [GSE328048](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE328048) | 54 lesional, 39 nonlesional and 23 control records. The series describes 42 AD patients. | Alternative for cell types. Multiple samples per person require a reliable patient key. The counts are records, not people. |

[Sample key audit](../../analysis/research/runs/dv26_skinaudit_v2/cell_keys.tsv) · [File checks](../../analysis/research/runs/dv26_skinaudit_v2/assays.tsv) · [Missing spatial archive](../../analysis/research/runs/dv26_skinaudit_v2/missing.tsv) · [Visits](../../analysis/research/runs/dv26_skinaudit_v2/visits.tsv) · [Eligible comparisons](../../analysis/research/runs/dv26_skinaudit_v2/availability.tsv)

The five targets were WTAP, FLG, KRT1, S100A9 and SERPINB3. Presence in the gene index does not establish expression. GSE183953 follows blood cells, and GSE158432 lacks the matched within-person skin follow-up needed here. Keep nonlesional skin distinct from never-inflamed skin. Neither lesion-free appearance nor time on treatment establishes a washout.

### Qualification failure and correction

The [first design](Di26.skinaudit_v1.json) stopped because one of twenty spatial sample titles had no archive. The [original checker](dialogue_skin_audit.py) also produced a Python regex escape warning. Its failed record and partial outputs are preserved locally at `raw_data/dv26/failed_skinaudit_v1/` (receipt SHA-256 `1cdfb8443b092cde7623d6dbc52e5bef25a85bff414be2c3b41ff6fae16d2762`). The [amendment](Di26.skinaudit_v2.json) uses raw-string regex notation, records explicit NONE entries, checks each linked file exactly once and refuses unlisted files. Only this successful audit supplies the evidence above.

### Reproduction notes

Use the [Ravel runner](../../docs/RESEARCH_GOVERNANCE.md) with new run IDs for any future executions. The linked contracts contain exact relative paths, input and script SHA-256 hashes, exposure and decision rules. Recover the GEO family SOFT gzip files as accession digits plus `.soft.gz` under `raw_data/dv26`. Individual GSM files, GEX pools and GEO series archives retain their source names. The original ESearch and ESummary JSON files are query-time snapshots. Future database updates may change their bytes. The local Python 3.12 environment used NumPy, SciPy, pandas, Matplotlib, ReportLab 5.2.0 and pypdf 6.14.2. ChIP extraction used x64 Python with pybigtools 0.3.0. HDF5 qualification used h5py 3.16.0. Raw inputs remain local and outside Git. Receipt verification checks recorded integrity. It does not confer scientific acceptance.
