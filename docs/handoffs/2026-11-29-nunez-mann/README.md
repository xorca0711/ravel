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

## Paper package

Each paper’s S0–S4 plan ends with the source qualification, a reproduced outcome or explicit hold for each stage, a result in biological terms, the best alternative explanation, and a literature comparison. For each qualified numerical replay publish the generating script, frozen contract, source values, transformation and receipt. Create an inline Markdown gallery of new figures calculated from the qualified data. Identify published panels used for readback, source-defined digital estimates and shared-source reanalysis at the point of use. If quantities are unavailable, retain the original panel citation and the exact missing input; no artificial scatter points or replacement molecular readout. A subsequent session should be able to tell which stage ran, which files it used and which comparison is still open.
