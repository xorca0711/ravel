# Evidence and source availability for the seven Divekar questions

This initial review preceded numerical analysis. See the [execution ledger](DIALOGUE_EVIDENCE.md) for subsequent file qualification and the [results](DIALOGUE_RESULTS.md) for the current interpretation.

[Phase proposal](DIALOGUE_PLAN.md) · [Existing reproduction](RESULTS.md) · [Earlier literature review](LITERATURE.md)

**Reviewed 25 December 2026, Asia/Seoul.** This is a targeted source assessment. It separates the published evidence, figures already examined by Ravel, and sample records that could support new comparisons. GEO sample counts below are records, not counts of independent biological replicates. No new biological effects were estimated. File listings do not verify matrix contents, normalization or mapping quality.

## Direct evidence and its limits

| Source and exact locator | What the evidence supports | Consequence for the proposal |
|---|---|---|
| [Divekar et al., bioRxiv v1, 22 October 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/), Figs. 1G–H, 2, 3 and Tables S1–S5 | The pool measures CD55-positive enrichment in K-562. The arrayed readout uses fluorescence ratios. Early APEX2 lists come from a different locus and cell line. Fig. 3I separates the DNA methylation gains across writer fusions. | Use the [corrected v2 files](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json) for Phase 1. Preserve sign reversals across guide libraries. No inference about recruitment order or single-cell reactivation fractions. |
| [Same preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/), Figs. 4–5, S6, S8 and model in Fig. 6 | H9 repriming under METTL3 inhibition links less DNA methylation at selected repeats with more HERV-K RNA. The primed-cell comparison assesses a different stage. The Discussion considers RNA destabilization. | Use published directions until replicate-level source measurements are available. Underlying RNA production, turnover, substate composition and the precise role of methylation remain separable questions. |
| [Nuñez et al., Cell 2021](https://doi.org/10.1016/j.cell.2021.03.025), Figs. 1L, 2, 5F–I and S4 | Durable silencing, maintenance perturbations and cell-state transitions offer context for challenge experiments. | The earlier system cannot supply a matched WTAP-versus-catalytic-fusion rechallenge. |

**Direct data access.** Searching [NCBI BioProject](https://www.ncbi.nlm.nih.gov/bioproject/?term=PRJNA1477060) and [NCBI SRA](https://www.ncbi.nlm.nih.gov/sra/?term=PRJNA1477060) by the exact term `PRJNA1477060` via ESearch returned HTTP 200 and zero hits in each database. The [ENA read-run report](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1477060&result=read_run&fields=run_accession%2Cstudy_accession%2Cfastq_ftp&format=tsv) returned HTTP 200 with a header only. These routes yielded no public run IDs on this date. Recheck at execution and resolve assay and sample identity before assigning a released run to a figure.

## Mechanistic alternatives

- **Q1–Q2.** [Zhang et al., 2026, abstract, WTAP assembly mutations](https://pubmed.ncbi.nlm.nih.gov/42231024/) ties disruption of the writer assembly to reduced RNA methylation. This makes a structural role compatible with catalytic dependence. [Chen et al., 2021, YTHDC1 depletion and repeat H3K9me3](https://doi.org/10.1126/science.abe9015) and [Li et al., 2020, YTHDC1–KDM3B recruitment](https://pubmed.ncbi.nlm.nih.gov/32778823/) support distinct chromatin outcomes. Neither establishes the relevant DNMT3A partner at CD55.
- **Q3–Q5.** [Zhu et al., 2025, L1PA RNA and LTR repression in trans, abstract](https://www.sciencedirect.com/science/article/pii/S1934590925003716) motivates separating RNA source and target copies. [Sun et al., 2023, Fig. 6](https://doi.org/10.1038/s41588-023-01452-5) places YTHDC2 and TET1 at LTR7/HERV-H, an opposing demethylation example. [Chelmicki et al., 2021, IAP RNA stability assays](https://doi.org/10.1038/s41586-020-03135-1) supports turnover as a rival explanation for RNA abundance in a different species. Keep LTR7, LTR5_Hs and LINE families separate.
- **Q7.** [Tan et al., 2024, abstract, lesional WTAP and keratinocyte differentiation assays](https://pubmed.ncbi.nlm.nih.gov/38029838/) motivates evaluating WTAP alongside FLG and KRT1. [An independent study of WTAP in dendritic cells, abstract](https://pubmed.ncbi.nlm.nih.gov/41297667/) makes immune-cell effects a competing explanation for a tissue signal. Neither establishes lasting DNA methylation in recovered keratinocytes.

## Public datasets screened for feasibility

### Phase 2 · An alternative model of METTL3 loss

[Zhang et al., Nucleic Acids Research 2025, Figs. 2, 3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12038396/) already links LTR5_Hs, TFAP2C and nearby host genes. The [GSE275738](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275738) subseries share this study. Each assay adds a different measurement. Reanalysis cannot count as independent replication of Zhang.

- [GSE274217](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274217) lists 28 RNA records and `GSE274217_gene_name.csv.gz`, `GSE274217_repName.csv.gz` and `GSE274217_repLocus.csv.gz`. GSM8445377–GSM8445388 describe expanded-potential cells in clones 1 and 2 with doxycycline and after withdrawal at passages 2 and 3. Two labels per arm need culture verification. The primed series begins at GSM8445389 with clone 1 and the naïve series at GSM8445395 with clone 2. State and clone cannot be separated in that comparison.
- [GSE275948](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275948) lists P0/P2 ATAC records GSM8488487–GSM8488490. GSM8723039–GSM8723044 contain WT control, WT plus STM2457 and TFAP2C knockout plus STM2457. The listed arms lack untreated knockout. Estimate only contrasts supported by those arms.
- [GSE275737](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275737) lists 21 ChIP records. [GSE276022](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE276022) lists three P2 4C records, which cannot show a contact change from baseline. [GSE276023](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE276023) lists P0/P2 enrichment and input. Verify copy resolution and a common assembly before using these as annotations.

### Phase 3 · Unperturbed human stem-cell capacitation

[Science Advances 2023, capacitation samples and methylome methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10541016/) and [GSE218512](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218512) cover [ATAC](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218509), [ChIP](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218510) and [PBAT](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218511). The 24 PBAT records list coverage files. Examples are reset H9-EOS and HNES1 at day 0 (GSM6749214 and GSM6749217) and day 10 (GSM6749224 and GSM6749227). Repeated ATAC labels need preparation IDs. Resolve the later day-20 labels against the culture descriptions before any longer follow-up. The series lacks matching RNA. Only the developmental comparison is available.

### Phase 4 · Challenge after editing

[Integrated epigenetic and genetic programming of primary human T cells, Fig. 1b–c](https://www.nature.com/articles/s41587-025-02856-w) follows surface expression of CD151, CD55 and CD81 through restimulation over 28 days. Check for donor-resolved protein measurements bracketing stimulation before proposing estimates. [GSE306915](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306915) has day-28 RNA labels for donors 1 and 2 (GSM9212462–GSM9212467). [GSE306917](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306917) lists methylation samples with donor labels 3 and 4 and technical replicates. A common target or time point does not establish a paired donor. Neither series provides the CLTA challenge.

### Phase 5 · Acute cytokines and clinical recovery

- [GSE243634](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243634) lists `GSE243634_counts.csv.gz` and 16 records (GSM7792074–GSM7792089) for two atopic dermatitis donors across control, IL-4, IL-13 and combined treatment. Check both condition and treatment fields. Handle repeats within donor. This series lacks a washout or rechallenge.
- [GSE130588](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130588) lists 208 array records. Sample titles and example records GSM3744205–GSM3744210 distinguish visit, site class and treatment. Count complete pairs separately by arm before estimating change. The [trial report, Fig. 5C](https://www.sciencedirect.com/science/article/pii/S0091674918312661) includes filaggrin staining. A probe-level expression contrast cannot substitute for that protein measurement.
- [GSE162054](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE162054) has four records, GSM4932358–GSM4932361, all labeled spontaneously healed atopic dermatitis. The study description alone does not give the control sample key needed here.

## Search scope and remaining checks

Searches used the web index, PubMed, PMC, article pages, GEO series and sample records, NCBI ESearch and ENA. The 29 November [literature synthesis](LITERATURE.md) supplies the earlier mechanistic precedents. This update prioritized primary comparisons and contrary results. Abstract or metadata access is identified where it limits the inference. Selected queries from 25 December 2026 were

- `"PRJNA1477060" H9 m6A data runs methylation Divekar 2026`
- `2026 WTAP assembly mutation m6A Zhang WTAP VIRMA structure METTL3 human cells assembly 2026 PMID`
- `"METTL3" "hEPSCs" "LTR5_Hs" TFAP2C P0 P2 ATAC RNA stability enhancer CRISPRi Zhang HERVK RNA changes passage GSE275738 supplementary figure HERVK distinct`
- `"GSE218511" methylation human naive capacitation H9 "GSE218512" WGBS Day 10 RNA-seq HNES1`
- `CRISPRoff epigenetic memory transient activation challenge gene reactivation DNA methylation VPR challenge chromatin time course 2026`
- `site:ncbi.nlm.nih.gov/geo atopic dermatitis keratinocytes interleukin 13 withdrawal IL-4 washout timecourse FLG 3D skin type 2 inflammation`
- `"GSE130588" "week" "patient" Week 4 Week 16 baseline sample biopsy NM GEO skin paired 16 W16`
- `"GSE162054" GSM donor demultiplexed pool blister atopic RNA FLG counts patients keratinocytes donors batch`

The review did not include downloading and validating the external numerical matrices, obtaining unpublished flow data, or an exhaustive novelty search. Before numerical execution, verify exact file versions, biological replication and assay-specific exclusions under the [repository workflow](../../docs/RESEARCH_GOVERNANCE.md).
