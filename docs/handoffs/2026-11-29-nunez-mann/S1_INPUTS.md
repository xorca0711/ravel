# Qualified measurements for the four first comparisons

The [comparison program](primary_comparison.py) implements the S1 calculations. Each paper has a registered **draft** S1 contract. Its only current input is the real source inventory used for planning. Keep this draft as the historical starting point. Once actual measurements qualify, create a new frozen contract: bind the extracted TSV and original measured sources as discovery inputs with their hashes, check both against the source, record the unit crosswalk and exposure, point the first argument at the new contract itself, register it, and enumerate the figures. The runner rejects an unfrozen draft. The program also rejects a measurement table or source that the contract does not identify. Use `research_gate.py preflight ... --inputs`, `run` and `verify` as in the [handoff](README.md).

## Measurement format

Use one observed value per biological preparation, pool or documented biological replicate, arm, feature and stratum. Export an UTF-8 tab-separated file with these columns in order.

```text
endpoint	block	feature	stratum	arm	unit	value	source_path	locator
```

**block** identifies a compatible experiment, preparation type, cohort and normalization method. Use separate blocks where the units or normalization differ. **unit** identifies the independently measured culture, preparation or pool within the block. Where IDs are unavailable, record that limitation in the paper and keep the panel as a readback. **source_path** identifies a separate frozen input and **locator** identifies its exact row, sheet, accession or lane. Retain the source crosswalk, preprocessing code and decisions about missingness alongside the qualified input. Collapse technical repeats only by an explicitly documented rule. Summary bars, published SDs and gated events cannot be entered as replicate observations.

| Paper | Endpoint and keys | Calculated comparison |
|---|---|---|
| N1 | `off_percent`, the source gene DYNC2LI1, LAMP2 or MYL6, observed day as stratum, arms `CRISPRoff` and `mutant` | Percentage-point difference at each day and locus, with all culture observations. Lines join group means over actual days. Individual cultures are never paired across days by row order. |
| N2 | `establishment_FSS` in CD55, named factor, arms `CRISPRoff` and `CRISPRi`; separately `maintenance_reactivation_percent` in pre-silenced CLTA, factor and arms `perturbation` and `NT` | FSS difference within the establishment experiment and percentage-point reactivation within maintenance. Show the DNMT1 control. If a maintenance comparison reuses NT observations across factors, use the same original unit IDs/locators and disclose reuse. Do not difference these two assays against one another. |
| M1 | `loading_normalized_protein` for `PKCtheta` and `PKCeta` from the same four-day primary-cell comparison, `agonist` and `vehicle` | Mean of within-preparation log₂ ratios. The isoform contrast uses only preparations with all four qualified measurements. List missing arms and unmatched preparations. A representative JPEG without denominators goes in a cited readback. |
| M2 | `normalized_interval_signal` for fixed build/interval/gene (feature), antibody mark (stratum), `ACSS2NLS` and `EV` | Difference in mean comparable signal within interval, mark and cohort. Each point represents an actual library or independent pool. Specify the coverage, track scale and offsets in the frozen contract. Coordinate-only peaks qualify for the separate overlap description in the plan. |

The program writes `observations.tsv`, `contrasts.tsv`, `figure_index.tsv` and one PNG per observed (endpoint, block, feature), sorted lexically with filenames `figures/panel_01.png` onward. Determine panel identities and enumerate filenames from the qualified unit/feature map before freezing. Include the source-defined expected arms and time points in the upstream unit map. Missing arms have an explicit status for a represented stratum. An entirely absent planned feature, stratum or experiment belongs in the paper's exclusions table. Check the index, the receipt, and independently recalculate the first and last time points, phase contrasts, complete four-lane contrasts or pooled-mark differences before adding inline figures. Matplotlib is needed only for the measured-data plotting step.

The source inventories can always be replayed offline. S1 uses small qualified measurement tables. Genome-scale processing and literature extensions follow the corresponding paper plan after the required data, units and downstream estimand are established.
