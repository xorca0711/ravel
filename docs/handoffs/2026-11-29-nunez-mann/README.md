# Nuñez and Mann · four second-round pipelines

These handouts start with four different biological comparisons. The owner completed the readings on 29 November 2026. The literature and figure locators in each paper folder identify the exact version reviewed. The first runnable stage (S0) qualifies public records from dated snapshots. S1–S4 specify the reproductions, alternatives and evidence needed for a biological result.

| Paper plan | First biological comparison |
|---|---|
| [N1 · Nuñez 2021](../../../Research%20Article/gate3_2R_N1_nunez_2021/ANALYSIS_PLAN.md) | Fig. 5F–H · percentage of cells off at each recorded day |
| [N2 · Divekar 2026](../../../Research%20Article/gate3_2R_N2_divekar_2026/ANALYSIS_PLAN.md) | Fig. 2F and J · failure-to-silence scores and reactivation of established CLTA |
| [M1 · Mann 2024](../../../Research%20Article/gate3_2R_M1_mann_2024/ANALYSIS_PLAN.md) | Fig. 2F · matched four-day total-protein response of PKCθ and PKCη |
| [M2 · Ma 2024/2025](../../../Research%20Article/gate3_2R_M2_ma_2025/ANALYSIS_PLAN.md) | Fig. 6C/D · within-mark normalized interval signal in EV and nuclear ACSS2 TIL pools |

## Run the source inventory

Start from the repository root using Python 3.12. The committed snapshots make the first run small and independent of external network availability. Run the four contracts sequentially. Each argument identifies its own owner, code hash, snapshot hash and expected output. The example uses a new run suffix; the research runner preserves an existing directory if that ID was previously used.

```bash
python analysis/scripts/research_gate.py run "Research Article/gate3_2R_N1_nunez_2021/source_contract_v1.json" --run-id n1_nunez_2021_source_v1_replay
python analysis/scripts/research_gate.py run "Research Article/gate3_2R_N2_divekar_2026/source_contract_v1.json" --run-id n2_divekar_2026_source_v1_replay
python analysis/scripts/research_gate.py run "Research Article/gate3_2R_M1_mann_2024/source_contract_v1.json" --run-id m1_mann_2024_source_v1_replay
python analysis/scripts/research_gate.py run "Research Article/gate3_2R_M2_ma_2025/source_contract_v1.json" --run-id m2_ma_2025_source_v1_replay
```

For each ID, run `python analysis/scripts/research_gate.py verify analysis/research/runs/<run-id>/receipt.json`. The output `source_map.tsv` maps public records to their biological uses. An ENA header-only response remains an explicit empty listing. An unreachable service is a separate access failure. A GEO file listing confirms that a file is indexed; verify its checksum, header, assay labels and sample key before biological use.

To refresh a single live source inventory, use `python docs/handoffs/2026-11-29-nunez-mann/source_inventory.py capture N2 /path/to/new-n2-snapshot.json` with a fresh output path. The capture command reads one metadata response at a time (maximum 4 MB per response). A changed input requires a new contract version. Before a biological run, qualify the actual measurements and register a separate contract with their hashes, assay-specific comparator, group labels, biological unit and exposure. The S0 contract covers metadata only.

## Cloud handoff

[First biological comparison code and required measurement tables](S1_INPUTS.md). The four S1 contracts are drafts until their assay-specific measurements qualify. The numerical routines can be exercised on synthetic inputs to verify their behavior independently of the metadata replay.

Use the published **ravel** environment. Inspect the checkout and verify all four plan paths and source contracts at the dispatched revision. If the mounted main predates them, obtain the dispatched branch or the pinned files through the connected repository. Check the base and identities before writes. The expected GitHub identity is `xorca0711`; commits need the verified Xorca author and committer. A cloud-host login alone supplies neither. Preserve branch history, and return a local diff or bundle when publication is unavailable. A source or publishing hold in one paper leaves the other handouts usable.

Start one paper at a time. Use deposited processed data before considering larger inputs: the Nuñez RNA count files, Divekar’s reported supplementary screens, the actual Mann protein/functional measurements when recoverable, and assay-specific Ma chromatin and bulk RNA deposits. For interval assays query only the required intervals in indexed files. For sparse single-cell data use backed/sparse reads and aggregate by documented sample. Inspect disk, memory and worker count on the selected machine before a heavy stage. Keep one large input open at a time. Share only the public study records and these handouts.

## Cloud verification and next available measurements

On 29 November 2026, one Ravel cloud session replayed N1, N2, M1 and M2 in order at `366e91b`. All receipts verified and the four source tables matched the committed originals byte for byte. At `cfe2b57` the worker confirmed the same S0 inputs and maps, preflighted all four S1 drafts and passed the five software regression tests. The observations below record source qualification. Biological S1 measurements have yet to be frozen or run.

| Paper | Source recovered or inspected | First biological input still needed |
|---|---|---|
| N1 | Both [GSE168012 RNA matrices](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE168012) passed gzip checks and their 26 columns map to GSM5123390–GSM5123415. Paper Table S4 (NIHMS1685643-supplement-11.xlsx) contains guide-tiling scores. | Culture-by-day off fractions or FCS with gates, arm labels and cultures for Fig. 5F–H. The RNA matrices support the separate S3 comparison. |
| N2 | [Preprint supplements](https://doi.org/10.64898/2026.10.21.760774) S1–S2 contain primary screen log-enrichment values and S3–S5 contain proximity-proteomics hit tables. The public ENA query and NCBI SRA search for PRJNA1477060 both returned zero runs or hits on the check date. | The CD55 establishment replay needs validation FSS or the underlying induced/uninduced fluorescence. CLTA maintenance needs its own culture-level reactivation measurements and controls. Primary-screen and proteomics work can proceed on their own terms. |
| M1 | [Mann v1](https://doi.org/10.1101/2024.09.26.615103) Fig. 2F and supplement 615103_file08.pdf, Fig. S2B–E, locate the four-day protein comparison and kinetics. Three human tumor GEO references are relevant to the separate expression context. | Matched primary preparations, uncropped linear exposures and loading controls for quantitative PKCθ and PKCη ratios. Preserve the paper’s direction as a panel readback while those inputs remain unresolved. |
| M2 | [GSE235005](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE235005) lists 12 mm10 bigWigs for GSM7493083–GSM7493094, two per arm and mark. The first track header was checked. [GSE235006](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE235006) has four FPKM columns matching the arm/replicate labels of GSM7493095–GSM7493098. | Freeze exact mm10 intervals, verify track normalization, and resolve what the two libraries represent relative to the reported six-mouse pools. The RNA table’s embedded command names eight tags for four columns; the tag-to-column map remains open. |

For full analyses, each session can follow its own plan and source holds. A failure to recover flow or immunoblot measurements affects only that assay. Use the independently available RNA, primary-screen, proteomics and chromatin material for their own comparisons.

## Paper package

Each paper’s S0–S4 plan ends with the source qualification, a reproduced outcome or explicit hold for each stage, a result in biological terms, the best alternative explanation, and a literature comparison. For each qualified numerical replay publish the generating script, frozen contract, source values, transformation and receipt. Create an inline Markdown gallery of new figures calculated from the qualified data. Identify published panels used for readback, source-defined digital estimates and shared-source reanalysis at the point of use. If quantities are unavailable, retain the original panel citation and the exact missing input; no artificial scatter points or replacement molecular readout. A subsequent session should be able to tell which stage ran, which files it used and which comparison is still open.
