# Jo, Karampatzakis et al. (2026) — ITPKB and reversibility of NK-cell desensitization

**Gate 3 · second round · R1** · [bioRxiv v1](https://doi.org/10.64898/2026.07.12.738073) · [Current analysis phases](ANALYSIS_PHASES.md) · [Original analysis plan](ANALYSIS_PLAN.md)

[Figure gallery · Jo and companion NK studies](FIGURES.md)

## Published findings

```text
Prolonged calcium elevation with ionomycin → higher Itpkb expression in mouse NK cells
  └─ Proposed feedback: ITPKB converts IP₃ to IP₄, limiting the next activating response
       ├─ NK-92 cells: ITPKB knockdown preserved the calcium response to NKp30
       ├─ NK-92 cells: ITPKB inhibition restored much of the inducible NFAT reporter response
       └─ Primary human NK cells: inhibition restored degranulation more fully than target killing
```

**How prior stimulation feeds back on calcium signaling.** IP₃ opens IP₃ receptors on the endoplasmic reticulum, releasing calcium that supports NFAT activation. ITPKB phosphorylates IP₃ to IP₄. The authors propose that sustained calcium signaling induces ITPKB, which increases IP₄ production and limits IP₃ available for the next receptor-triggered response. The induction depended on stimulation context. The authors report higher mouse *Itpkb* after ionomycin and in models with deficient inhibitory input, while prolonged activating-antibody stimulation did not produce the same induction. The intracellular IP₃ and IP₄ pool changes are inferred from the enzymatic reaction and interventions. [Fig. 2A and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F2)

**What the signaling interventions showed.** In desensitized human NK-92 cells, adding cell-permeable IP₄ largely reversed the degranulation gain from ITPKB knockdown. The calcium-signaling inhibitor 2-APB, used to probe IP₃-receptor dependence, abolished that gain. Knockdown preserved the NKp30-triggered calcium transient. GNF362, an ITPKB inhibitor, restored much of the stimulation-induced NFAT reporter change. The desensitized cells had elevated baseline reporter activity. Knockdown did not significantly restore ERK phosphorylation, and the authors found no significant AKT phosphorylation difference in this comparison. [Fig. 5A–D and supplementary Fig. S5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F5)

**What recovered in primary cells.** In expanded primary human NK cells, GNF362 brought degranulation near vehicle-control responses during treatment, while Raji-cell killing recovered only partly. The authors raise the possibility of a more persistent state. Measuring NFAT reporter activity during stimulation and measuring methylation or ATAC accessibility after withdrawal address different parts of that question. [Fig. 4A–D and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4)

## Ravel analyses and results

Mean *Itpkb* was 119.237 TPM in the vehicle preparations (86.16, 146.44, 125.11) and 189.030 TPM in the ionomycin preparations (156.90, 212.09, 198.10), a difference of +69.793 TPM during the 22-hour mouse experiment. This reproduces the direction in one part of the authors’ Fig. 2A. Each point represents a deposited preparation. Matching animals across the arms is undocumented. [Preparation-level results](IONOMYCIN_RESULTS.md) · [Relation to withdrawal](ANALYSIS_PHASES.md) · [Original RNA matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE336nnn/GSE336796/suppl/GSE336796_vehicle_vs_iono_TPM.csv.gz)

All nine submitted antibody-arm FASTQ filenames agree with their explicitly assigned TPM columns. The GEO title assigns a different treatment to six of them. Each title-defined treatment group contains one file labelled as each of the three conditions. This ordering pattern calls for a sample sheet linking the physical treatments to the libraries. Titles, columns and original filenames agree for all six libraries in the separate vehicle/ionomycin experiment. [Accession and filename table](../../analysis/research/runs/jo26_public_source_labels_v1/sample_keys.tsv) · [Audit receipt](../../analysis/research/runs/jo26_public_source_labels_v1/receipt.json) [Source map](EVIDENCE.md)

## Data and methods

The human comparison requires numeric Raji-cell lysis measurements at a common drug concentration and target ratio. A sequencing manifest linking treatment assignments to libraries 28–36 would distinguish the conflicting annotations in the mouse receptor comparison. [Comparisons and units](ANALYSIS_PLAN.md)

## Interpretation and open questions

The companion ATAC analysis found more insertions around all six *PDCD1* CpGs in both donors after 12 hours of NKG2C stimulation in IL-15 alone. Adding IL-12 and IL-18 changed that pattern. The local sequence scan maps candidate NFAT and AP-1 recognition sites. Whether ITPKB controls accessibility there, or whether it lasts after withdrawal, remains open. [Donor-level ATAC and motif results](../ungated_merino_2019/ATAC_RESULTS.md) · [Figure gallery](FIGURES.md)

The unresolved biological question is what remains of prior stimulation once the environment changes again. Merino measured human NK-cell DNA methylation during receptor stimulation. Schmid followed TGF-β withdrawal and later challenge. Neither study measured which NK cultures recover target killing during ITPKB inhibition. The existing tumor study addresses a separate influence of the surrounding immune niche. [Merino](../ungated_merino_2019/README.md) · [Schmid](../ungated_schmid_2026/README.md) · [Zhang](../gate3_11_zhang_2026_nk/INTERPRETATION_AND_ACCESS_V1.md)

Two public datasets narrow the next comparisons. Schlums shares 18 measured CpGs with Merino. The sorted-subset and day-7 culture contrasts agree at all six *PDCD1* sites and two of four *TIGIT* sites. [Measured subset comparison](../ungated_merino_2019/SCHLUMS_COMPARISON.md) Myers provides paired human RNA counts to ask whether *ITPKB* also changes under prolonged receptor stimulation. [Literature and matched public data](LITERATURE_CONTEXT.md)

## Figures and supporting documentation

The Ravel reproduction covers the six concordantly labelled mouse preparations in the 22-hour ionomycin comparison for *Itpkb*. The human lysis and 48-hour mouse receptor estimates still require their respective source records. [Current analysis phases](ANALYSIS_PHASES.md) · [Published Fig. 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F2) · [Evidence](EVIDENCE.md)

[Mouse *Itpkb* figure](../../analysis/research/runs/jo26_ionomycin_v1/itpkb.png) · [22-hour values](../../analysis/research/runs/jo26_ionomycin_v1/values.tsv) · [Script](scripts/ionomycin_tpm.py) · [22-hour receipt](../../analysis/research/runs/jo26_ionomycin_v1/receipt.json)

**Gallery preview.** In the companion Rückert dataset, each column shows one human donor’s NK-cell accessibility after 12 hours with control or activating peptide in IL-15. [Open the full figure gallery](FIGURES.md)

[![Donor-resolved ATAC profiles at PDCD1, LAG3 and TIGIT in 150-bp bins](../../analysis/research/runs/merino19_ruckert_gallery_v2/donor_tracks.png)](FIGURES.md)

[Original Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/#F4) · [Join audit table](../../analysis/research/runs/jo26_geo_join_v1/sample_join.tsv) · [Script](scripts/check_geo_join.py) · [Receipt](../../analysis/research/runs/jo26_geo_join_v1/receipt.json)
