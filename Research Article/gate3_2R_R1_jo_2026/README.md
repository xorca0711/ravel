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

The governed mouse source audit verified nine unique columns and found six treatment-label disagreements between the GEO titles and the columns explicitly assigned by the deposit. A check through the series matrix reproduced every disputed join. The human lysis source is a rendered figure plus legend. The original numeric donor values remain unqualified, and the mouse treatment allocation remains unresolved. [Results](RESULTS.md) · [Source review](SOURCE_REVIEW.md)

## Data and methods

The human comparison fixes 1.5:1 E:T and 1.2 μM versus zero GNF362. Four-arm estimates require verified donor-level numeric lysis. The mouse fallback fixes *Itpkb* TPM in WT splenic NK preparations at 48 hours. Contrasts depend on a reconciled GSM-to-column key. [Analysis plan](ANALYSIS_PLAN.md) · [Frozen qualification contract](S0.qualification_v1.json)

## Interpretation and open questions

The authors' partial lysis rescue shows a functional change while inhibitor is present. Recovery after inhibitor withdrawal and residual chromatin differences were outside this comparison. The [Schmid withdrawal study](../ungated_schmid_2026/README.md) addresses a separate exposure and recovery period. [Literature context](LITERATURE_CONTEXT.md)

## Figures and supporting documentation

[Original Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4) · [Join audit table](../../analysis/research/runs/jo26_geo_join_v1/sample_join.tsv) · [Script](scripts/check_geo_join.py) · [Receipt](../../analysis/research/runs/jo26_geo_join_v1/receipt.json)
