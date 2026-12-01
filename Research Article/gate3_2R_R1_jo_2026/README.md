# Jo and Karampatzakis et al. (2026) · NK desensitization and lysis during ITPKB inhibition

## Published findings

```text
Expanded human blood NK cells
  ├─ Vehicle history → Raji target lysis
  └─ Ionomycin history → reduced Raji target lysis
                            ↑ partial recovery during GNF362 exposure
```

Fig. 4B–D reports partial recovery of specific Raji lysis during GNF362 treatment after ionomycin history. Fig. 4A reports degranulation after anti-NKp30, K562 or Raji challenge, a separate readout. The paper also reports *Itpkb* upregulation across mouse desensitization settings, including transcriptional comparisons involving 48-hour receptor stimulation in Fig. 1 and Supplementary Fig. 1H. [July 17 bioRxiv preprint v1, PMC13404888](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/)

## Ravel analyses and results

During the qualified 22-hour mouse experiment, mean *Itpkb* increased from 119.237 TPM in vehicle to 189.030 TPM with ionomycin, a difference of +69.793 TPM across three preparations per arm. The 48-hour receptor experiment has six conflicting treatment joins. Original numeric human lysis remains unqualified. [22-hour RNA results](IONOMYCIN_RESULTS.md) · [48-hour join audit](RESULTS.md) · [Source review](SOURCE_REVIEW.md)

## Data and methods

The executed mouse comparison uses preparation-level *Itpkb* TPM during 22-hour ionomycin or vehicle exposure. It uses independent arm summaries because mouse sharing is undocumented. The human comparison fixes 1.5:1 E:T and 1.2 μM versus zero GNF362, conditional on qualified source values. [22-hour plan](IONOMYCIN_PLAN.md) · [Frozen 22-hour contract](S1.ionomycin_v1.json) · [Earlier plan](ANALYSIS_PLAN.md)

## Interpretation and open questions

The authors' partial lysis rescue shows a functional change while inhibitor is present. Recovery after inhibitor withdrawal and residual chromatin differences were outside this comparison. The [Schmid withdrawal study](../ungated_schmid_2026/README.md) addresses a separate exposure and recovery period. [Literature context](LITERATURE_CONTEXT.md)

## Figures and supporting documentation

![Six mouse Itpkb TPM measurements, with a mean bar for each treatment](../../analysis/research/runs/jo26_ionomycin_v1/itpkb.png)

[22-hour values](../../analysis/research/runs/jo26_ionomycin_v1/values.tsv) · [Script](scripts/ionomycin_tpm.py) · [22-hour receipt](../../analysis/research/runs/jo26_ionomycin_v1/receipt.json)

[Original Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4) · [Join audit table](../../analysis/research/runs/jo26_geo_join_v1/sample_join.tsv) · [Script](scripts/check_geo_join.py) · [Receipt](../../analysis/research/runs/jo26_geo_join_v1/receipt.json)
