# What can the eight Pestal questions resolve with published data?

> Historical proposal. The [executed comparisons](DIALOGUE_RESULTS.md) and [corrected sources](DIALOGUE_SOURCES.md) supersede the availability estimates below.

**Feasibility review · 24 December 2026 · Pe25-P01**

The numbering follows the eight discussion questions. The [existing results](RESULTS.md) and [lung readback](S3_LUNG.md) were visible before these proposals. The numbers below are archived estimates. No new analysis was run. This review leaves the current evidence grades unchanged.

**Start with Q1 and Q5 together.** The same genes can be followed across acquisition, forced transcription factor expression and removal from the cavity. **Then check Q6 at the library level.** This addresses an unexpected RNA result in cells recovered from the lung. Neither task requires treating the eight questions as eight separate projects.

## Q1 and Q5 · Which features of clearance track acquisition of cavity identity?

[Roberts et al.](https://doi.org/10.1016/j.immuni.2017.10.006) distinguish apoptotic-cell recognition from the inflammatory response to uptake (Figs. 2, 6–7). In the [corrected Roberts analysis](../gate3_2R_B1_roberts_2017/REFERENCE_AMENDMENT.md), *Timd4*, *Marco*, *Socs3*, *Dusp1* and *Ptpn6* fall in both culture comparisons. *Olr1* changes direction between experiments. *Tlr9* rises from very low ex vivo expression. The two comparisons must remain separate because the mouse and pool identities are unresolved.

[Pestal et al.](https://doi.org/10.1084/jem.20240379) Figs. 3–5 and Tables S1–S4 address acquisition and induction. For example, the archived *Timd4* difference is +2.79 for WT minus Klf2-deficient cells on day 7, +1.13 for KLF2 versus empty vector and −0.15 for GATA6 versus empty vector, all in mean log2(TPM + 1) units. No peak overlaps the declared gene body plus TSS ±2 kb feature. Distal regulation remains possible.

**New comparison available locally.** Make a gene-by-contrast table for those seven genes. Preserve both 60-hour culture-minus-ex-vivo comparisons, WT minus KO at input and day 7, the existing day-7 sensitivity omitting GSM8763472, and each overexpression arm versus its shared empty vector. Show baseline expression where available, discordant signs and unmeasured entries. Keep author statistics separate from descriptive estimates. Compare recognition receptors and inflammatory regulators separately. All seven symbols are present in the four input tables.

- [Roberts experiment 1](../../analysis/research/runs/roberts17_b1_withdrawal_exp1_r84_v1/withdrawal.tsv) and [experiment 2](../../analysis/research/runs/roberts17_b1_withdrawal_exp2_r84_v1/withdrawal.tsv) use the corrected release 84 reference.
- [Transfer](../../analysis/research/runs/pestal_transfer_v1/effects.tsv) has 2 WT and 2 KO libraries at input, 3 WT and 2 KO on day 7 despite the caption. Pairing is unresolved. [Overexpression and native overlaps](../../analysis/research/runs/pestal_regulatory_v1/effects.tsv) use two RNA libraries per arm and separate native-cell binding data. Libraries are the observed units. Genes are features.

**What would change?** If receptor expression tracks cavity acquisition while inflammatory regulators diverge, the data would favor separating the two programs in follow-up work. Concordance across both groups would support coordinated expression. Culture changes many inputs besides KLF2. Neither pattern measures engulfment after selective KLF2 loss in already mature cells (Q1).

For Q5, retain *Gata6*, *Rara*, *Rarb*, *Rarg* and *Rxra* as context. *Rarg* and *Rxra* pass the response thresholds used in the archived analysis with KLF2 alone, while *Rarb* passes with both factors. Threshold crossing does not test the difference between factors. The ATRA addition in Fig. 5F leaves basal retinoid signaling unresolved. Initial GATA6 induction under conditions with and without receptor signaling would be needed to distinguish initiation from reinforcement.

## Q6 · Why does Klf2 RNA rise in the remaining alveolar macrophages?

The [archived lung table](../../analysis/research/runs/pestal_lung_v1/effects.tsv) reports *Klf2* WT minus Klf4 KO of −1.89 in mean log2(TPM + 1). Table S5 reports a log2 fold change of −1.76 in the same direction (adjusted P = 1.76 × 10⁻⁵). These estimates reuse the same four sorted LysM libraries. [Five AM markers](../../analysis/research/runs/pestal_lung_v1/markers.tsv) are lower in both KO libraries than either WT. Fig. 6 shows that several sorting markers also change.

**First decision.** Restore the four [GSE288281](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288281) Kallisto H5 files and the release 90 map against the original contract. Display *Klf2* in GSM8763481 and GSM8763483 (WT) and GSM8763482 and GSM8763484 (KO) beside the existing AM markers. The archived effect table lacks individual *Klf2* values. If one library drives the contrast, lower the priority of the compensation hypothesis. A consistent increase would justify asking about composition. Four libraries cannot establish a within-group relationship.

**Second decision.** Independently define directional markers of monocyte-derived versus tissue-resident AMs, excluding *Klf2* and sorting markers. Compare their directions with the Pestal contrast. [Misharin et al.](https://pubmed.ncbi.nlm.nih.gov/28694385/) tracked persistence after injury. [GSE82158](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE82158) lists SH_B_MoAM and SH_B_TRAM libraries GSM2185112–5119. Verify origin, time, pairing and detectable separation in that reference first. Late convergence could leave the reference uninformative. Early Siglec-F sorting also overlaps the Pestal phenotype.

Concordance would keep a shift in recovered cell types plausible. Discordance would leave other composition changes possible. Neither result identifies ancestry or proves KLF2 compensates for KLF4. Functional compensation would require evidence that changing KLF2 alters the KLF4-deficient phenotype.

## Q4 and Q7 · Extensions requiring external source qualification

**Q4 · PU.1 and KLF2 occupancy.** [Gosselin et al.](https://pubmed.ncbi.nlm.nih.gov/25480297/) Fig. 4C and Pestal Fig. 4B motivate a comparison of genomic positions beyond motif enrichment. The existing Pestal result is an overlap with gene features. [GSE288282](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288282) lists three anti-GFP and three IgG libraries. Verify ex vivo LPM PU.1 and input candidates GSM1533894–95 in [GSE62826](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE62826). Exclude the seven-day culture GSM1533966 from the primary comparison.

Compare KLF2 peak overlap with PU.1 against callable intervals matched for length, GC, mappability, distance to the TSS and accessibility where measurable. Check genome builds against GRCm39, reciprocal mapping losses, input controls and replicate support. Intervals are features. Enrichment beyond accessible chromatin would prioritize shared regulatory regions. Loss of enrichment after matching would weaken specificity. Cross-study overlap cannot show simultaneous binding or whether PU.1 primed a site before KLF2 arrived.

**Q7 · C/EBPβ activity versus transcript abundance.** The archived *Cebpb* WT-minus-KO differences are +1.25 after cavity transfer and −0.01 in lung. Lung Table S5 reports +0.19 with adjusted P = 0.88. These are different tissues and perturbations. These contrasts do not test an interaction. [Dörr et al.](https://doi.org/10.1126/sciimmunol.abj0140) provide an independent C/EBPβ perturbation. Check adult RNA modality, batch, biological units and CD11b strata in [GSE173970](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173970), starting with GSM5283638–44. Keep fetal samples separate.

Define up and down responses using adult Cebpb KO CD11b-low versus WT, then examine agreement with Klf4 KO versus WT over jointly measured genes. Keep CD11b-high separate and check whether agreement survives removing general AM identity markers. A residual match would motivate a shared downstream response. A match confined to identity genes would favor broader loss of maturation. Neither resolves factor order, protein activity or a specific Pparg isoform.

## Q2, Q3 and Q8 · Where the existing measurements stop

| Question | Evidence and the remaining decision |
| --- | --- |
| Q2 · Alternative cavity routes | [Existing marker comparison](../../analysis/research/runs/pestal_route_v1/route_markers.tsv) and [scope](S4_DESIGN.md) show that *Lyve1* alone cannot assign a route. [Han et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13551560/) Figs. 1 and 3 use joint phenotypes and lineage evidence. The three naive mouse lavage samples in [GSE225665](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE225665) could describe reference coexpression per sample. Han reused the parent series. These cells cannot reveal the origins of Gata6-deficient survivors or the fate of Klf2-deficient cells. Keep those populations separate. |
| Q3 · Competition, redistribution or survival | [Okabe and Medzhitov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4137874/) Fig. 5H shows opposite donor representation in lavage and omentum. [Gautier et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4113942/) Fig. 1 supports a survival explanation. Pestal Fig. 2A measures competition at a different time. A five-week result and an 8–12-week result in different studies cannot form a time course. Matched donor counts in both compartments per recipient and a survival readout would help separate these explanations. |
| Q8 · Which niche signal comes first? | Pestal Fig. 3 compares input with day 7. The contrast cannot order mechanical or metabolic signals, MEF2 activity, KLF2 induction and retinoid responsiveness. Early observations that vary the proposed signals independently would be informative. Another day-7 enrichment score would leave the order unresolved. |

Three additional reading questions share those limits. The transfer table can describe *Ciita*, *Cd226* and MHC-II transcripts alongside identity markers, without showing antigen presentation or active repression. The lung analysis conditions on recovery through a changing gate. Gate-independent counts and deletion status in individual residual cells would be needed to address abundance and recombination escape separately.

## Scope and sources

This review extends the [literature context](LITERATURE_CONTEXT.md) and [analysis plan](ANALYSIS_PLAN.md). The five supplied author tables S1–S5 matched their recorded hashes. The checks covered archived TSV receipts, source metadata and article evidence. External series listed as candidates have yet to be qualified for the proposed comparisons. Some direct GEO pages presented browser checks. Indexed sample descriptions are leads only. All proposed numerical work is exploratory after outcome exposure and needs a new scoped contract, preflight and runner. Preserve existing receipts and unfavorable results.

Targeted web and GEO searches on 24 December 2026 covered the following queries, alongside the article and accession lookups linked above. Published articles and repository readbacks supply the premises. The searches do not establish novelty.

- `Dörr C/EBPβ Pparg isoform 2 GEO GSE macrophages alveolar Cebpb knockout RNA-seq data`
- `Han peritoneal macrophages large 2026 LYVE1 Gata6 Zeb2TM flowrepository data accession Fig 1 LCM single cell GEO GSE`
- `Gosselin PU.1 large peritoneal macrophages ChIP seq GEO LPM PU.1 GSM GSE 2014`
- `site:ncbi.nlm.nih.gov/geo GSE288281 Pestal AM Klf2 Klf4 GSE288282`
- `lung monocyte derived alveolar macrophages lineage tracing resident macrophages RNA seq naive mouse GEO Misharin macrophage origin GSE fate mapped mouse original`
- `2025 2026 peritoneal macrophages KLF2 Gata6 Klf4 KLF2 deficient alveolar macrophages compensation KLF4 Klf2 PU.1`
- `"GSM1533894" PU.1 LPM ex vivo ChIP-seq "GSE" control mm9 untreated Gosselin`
- `"GSE225665" peritoneal lavage mPL GSE225668 mice macrophage scRNA GEO`
- `"GSE173970" CD11b high low RNA-seq adult Cebpb ATAC AM counts BED GEO GSM5283642`
- `"GSE82158" "shielded" donor recipient Siglec F sorted lineage 10 months relative GEO AM naive`
- `site:ncbi.nlm.nih.gov/geo "peritoneal" KLF2 macrophage knockout mice Gata6 scRNA-seq Klf2 alveolar macrophages conditional Klf4 mouse Klf4 AM`
- `site:ncbi.nlm.nih.gov/geo peritoneal macrophages retinoic acid RAR blockade Gata6 peritoneal BMDM Klf2 RA GSE`
