# Pestal et al. (2025) — KLF family members control expression of genes required for tissue macrophage identities

**How does a tissue give a macrophage its identity, and which functions still depend on the same regulators once the cell has matured?** [Pestal et al.](https://doi.org/10.1084/jem.20240379) found that KLF2 is required for large cavity macrophage (LCM) development and KLF4 for alveolar macrophage (AM) development. A missing population, a change in the cells recovered and a change within surviving cells can all affect the observed phenotype.

Eight questions guided four exploratory comparisons. The clearest new distinction was between **shared traits and a shared mechanism**. KLF2 and PU.1 peaks overlap more often than matched windows, yet neither mapped *Gata6* interval shows that overlap. Two lung perturbations reduce several of the same AM markers while much of their RNA response differs.

[Follow-up datasets and study designs](DIALOGUE_EXTENSIONS.md) · [Results and complete tables](DIALOGUE_RESULTS.md) · [Figure gallery](FIGURES.md) · [Sources and corrections](DIALOGUE_SOURCES.md) · [Original study analysis](RESULTS.md)

| Question | What changed after reading the evidence? |
| --- | --- |
| [1 · Clearance](#q1--clearance-after-maturation) | Some receptors and one inflammatory regulator track several contrasts. Others diverge. |
| [2 · Developmental routes](#q2--which-cavity-route) | The two residual populations need separate fate tests. |
| [3 · Competition](#q3--competition-or-redistribution) | Lavage recovery also depends on where cells reside. |
| [4 · PU.1](#q4--where-could-pu1-and-klf2-cooperate) | The excess overlap is larger away from transcription start sites and varies by locus. |
| [5 · Retinoids](#q5--initiation-or-reinforcement) | Receptor expression suggests a possible reinforcement step. The initiating signal is unresolved. |
| [6 · Compensation](#q6--can-klf2-substitute-for-klf4) | Higher *Klf2* is visible in both knockout libraries despite loss of AM markers. |
| [7 · Regulatory order](#q7--one-lung-pathway-or-partial-convergence) | A few traits converge even though genome-wide rank agreement is near zero. |
| [8 · Signal timing](#q8--which-niche-signal-comes-first) | A day-seven endpoint cannot order the signals. |

The figures show measured RNA or genomic positions. **Dashed arrows in the diagrams are proposed relationships.** The comparisons reuse published samples and previously viewed outcomes. The questions below distinguish what an observation supports from what would decide between models.

## Q1 · Clearance after maturation

**Original question.** Does KLF2 still support the engulfment of dying cells once an LCM has matured, or does impaired clearance arise because fewer cells acquire LCM identity?

[Roberts et al. (2017), Figs. 2 and 6–7](https://doi.org/10.1016/j.immuni.2017.10.006) distinguish uptake from the response to engulfed material. Phase 1 followed seven genes across two 60-hour culture comparisons, the Pestal transfer and two overexpression arms. *Timd4*, *Marco* and *Socs3* decreased after removal from the cavity, favored wild type (WT) after transfer and increased with KLF2 overexpression. *Dusp1* fell sharply in culture but had a small opposite difference after transfer. *Olr1* changed direction between culture experiments.

![Figure 1. Clearance and retinoid gene expression across culture, transfer and overexpression](../../analysis/research/runs/pestal_dialogue_phase1_v1/clearance.png)

**Model 1 · Partial separation of identity and clearance.** *Timd4* and *Marco* responded more strongly in the KLF2 arm than in the GATA6 arm. Each was compared with the same vector control. Those contrasts cannot establish GATA6 independence. Other maturation regulators could mediate both effects.

```mermaid
flowchart LR
  K((KLF2)) -.-> G((GATA6))
  G -.-> M([LCM maturation])
  M -.-> R([TIM-4 and MARCO])
  K -. possible additional route .-> R
  R -.-> U([Apoptotic cell uptake])
```

[Rosas et al. (2014), Fig. 1B–C and accompanying text](https://doi.org/10.1126/science.1251414) already reported relatively preserved TIM-4 on residual F4/80-low cells after myeloid Gata6 deletion despite reduced cell numbers. That separates abundance from marker retention. It leaves uptake per cell unmeasured in this comparison.

**Revised question.** If KLF2 is lost after maturation, do receptor expression and uptake per surviving LCM fall while the rest of its identity persists? A separate readout of inflammatory responses to engulfed material would reveal whether those functions can diverge. [Contrasts and WT omission](../../analysis/research/runs/pestal_dialogue_phase1_v1/contrasts.tsv)

## Q2 · Which cavity route?

**Original question.** Do both LCM differentiation routes require KLF2? Could the LCM-like cells remaining after GATA6 loss and the transitional cells accumulating after KLF2 loss reflect different use of a GATA6-independent route?

[Han et al. (2026), Figs. 1, 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13551560/) distinguish routes with joint markers, location and fate evidence. In the [earlier transfer comparison](../../analysis/research/runs/pestal_route_v1/route_markers.tsv), *Nt5e* (CD73) and *Timd4* favored WT at day 7, while *Lyve1* was abundant and variable in both groups. The transfer used Klf2-deficient cells. It cannot assign an origin to the Gata6-deficient survivors in Fig. 1.

**Revised question.** Do Gata6-deficient survivors have a stable ICAM2⁺ CD73⁻ LYVE1⁺ phenotype? Separately, do Klf2-deficient cells reach that state and persist at a mesothelial surface, or remain transient in the fluid? Even joint marker expression is insufficient to establish ancestry. [Route definitions and limits](S4_DESIGN.md)

## Q3 · Competition or redistribution?

**Original question.** Why can cells lacking GATA6 retain LCM features in intact mice yet contribute so poorly when competing with WT marrow?

The [cavity readback](S0_CAVITY.md) distinguishes phenotype from competitive donor contribution. [Okabe and Medzhitov (2014), Fig. 5H](https://pmc.ncbi.nlm.nih.gov/articles/PMC4137874/) observed opposite representation in lavage and omentum. [Gautier et al. (2014), Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4113942/) support a survival contribution. Their observations and Pestal Fig. 2 come from different experiments. They cannot be joined into a time course.

**Revised question.** Within the same recipient, is an apparent loss from lavage accompanied by enrichment in the omentum or by reduced total donor recovery? Counts across both sites and a measure of survival would distinguish redistribution from a competitive deficit more directly.

## Q4 · Where could PU.1 and KLF2 cooperate?

**Original question.** [Gosselin et al. (2014), Fig. 4C](https://pubmed.ncbi.nlm.nih.gov/25480297/) found KLF motifs at PU.1 sites. Pestal Fig. 4B found ETS motifs at KLF2 sites. Does PU.1 prepare these regions for KLF2, or does KLF2 help maintain PU.1 occupancy?

Phase 3 moved from sequence motifs to **occupied genomic positions**. Of 5,018 matched pairs, 28.3% of KLF2-centered windows intersected a PU.1 peak versus 22.7% of controls. The difference was 10.5 percentage points at least 2 kb from a transcription start site (TSS) and 2.9 points closer to a TSS. Requiring both windows to fit inside a marked domain left the distal difference at 9.1 points.

![Figure 3. Matched PU.1 overlap by distance and chromatin marks](../../analysis/research/runs/pestal_dialogue_phase3_v1/occupancy.png)

**Model 2 · Cooperation could depend on the locus.** Neither of the two mapped *Gata6* intervals intersected a PU.1 call. Four of nine *Rara* intervals did. The *Rarb* peak failed genome conversion, so its overlap is unknown. Different cells supplied the two binding assays. Histone marks only approximate accessibility.

![Figure 4. Full intervals versus central windows at individual LCM loci](../../analysis/research/runs/pestal_dialogue_verify_v2/loci.png)

```mermaid
flowchart LR
  P((PU.1)) -. priming? .-> K((KLF2))
  K -. maintenance? .-> P
  P -.-> D([Shared distal elements])
  K -.-> D
  K -. other partners? .-> G([Gata6 regulatory sites])
```

An important precedent is [Jarjour et al. (2019), Fig. 8](https://doi.org/10.1038/s41590-019-0382-5). They compared BHLHE40 binding with the same public PU.1 source used here. The additional factor could clarify the *Bhlhe40* locus, but the PU.1 evidence is shared.

**Revised question.** At sites with comparable accessibility, does PU.1 occupancy precede KLF2, persist without it, or fall preferentially at shared distal elements? A missing PU.1 call near *Gata6* leaves open other sites and assay sensitivity. [Paired windows](../../analysis/research/runs/pestal_dialogue_phase3_v1/pairs.tsv) · [Locus audit](../../analysis/research/runs/pestal_dialogue_detail_v1/loci.tsv)

## Q5 · Initiation or reinforcement?

**Original question.** Could KLF2 initiate *Gata6* expression and then reinforce it through retinoic acid (RA) receptor expression? How much basal RA signaling would initiation require?

In [Figure 1 above](../../analysis/research/runs/pestal_dialogue_phase1_v1/clearance.png), KLF2 versus vector increased *Rarg* and *Rxra* by 1.48 and 1.23 mean log₂(TPM + 1) units. *Rarb* increased in both overexpression arms. Figure 4 shows uneven PU.1 overlap across these loci. Pestal Fig. 5F added all-trans RA to KLF2-expressing cells. Enhancement after addition does not resolve basal dependence.

[Buechler et al. (2019), Fig. 5A–C](https://doi.org/10.1016/j.immuni.2019.05.010) showed that blocking RAR signaling reduced GATA6 in a stromal coculture of established LCMs. The unresolved step is the first response in an incoming precursor.

**Model · Two possible inputs to GATA6.** KLF2 may act at *Gata6* and also increase responsiveness to RA through receptor expression. Alternatively, basal receptor activity may be required from the outset. **Would the earliest endogenous *Gata6* response survive loss of RA signaling while the later increase disappears?** Endogenous transcription must be distinguished from an introduced expression construct. [Regulatory evidence](RESULTS.md)

## Q6 · Can KLF2 substitute for KLF4?

**Original question.** Table S5 showed higher *Klf2* in the remaining Klf4-deficient AMs. Does that represent compensation, recruitment or selection?

Phase 2 recovered *Klf2* values of 43.7 and 51.4 TPM in controls versus 199.5 and 159.0 TPM after Klf4 loss. Both knockout libraries also had lower *Car4*, *Perp*, *Epcam*, *Cpne5* and *Fcgr2b* than either control. The overall rank correlation with a late monocyte-derived versus resident AM reference was −0.008 across 10,358 genes. [Misharin et al. (2017), Fig. 7](https://pubmed.ncbi.nlm.nih.gov/28694385/) observed convergence with prolonged residence, making this a weak test of recent recruitment.

![Figure 2. Per-library expression and the post-injury origin comparison](../../analysis/research/runs/pestal_dialogue_phase2_v2/lung.png)

**Model 3 · Partial compensation versus selective recovery.** A shared KLF program could remain active even as KLF4-dependent traits are lost. Alternatively, the recovered gate could contain a larger fraction of cells already high in *Klf2*. The abundance of *Klf4* RNA across a whole gene does not verify deletion in each cell.

```mermaid
flowchart LR
  L([KLF4 loss]) -. induction? .-> K((KLF2))
  K -.-> S([Selected AM traits retained])
  L -.-> F([Other AM traits lost])
  L -. altered recovery? .-> R([More Klf2-high cells sampled])
```

**Revised question.** Within AMs of matched origin and verified Klf4 deletion, does higher KLF2 preserve a specific function? Compensation predicts further impairment if KLF2 activity is lost in those cells. Neither bulk RNA nor the late reference supplies that comparison. [TPM values](../../analysis/research/runs/pestal_dialogue_phase2_v2/recovered.tsv) · [Gate limitations](S3_LUNG.md)

## Q7 · One lung pathway or partial convergence?

**Original question.** Pestal proposed that KLF4 might act upstream of C/EBPβ. If *Cebpb* RNA changes little in residual AMs, could the requirement be earlier, or could KLF4 cooperate with C/EBPβ without changing its transcript abundance?

Phase 4 compared Klf4 loss with two adult Cebpb-deficient populations from [Dörr et al. (2022), Fig. 2D](https://pubmed.ncbi.nlm.nih.gov/36112694/). Across **11,121 complete gene pairs**, Spearman ρ was −0.009 for CD11b-low and +0.018 for CD11b-high cells. Removing the 27 measured panel genes or restricting to detectable genes also gave little overall agreement.

![Figure 5. Genome-wide correspondence using corrected complete pairs](../../analysis/research/runs/pestal_dialogue_verify_v2/convergence.png)

*Car4*, *Cpne5* and *Perp* decreased in all three comparisons. *Klf2* and *Fcgr2b* moved in opposite directions across perturbations. *Pparg* was nearly unchanged after Klf4 loss and fell in both Cebpb strata. The comparison concerns total RNA. It cannot resolve the PPARγ2 isoform.

![Figure 6. Individual shared and divergent marker responses](../../analysis/research/runs/pestal_dialogue_detail_v1/markers.png)

**Model 4 · Parallel inputs to selected traits.** The weak global match challenges a simple account in which most of the adult KLF4 response passes through C/EBPβ. Selection, timing and different models can also weaken agreement. An early hierarchy remains possible.

```mermaid
flowchart LR
  K((KLF4)) -. early requirement? .-> C((C/EBPβ))
  K -.-> A([Car4, Cpne5, Perp])
  C -.-> A
  C -.-> P([PPARγ2-associated program])
```

**Revised question.** Are shared AM genes regulated at the same elements by both factors, or do distinct developmental programs converge on these traits? Comparing earlier precursors with adult survivors could separate a transient upstream requirement from persistent cooperation. [Complete comparisons](../../analysis/research/runs/pestal_dialogue_verify_v2/concordance.tsv)

## Q8 · Which niche signal comes first?

**Original question.** Could mechanical or metabolic cues induce KLF2 through MEF2 before RA responsiveness develops? Would reversing the order of signals change the outcome?

Pestal Fig. 3 and the [transfer libraries](../../analysis/research/runs/pestal_transfer_v1/markers.tsv) bracket input and day 7. The larger separation after transfer establishes context dependence. [Buechler et al. (2019)](https://doi.org/10.1016/j.immuni.2019.05.010) provide a stromal source of RA. Neither observation puts flow, metabolism, MEF2 activity and KLF2 in temporal order.

**Revised question.** Does an early change in KLF2 precede the receptor response in the same precursor population, and does changing signal order change the final phenotype at comparable exposure? A time series can establish sequence. Testing order dependence also requires differing exposure histories.

## Which tests are feasible with public data?

| Model | Next comparison | What the comparison could change |
| --- | --- | --- |
| Q4 · Locus-specific cooperation | [Resting ATAC in GSE116107](DIALOGUE_EXTENSIONS.md#a-accessibility-and-occupancy) | If matching accessibility attenuates the distal overlap, shared open chromatin becomes a stronger explanation. |
| Q6 · Compensation or selection | [Early and recovery AMs in GSE134397](DIALOGUE_EXTENSIONS.md#b-origin-and-recovery-time) | An early-only match would make the age of the origin reference consequential. Differential sorting gates still limit interpretation. |
| Q1 and Q5 · Clearance and RA | [Gata6 loss and stromal perturbations](DIALOGUE_EXTENSIONS.md#c-clearance-and-retinoid-dependence) | Compare receptor retention and the inflammatory response genes under different forms of niche disruption. |
| Q7 · Development versus adult cooperation | [E18 RNA and adult C/EBPβ binding](DIALOGUE_EXTENSIONS.md#d-developmental-stage-and-binding) | Determine which genes already respond in precursors and which have adult occupancy evidence. |

These are proposals from the 26 December 2026 review. [Q2, Q3 and Q8 require distinct measurements](DIALOGUE_EXTENSIONS.md#e-remaining-limits-for-q2-q3-and-q8). No new cohort-level results are implied.

## Related questions from the longer reading list

The eight sections above follow the shorter discussion order. The longer list mapped to Q1, Q2 + Q4, Q5, Q6, Q7, Q8, Q11 and Q12 in that order. Three additional questions affect how the four analyses should be read.

| Original number | What the archived observations change | What would distinguish the explanations? |
| --- | --- | --- |
| 3 · Active repression or incomplete maturation? | In the [day-seven transfer table](../../analysis/research/runs/pestal_transfer_v1/effects.tsv), *Ciita*, *Cd226* and *H2-Ab1* are higher after Klf2 loss. This could reflect a larger fraction of cells retaining a small cavity macrophage program. | Does the difference persist within the same maturation state? Cell-level expression could address mixture. Antigen presentation and T-cell costimulation require functional evidence. |
| 9 · Fewer AMs or less recognizable AMs? | [Fig. 6 readback](S3_LUNG.md) shows lower CD11c and Siglec-F and higher CD24 in remaining cells. Phase 2 describes cells that still entered the sort. | How many macrophages are recovered with a lineage label or an independent counting definition outside that gate? |
| 10 · Did residual AMs escape recombination? | [Whole-gene Klf4 TPM](../../analysis/research/runs/pestal_dialogue_phase2_v2/recovered.tsv) remains detectable in both KO libraries. That observation is compatible with several transcript and cell mixtures. | Is the targeted allele deleted in the individual cells retaining AM features? Bulk Kallisto estimates cannot answer this. |

## Evidence and history

- [Original transfer count figure](../../analysis/research/runs/pestal_gallery_counts_v1/cavity_markers.png) · [Pestal RNA series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288281) · [Native KLF2 binding](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288282)
- [Study design and earlier results](RESULTS.md) · [Cavity phenotypes](S0_CAVITY.md) · [Lung competition and sorting](S3_LUNG.md) · [Original evidence](EVIDENCE.md)
- [Literature context](LITERATURE_CONTEXT.md) · [Eight-question feasibility review](DIALOGUE_FEASIBILITY.md) · [Analysis plan](ANALYSIS_PLAN.md)
- [Four exploratory comparisons](DIALOGUE_RESULTS.md) · [Methods and correction history](DIALOGUE_SOURCES.md) · [Numerical verification](../../analysis/research/runs/pestal_dialogue_verify_v2/verification.tsv)
- The corrected origin comparison uses Ensembl identifiers. The final C/EBPβ comparison excludes *Dpp3* and *Klhl17*, whose Pestal estimates were missing. All measurements retain their original units and interpretation limits. No claim grade changed.
