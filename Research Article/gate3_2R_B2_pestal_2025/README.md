# Pestal et al. (2025) — KLF family members control expression of genes required for tissue macrophage identities

**How does a tissue give a macrophage its identity, and which functions still depend on the same regulators once the cell has matured?** [Pestal et al.](https://doi.org/10.1084/jem.20240379) found that KLF2 is required for large cavity macrophage (LCM) development and KLF4 for alveolar macrophage (AM) development. A missing population, a change in the cells recovered and a change within surviving cells can all affect the observed phenotype.

Eight reading questions guided eight exploratory analyses. **The same apparent loss of identity can hide different responses.** In cavity macrophages, *Marco* rose after Gata6 loss but fell under retinoic acid receptor blockade relative to stromal coculture. In the lung, three genes reduced in adult Klf4-deficient AMs were already lower in embryonic Cebpb-deficient precursors. They differ in the evidence for nearby C/EBPβ binding.

[Phases 5–8 and checks](EXTENSION_RESULTS.md) · [Phases 1–4](DIALOGUE_RESULTS.md) · [Twelve figures](FIGURES.md) · [Literature and sample selection](DIALOGUE_EXTENSIONS.md) · [Original study analysis](RESULTS.md)

| Question | What changed after reading the evidence? |
| --- | --- |
| [1 · Clearance](#q1--clearance-after-maturation) | *Marco* and *Timd4* diverge across Gata6 loss and culture. Both fall under receptor blockade. |
| [2 · Developmental routes](#q2--which-cavity-route) | The surviving populations still need separate fate tests. |
| [3 · Competition](#q3--competition-or-redistribution) | Expression in recovered cells cannot locate the missing donors. |
| [4 · PU.1](#q4--where-could-pu1-and-klf2-cooperate) | The distal overlap difference depends on which sites meet the accessibility criteria. |
| [5 · Retinoids](#q5--initiation-or-reinforcement) | Established cells respond to retinoids. The precursor arrays cannot resolve the onset of *Gata6* expression. |
| [6 · Compensation](#q6--can-klf2-substitute-for-klf4) | Donor origin predicts opposite *Klf2* directions in two early injury comparisons. |
| [7 · Regulatory order](#q7--one-lung-pathway-or-partial-convergence) | Three shared changes appear before birth under Cebpb loss. Adult binding support differs by gene. |
| [8 · Signal timing](#q8--which-niche-signal-comes-first) | Simultaneous cues show a response but leave their order unresolved. |

The figures show RNA, genomic positions and chromatin measurements. **Dashed arrows in the diagrams are proposed relationships.** The comparisons reuse published samples and previously viewed outcomes. The questions below distinguish what an observation supports from what would decide between models.

[Figure gallery](FIGURES.md) · [Ravel D · 18-page PDF](../../analysis/research/runs/pe25_standard_s6_v2/Pestal_gallery.pdf)

## Q1 · Clearance after maturation

**Original question.** Does KLF2 still support the engulfment of dying cells once an LCM has matured, or does impaired clearance arise because fewer cells acquire LCM identity?

[Roberts et al. (2017), Figs. 2 and 6–7](https://doi.org/10.1016/j.immuni.2017.10.006) distinguish uptake from the response to engulfed material. Phase 1 followed seven genes across two 60-hour culture comparisons, the Pestal transfer and two overexpression arms. *Timd4*, *Marco* and *Socs3* decreased after removal from the cavity, favored wild type (WT) after transfer and increased with KLF2 overexpression. *Dusp1* fell sharply in culture but had a small opposite difference after transfer. *Olr1* changed direction between culture experiments.

![Figure 1. Clearance and retinoid gene expression across culture, transfer and overexpression](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F01.png)

**Model 1 · Partial separation of identity and clearance.** *Timd4* and *Marco* responded more strongly in the KLF2 arm than in the GATA6 arm. Each was compared with the same vector control. Those contrasts cannot establish GATA6 independence. Other maturation regulators could mediate both effects.

```mermaid
flowchart LR
  K((KLF2)) -.-> G((GATA6))
  G -.-> M([LCM maturation])
  M -.-> R([TIM-4 and MARCO expression])
  K -. possible additional route .-> R
  N([Stromal retinoid signals]) -. maintenance? .-> R
  R -.-> U([Apoptotic cell uptake])
```

[Rosas et al. (2014), Fig. 1B–C and accompanying text](https://doi.org/10.1126/science.1251414) already reported relatively preserved TIM-4 on residual F4/80-low cells after myeloid Gata6 deletion despite reduced cell numbers. That separates abundance from marker retention. It leaves uptake per cell unmeasured in this comparison.

**What Phase 7 changed.** In [two myeloid Gata6-loss studies](../../analysis/research/runs/pestal_dialogue_phase7_v2/contrasts.tsv), *Icam2* fell in both and *Marco* rose in both. *Timd4* fell to different degrees. In established LCMs exposed to the RAR inhibitor BMS493, *Timd4* and *Marco* were both lower than in direct stromal coculture. Even the culture comparison differed from Phase 1. *Marco* rose in the Buechler culture arm while *Timd4* fell. This makes a single clearance gene signature a poor substitute for measuring uptake.

![Figure 10. Cavity gene responses across Gata6 loss, simultaneous cues and stromal maintenance](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F10.png)

**Revised question.** If a mature LCM loses KLF2, can it retain MARCO while losing TIM-4 and the ability to ingest dying cells? Measuring uptake and the inflammatory response separately in surviving cells would distinguish two functions that the RNA data leave open. [Culture and transfer](../../analysis/research/runs/pestal_dialogue_phase1_v1/contrasts.tsv) · [Stromal comparison](../../analysis/research/runs/pestal_dialogue_phase7_v2/stromal.tsv)

## Q2 · Which cavity route?

**Original question.** Do both LCM differentiation routes require KLF2? Could the LCM-like cells remaining after GATA6 loss and the transitional cells accumulating after KLF2 loss reflect different use of a GATA6-independent route?

[Han et al. (2026), Figs. 1, 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13551560/) distinguish routes with joint markers, location and fate evidence. In the [earlier transfer comparison](../../analysis/research/runs/pestal_route_v1/route_markers.tsv), *Nt5e* (CD73) and *Timd4* favored WT at day 7, while *Lyve1* was abundant and variable in both groups. The transfer used Klf2-deficient cells. It cannot assign an origin to the Gata6-deficient survivors in Fig. 1.

The Phase 7 arrays add expression profiles of Gata6-deficient survivors. They lack a joint measurement of route markers and fate in each cell.

**Revised question.** Do Gata6-deficient survivors have a stable ICAM2⁺ CD73⁻ LYVE1⁺ phenotype? Separately, do Klf2-deficient cells reach that state and persist at a mesothelial surface, or remain transient in the fluid? Even joint marker expression is insufficient to establish ancestry. [Route definitions and limits](S4_DESIGN.md)

## Q3 · Competition or redistribution?

**Original question.** Why can cells lacking GATA6 retain LCM features in intact mice yet contribute so poorly when competing with WT marrow?

The [cavity readback](S0_CAVITY.md) distinguishes phenotype from competitive donor contribution. [Okabe and Medzhitov (2014), Fig. 5H](https://pmc.ncbi.nlm.nih.gov/articles/PMC4137874/) observed opposite representation in lavage and omentum. [Gautier et al. (2014), Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4113942/) support a survival contribution. Their observations and Pestal Fig. 2 come from different experiments. They cannot be joined into a time course.

The Phase 7 *Marco* increase illustrates why the remaining cells can look distinctive even if many donors disappear from lavage. These profiles have no paired tissue counts.

**Revised question.** Within the same recipient, is an apparent loss from lavage accompanied by enrichment in the omentum or by reduced total donor recovery? Counts across both sites and a measure of survival would distinguish redistribution from a competitive deficit more directly.

## Q4 · Where could PU.1 and KLF2 cooperate?

**Original question.** [Gosselin et al. (2014), Fig. 4C](https://pubmed.ncbi.nlm.nih.gov/25480297/) found KLF motifs at PU.1 sites. Pestal Fig. 4B found ETS motifs at KLF2 sites. Does PU.1 prepare these regions for KLF2, or does KLF2 help maintain PU.1 occupancy?

Phase 3 moved from sequence motifs to **occupied genomic positions**. Of 5,018 matched pairs, 28.3% of KLF2-centered windows intersected a PU.1 peak versus 22.7% of controls. The difference was 2.9 percentage points within 2 kb of a transcription start site. At least 2 kb away, it was +10.49 points across 1,792 pairs. Requiring both windows to fit inside a marked domain gave a distal difference of 9.1 points.

In [Phase 5](EXTENSION_RESULTS.md#phase-5--how-much-pu1-overlap-survives-accessibility-matching), requiring positive ATAC signal on both sides in both Lavin tracks left 1,072 pairs (+4.29 points). Requiring signals within twofold in each track left 136 pairs (+2.94 points). These filters select different sites and leave too few closely matched pairs to distinguish a small excess from zero. Whether the difference persists at similar accessibility remains unresolved.

![Figure 3. Matched PU.1 overlap by distance and chromatin marks](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F03.png)

**Model 2 · Cooperation could depend on the locus.** Neither of the two mapped *Gata6* intervals intersected a PU.1 call. Four of nine *Rara* intervals did. The *Rarb* peak failed genome conversion, so its overlap is unknown. Different cells supplied the two binding assays. Histone marks only approximate accessibility.

![Figure 4. Full intervals versus central windows at individual LCM loci](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F04.png)

```mermaid
flowchart LR
  A([Accessible chromatin]) -.-> P((PU.1))
  A -.-> K((KLF2))
  P -. priming? .-> K
  K -. maintenance? .-> P
  P -.-> D([Shared distal elements])
  K -.-> D
  K -. other partners? .-> G([Gata6 regulatory sites])
```

**What Phase 5 changed.** The distal difference was +10.49 percentage points in the original 1,792 pairs. It shrank to +4.44 in 135 pairs with resting ATAC support in both Tang runs. Requiring similar peak counts left **35 pairs** and reversed the sign (16 versus 23 PU.1 hits).

![Figure 7. PU.1 overlap after matching resting ATAC peaks](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F07.png)

A second check used the same 200 bp windows in two Lavin ATAC tracks because those 35 pairs might be unusual. Within a twofold signal ratio, **136 distal pairs** remained and the difference was +2.94 points. With closer matching it was zero in 37 pairs. Only eight pairs passed the Tang and twofold Lavin filters. We cannot tell how much of the original difference reflects shared accessibility and how much reflects the selection of sites. The small reversal alone gives little reason to infer antagonism. [Peak counts](../../analysis/research/runs/pestal_dialogue_phase5_v1/retention.tsv) · [Track sensitivity](../../analysis/research/runs/pestal_dialogue_phase5b_v1/sensitivity.tsv)

![Figure 8. PU.1 overlap using exact-window ATAC signal](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F08.png)

At *Bhlhe40* and two *Rara* intervals, the KLF2 regions also intersect both PU.1 and naive BHLHE40 peaks. [Jarjour et al. (2019), Fig. 8](https://doi.org/10.1038/s41590-019-0382-5) already studied BHLHE40 with this PU.1 source. These [candidate intervals](../../analysis/research/runs/pestal_dialogue_phase5_v1/locus_context.tsv) bring a third factor into the question. Separate experiments cannot establish simultaneous binding.

**Revised question.** At the *Rara* and *Bhlhe40* intervals, does PU.1 occupancy change after KLF2 loss while accessibility is still comparable? If accessibility changes first, conditioning on it could hide part of the response.

## Q5 · Initiation or reinforcement?

**Original question.** Could KLF2 initiate *Gata6* expression and then reinforce it through retinoic acid (RA) receptor expression? How much basal RA signaling would initiation require?

In [Figure 1 above](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F01.png), KLF2 versus vector increased *Rarg* and *Rxra* by 1.48 and 1.23 mean log₂(TPM + 1) units. *Rarb* increased in both overexpression arms. Figure 4 shows uneven PU.1 overlap across these loci. Pestal Fig. 5F added all-trans RA to KLF2-expressing cells. Enhancement after addition does not resolve basal dependence.

[Buechler et al. (2019), Fig. 5A–C](https://doi.org/10.1016/j.immuni.2019.05.010) showed that blocking RAR signaling reduced GATA6 in a stromal coculture of established LCMs. The unresolved step is the first response in an incoming precursor.

**What Phase 7 changed.** In established LCMs *Gata6* and *Rarb* rose with ATRA and with stromal coculture. Both fell under BMS493 relative to coculture. In the 24-hour precursor comparison, neither *Gata6* probe reached the detection criterion in any of the eight arrays. The apparent zero in [Figure 10](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F10.png) tells us little about initiation. [Probe signals](../../analysis/research/runs/pestal_dialogue_phase7_v2/probes.tsv)

**Model · Two possible inputs to GATA6.** KLF2 may act at *Gata6* and also increase responsiveness to RA through receptor expression. Alternatively, basal receptor activity may be required from the outset. **Would the earliest endogenous *Gata6* response survive loss of RA signaling while the later increase disappears?** Endogenous transcription must be distinguished from an introduced expression construct. [Regulatory evidence](RESULTS.md)

## Q6 · Can KLF2 substitute for KLF4?

**Original question.** Table S5 showed higher *Klf2* in the remaining Klf4-deficient AMs. Does that represent compensation, recruitment or selection?

Phase 2 recovered *Klf2* values of 43.7 and 51.4 TPM in controls versus 199.5 and 159.0 TPM after Klf4 loss. Both knockout libraries also had lower *Car4*, *Perp*, *Epcam*, *Cpne5* and *Fcgr2b* than either control. The overall rank correlation with a late monocyte-derived versus resident AM reference was −0.008 across 10,358 genes. [Misharin et al. (2017), Fig. 7](https://pubmed.ncbi.nlm.nih.gov/28694385/) observed convergence with prolonged residence, making this a weak test of recent recruitment.

![Figure 2. Per-library expression and the post-injury origin comparison](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F02.png)

**Model 3 · Partial compensation versus selective recovery.** A shared KLF program could remain active even as KLF4-dependent traits are lost. Alternatively, the recovered gate could contain a larger fraction of cells already high in *Klf2*. The abundance of *Klf4* RNA across a whole gene does not verify deletion in each cell.

```mermaid
flowchart LR
  L([KLF4 loss]) -. induction? .-> K((KLF2))
  K -.-> S([Selected AM traits retained])
  L -.-> F([Other AM traits lost])
  L -. altered recovery? .-> R([More Klf2-high cells sampled])
```

**What Phase 6 changed.** The [earlier injury comparisons](../../analysis/research/runs/pestal_dialogue_phase6_v1/comparison.tsv) address one weakness of the late reference. Across 10,545 genes, correlations with Klf4 loss ranged from −0.089 to +0.096. *Klf2* itself was higher in donor-derived AMs after bleomycin at day 21 (+0.12) and lower after influenza at day 4 (−0.30 mean log₂(CPM + 1)). Recruitment alone gives no consistent explanation across these settings. The early groups were also sorted using different Siglec-F gates, a marker altered by Klf4 loss.

![Figure 9. Klf2 expression and AM origin across four injury contexts](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F09.png)

**Revised question.** Within AMs of matched origin and verified Klf4 deletion, does higher KLF2 preserve a specific function? Compensation predicts further impairment if KLF2 activity is lost in those cells. The origin references lack that perturbation within a matched cell population. [TPM values](../../analysis/research/runs/pestal_dialogue_phase2_v2/recovered.tsv) · [Gate limitations](S3_LUNG.md)

## Q7 · One lung pathway or partial convergence?

**Original question.** Pestal proposed that KLF4 might act upstream of C/EBPβ. If *Cebpb* RNA changes little in residual AMs, could the requirement be earlier, or could KLF4 cooperate with C/EBPβ without changing its transcript abundance?

Phase 4 compared Klf4 loss with two adult Cebpb-deficient populations from [Dörr et al. (2022), Fig. 2D](https://pubmed.ncbi.nlm.nih.gov/36112694/). Across **11,121 complete gene pairs**, Spearman ρ was −0.009 for CD11b-low and +0.018 for CD11b-high cells. Removing the 27 measured panel genes or restricting to detectable genes also gave little overall agreement.

![Figure 5. Genome-wide correspondence using corrected complete pairs](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F05.png)

*Car4*, *Cpne5* and *Perp* decreased in all three comparisons. *Klf2* and *Fcgr2b* moved in opposite directions across perturbations. *Pparg* was nearly unchanged after Klf4 loss and fell in both Cebpb strata. The comparison concerns total RNA. It cannot resolve the PPARγ2 isoform.

![Figure 6. Individual shared and divergent marker responses](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F06.png)

**Model 4 · Parallel inputs to selected traits.** The weak global match challenges a simple account in which most of the adult KLF4 response passes through C/EBPβ. Selection, timing and different models can also weaken agreement. An early hierarchy remains possible.

```mermaid
flowchart LR
  K((KLF4)) -. early requirement? .-> C((C/EBPβ))
  K -.-> A([Perp and Cpne5])
  C -.-> A
  C -.-> P([PPARγ2-associated program])
  C -. indirect or distal? .-> B([Car4])
  K -.-> B
```

**What Phase 8 changed.** All three shared decreases were already present in E18 pre-AMs lacking C/EBPβ. The *Fcgr2b* increase was also visible then, in the opposite direction to adult Klf4 loss. The early samples tell us when the Cebpb difference was evident. The timing of KLF4 dependence remains unknown.

![Figure 11. Embryonic and adult Cebpb loss beside adult Klf4 loss](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F11.png)

Local adult ATAC signal fell near all three genes after Cebpb loss. Both WT C/EBPβ peak sets intersected the ±2 kb windows at *Perp* and *Cpne5*. Neither intersected the *Car4* window. *Fcgr2b* had two positive peak sets despite the opposite RNA responses. Local binding can accompany very different regulatory outcomes. [Stage comparisons](../../analysis/research/runs/pestal_dialogue_phase8_v2/stage.tsv) · [Expression-matched gene context](../../analysis/research/runs/pestal_dialogue_phase8_v2/context.tsv)

![Figure 12. Adult C/EBPβ binding and local ATAC changes at AM genes](../../analysis/research/runs/pe25_standard_d_v1/Pe25_F12.png)

**Revised question.** Do KLF4 and C/EBPβ act at common elements near *Perp* and *Cpne5*, while *Car4* responds through a distal element or a change in differentiation state? An early Klf4 comparison would test whether the shared expression changes arise at the same stage.

## Q8 · Which niche signal comes first?

**Original question.** Could mechanical or metabolic cues induce KLF2 through MEF2 before RA responsiveness develops? Would reversing the order of signals change the outcome?

Pestal Fig. 3 and the [transfer libraries](../../analysis/research/runs/pestal_transfer_v1/markers.tsv) bracket input and day 7. The larger separation after transfer establishes context dependence. [Buechler et al. (2019)](https://doi.org/10.1016/j.immuni.2019.05.010) provide a stromal source of RA. Neither observation puts flow, metabolism, MEF2 activity and KLF2 in temporal order.

**What Phase 7 changed.** In the [24-hour precursor arrays](../../analysis/research/runs/pestal_dialogue_phase7_v2/probes.tsv), *Socs3* responded strongly to omental supernatant with or without added ATRA. This gives an example of a response to the environment even when *Gata6* detection was poor. The experiment delivered the cues together and did not measure MEF2 activity.

**Revised question.** Does an early change in KLF2 precede the receptor response in the same precursor population, and does changing signal order change the final phenotype at comparable exposure? A time series can establish sequence. Testing order dependence also requires differing exposure histories.

## What would distinguish the models now?

**[A45 · Retinoid dependence during acquisition of cavity macrophage identity](../../RQ_Specified/A45_klf2_retinoid_gata6_initiation/README.md)** · [Dossier](../../docs/research_dossiers/A45.md) · Waiting on data

[Comparison with the registered questions](../../docs/research_reviews/2026-12-27-waiting-literature/PAPERS.md#pestal) · The timing of the first endogenous Gata6 response in Q5 is a distinct problem from cargo handling in mature cells (A40) and local regulatory overlap in lung macrophages (A41).

| Model | Most informative remaining comparison |
| --- | --- |
| Q1 and Q5 · Separate clearance and maintenance | Compare uptake per mature cell with receptor expression after a change in KLF2, keeping the retinoid environment comparable. |
| Q4 · Locus-specific cooperation | Follow occupancy and accessibility at the same loci over time. A binding change preceding an accessibility change would strengthen the case for a specific interaction. |
| Q6 · Compensation or selection | Compare origin-matched cells with verified deletion and ask whether loss of KLF2 activity further impairs a retained function. |
| Q7 · Parallel or sequential inputs | Compare early Klf4 and Cebpb responses at the same developmental stage, then test whether both proteins occupy the same regulatory elements. |

[The original extension review](DIALOGUE_EXTENSIONS.md) records the reasoning before execution. [The follow-up report](EXTENSION_RESULTS.md) keeps the mixed and low-signal outcomes. Q2, Q3 and Q8 still require fate, distribution and ordered-exposure measurements, respectively.

## Related questions from the longer reading list

The eight sections above follow the shorter discussion order. The longer list mapped to Q1, Q2 + Q4, Q5, Q6, Q7, Q8, Q11 and Q12 in that order. Three additional questions affect how the four analyses should be read.

| Original number | What the archived observations change | What would distinguish the explanations? |
| --- | --- | --- |
| 3 · Active repression or incomplete maturation? | In the [day-seven transfer table](../../analysis/research/runs/pestal_transfer_v1/effects.tsv), *Ciita*, *Cd226* and *H2-Ab1* are higher after Klf2 loss. This could reflect a larger fraction of cells retaining a small cavity macrophage program. | Does the difference persist within the same maturation state? Cell-level expression could address mixture. Antigen presentation and T-cell costimulation require functional evidence. |
| 9 · Fewer AMs or less recognizable AMs? | [Fig. 6 readback](S3_LUNG.md) shows lower CD11c and Siglec-F and higher CD24 in remaining cells. Phase 2 describes cells that still entered the sort. | How many macrophages are recovered with a lineage label or an independent counting definition outside that gate? |
| 10 · Did residual AMs escape recombination? | [Whole-gene Klf4 TPM](../../analysis/research/runs/pestal_dialogue_phase2_v2/recovered.tsv) remains detectable in both KO libraries. That observation is compatible with several transcript and cell mixtures. | Is the targeted allele deleted in the individual cells retaining AM features? Bulk Kallisto estimates cannot answer this. |

## Evidence and history

- [Original transfer count figure](../../analysis/research/runs/pe25_standard_d_v1/Pe25_S01.png) · [Pestal RNA series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288281) · [Native KLF2 binding](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288282)
- [Study design and earlier results](RESULTS.md) · [Cavity phenotypes](S0_CAVITY.md) · [Lung competition and sorting](S3_LUNG.md) · [Original evidence](EVIDENCE.md)
- [Literature context](LITERATURE_CONTEXT.md) · [Eight-question feasibility review](DIALOGUE_FEASIBILITY.md) · [Analysis plan](ANALYSIS_PLAN.md)
- [Phases 5–8, amendments and run records](EXTENSION_RESULTS.md) · [Phases 1–4](DIALOGUE_RESULTS.md) · [Methods and correction history](DIALOGUE_SOURCES.md) · [Numerical verification](../../analysis/research/runs/pestal_dialogue_verify_v2/verification.tsv)
- The corrected origin comparison uses Ensembl identifiers. The final C/EBPβ comparison excludes *Dpp3* and *Klhl17*, whose Pestal estimates were missing. All measurements retain their original units and interpretation limits. No claim grade changed.
