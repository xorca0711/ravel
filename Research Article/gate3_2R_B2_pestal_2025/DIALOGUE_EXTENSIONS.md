# Which comparisons could distinguish the revised macrophage models?

**Historical search record.** This review preceded execution. See [Phases 5–8](EXTENSION_RESULTS.md) for the observed estimates, the additional Lavin track comparison and the unresolved endpoints.

**Pe25-P01 · 26 December 2026 · literature and public-data feasibility review.** [Eight questions and models](README.md) · [Existing measurements](DIALOGUE_RESULTS.md) · [Study and correction history](DIALOGUE_SOURCES.md)

The original outcomes were already known when these comparisons were selected. This note records a search and sample checks. No new expression or occupancy estimates were computed. “Available” means the relevant public groups and file types were located. Biological replication, quality control and exact feature mapping still need qualification before estimation.

| Priority for the next comparison | Main advantage | Consequential limit |
| --- | --- | --- |
| 1 · [Q4, accessibility](#a-accessibility-and-occupancy) | Directly challenges the explanation for the larger distal overlap using resting peritoneal ATAC data. | Different preparations and genome builds. No binding order. |
| 2 · [Q6, origin over time](#b-origin-and-recovery-time) | Replaces a single late reference with early and recovery stages in two injuries. | Early gates differ in Siglec-F. Injury and recruitment travel together. |
| 3 · [Q1 and Q5, clearance and retinoids](#c-clearance-and-retinoid-dependence) | Compares loss of GATA6 with stromal and receptor perturbations in other systems. | The designs do not delete KLF2 after maturation. |
| 4 · [Q7, developmental stage](#d-developmental-stage-and-binding) | Earlier RNA and adult binding data are available in the same study as the original Cebpb contrast. | No matched Klf4-deficient precursor or AM KLF4 binding assay in this series. |

The order reflects how directly the available samples could challenge a current interpretation. It does not rank the biological importance of the questions.

## A. Accessibility and occupancy

**A simpler explanation for Q4.** The original [5,018 pairs](../../analysis/research/runs/pestal_dialogue_phase3_v1/pairs.tsv) were matched on histone marks, promoter distance, GC, chromosome and sequence usability. If the KLF2 windows are more accessible than the controls even after matching, PU.1 could be more frequent for that reason. The observed distal difference of 10.5 percentage points makes this the first challenge to address.

**Public comparison.** [Tang et al. (2020), Figs. 1–3 and ATAC methods](https://doi.org/10.4049/jimmunol.2000258) examined open chromatin and PU.1/KLF motif enrichment during alternative activation. [GSE116107](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE116107) includes four resting C57BL/6 F4/80-high CD206-negative resident libraries, GSM3209034–37. I confirmed Res-1_R1, Res-2_R1, Res-1_R2 and Res-2_R2 in the IL4cMacs union-peak table. R1 and R2 denote experimental runs. The relevant ATAC arm used **mm9**, while the separate strain arm used mm10. The original Ravel pairs are mm10.

1. Preserve the original pair IDs and TSS cut. Require both members to pass the same reciprocal coordinate check. Report mapping losses by TSS stratum and the overlap difference before accessibility restriction on those same retained pairs.
2. Use only the resting columns. For the peak table, compare pairs where both members intersect a supported resting peak. The union was called across conditions. A coordinate outside it has missing quantitative coverage. For a continuous signal comparison, quantify both windows uniformly from reads and account for library depth and experimental run.
3. Compare PU.1 overlap within accessible regions, including the original domain-interior sensitivity. Recompute by chromosome or block to assess dominance by a few regions. The comparison units are genomic pairs. Libraries provide accessibility context. Neither peaks nor neighboring windows are independent animals.

**What would change?** Attenuation after balancing accessibility would favor shared open chromatin as a contributor. Persistence in both runs would prioritize shared distal elements for a perturbation test. Conditioning on accessibility could remove a consequence of collaboration itself. Neither result identifies which protein arrived first.

**A second factor at selected sites.** [Jarjour et al. (2019), Fig. 8c–f and ChIP methods](https://doi.org/10.1038/s41590-019-0382-5) already compared BHLHE40 with PU.1 and showed binding at the *Bhlhe40* locus. Their [GSE125729](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE125729) has naive LPM input and BHLHE40 ChIP (GSM3581127–28, mm10). Ask whether the single *Bhlhe40* interval in the [locus audit](../../analysis/research/runs/pestal_dialogue_detail_v1/loci.tsv) intersects that call. Retain the two mapped *Gata6* intervals as distinct negative observations for PU.1. Jarjour reused **GSM1533894 and GSM1533895**, the same PU.1 source as phase 3. The BHLHE40 track adds a factor, with one deposited naive IP/input pair. It cannot independently replicate PU.1 or establish a protein complex.

## B. Origin and recovery time

**Why Q6 changed.** Both Klf4 KO libraries had higher *Klf2* than either control. The weak correspondence with [Misharin et al. (2017), Fig. 7](https://pubmed.ncbi.nlm.nih.gov/28694385/) says little about recent recruitment because the two origins converged during prolonged residence. [McQuattie-Pimentel et al. (2021), Fig. 8A–E and Supplementary Fig. 8A–B](https://doi.org/10.1172/JCI140299) reported distinct early responses following lung injury. Their data provide an earlier boundary for the same origin question.

**Verified labels.** [GSE134397](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE134397) contains several experiments. The raw-count table uses an experiment row followed by a sample row. The GEO titles for all four groups below matched the sample row. Use only the first-injury cohorts below and exclude second-injury collections.

| First injury | Earlier sorted AMs | Recovery sorted AMs |
| --- | --- | --- |
| Bleomycin | Day 21, GSM3945911–20 | Day 60, GSM3945921–30 |
| Influenza | Day 4, GSM3945954–63 | Day 60, GSM3945964–71 |

**Comparison.** Within each injury and time, contrast donor CD45.1-positive monocyte-derived AMs with host CD45.2-positive tissue-resident AMs. The recipient is the intended unit. Confirm the recipient crosswalk before pairing on shared SC codes. Avoid treating present-day and recovery collections as repeated measures of the same animal. Keep the two injury contexts separate.

- First ask whether *Klf2* itself differs by origin in the external series. Independently construct a genome-wide origin comparison that excludes both KLFs and sort markers, retaining the [phase 2 direction and sensitivity logic](DIALOGUE_SOURCES.md). Compare it to the same Pestal KO-minus-WT effects using a common measured gene universe across time.
- Recheck relative agreement after exclusions for the strongest injury-associated genes defined outside Pestal. Early donors are Siglec-F-low and residents high, whereas both are high at recovery. Pestal Klf4 deficiency alters that marker. Excluding its transcript cannot undo selection by the gate.

**What would change?** A stronger resemblance only early would reopen recruitment or shared injury state. Agreement in only one injury would suggest context dependence. Weak agreement throughout would weaken those particular analogies. Even then we could not infer compensation. Functional substitution requires a KLF2-dependent change in the Klf4-deficient cells at comparable origin and deletion status.

[**Jin et al. (2026), Figs. 2–4**](https://doi.org/10.1038/s41421-025-00859-0) provide a newer line of evidence on resident loss and monocyte-derived expansion after injury. [GSE279529](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE279529) lists one scRNA record per condition for PBS and days 3, 7, 14 and 28. This can help locate changing cell states. Verify biological sample demultiplexing and lineage-label linkage before any animal-level estimate. Published fate tracing does not automatically assign a fate to every sequenced cell.

## C. Clearance and retinoid dependence

**Direct precedent for part of Q1.** [Rosas et al. (2014), Fig. 1B–C, associated text and Fig. 4A](https://doi.org/10.1126/science.1251414) reported relatively preserved TIM-4 on residual F4/80-low cells despite reduced numbers and impaired recovery of TIM-4-positive cells after challenge. This supports separating receptor abundance from population recovery. It does not establish intact uptake by those cells. The phase 1 observation that *Timd4* responds more strongly to KLF2 than GATA6 overexpression is a different comparison.

| Data source | Sample-level comparison | What could be learned |
| --- | --- | --- |
| [GSE47049](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE47049) · Rosas Fig. 2 | GSM1143763–65 KO versus 66–68 WT. Three GPL1261 arrays per group. Each array represents a pool of 2–3 mice. | Test the seven phase 1 genes under Gata6 loss. Analyze pools, keep probe ambiguity visible and distinguish a transcriptional change from lower recovery. |
| [GSE56684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE56684) · [Okabe and Medzhitov (2014), Fig. 2](https://doi.org/10.1016/j.cell.2014.04.016) | Peritoneal controls GSM1366820–21 versus Mac-Gata6 KO GSM1366822–23. Two GPL6887 arrays per arm. | Compare KO-minus-control directions with Rosas after independent platform annotation. Confirm mouse or pool identities. Do not pool array intensities or assume equal cell gates. |
| [GSE56683](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE56683) · Okabe and Medzhitov Fig. 6 | GSM1366812–19, BMDMs at 24 hours, untreated, ATRA, omental supernatant and both. Two arrays per condition. | Contrast the RA response in each supernatant background, then compare the two differences on the same log scale. The authors already established combined responses for some genes. Focus on the seven clearance-related genes and receptor context. |
| [GSE130815](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130815) · [Buechler et al. (2019), Fig. 5A–C](https://doi.org/10.1016/j.immuni.2019.05.010) | LCM in vivo, culture, ATRA, stromal coculture, transwell and BMS493 conditions. Three labels per group. Verify stromal partner and experiment blocks before matching BMS with the appropriate coculture. | The paper already shows RAR-sensitive maintenance of GATA6 and both dependent and independent stromal responses. Ask which phase 1 genes are retained under receptor blockade. Keep macrophages separate from PDPN-positive stromal samples. |

I checked the generic SAMPLE labels against the Okabe sample descriptions. Use Illumina detection information and resolve probes before comparing signs. The Buechler deposit offers per-sample ID_REF, adjusted expression and unique read counts. Keep these columns distinct. A sample number alone does not demonstrate pairing.

**What would change?** If *Timd4* or *Marco* is preserved across both Gata6 comparisons while established GATA6-responsive genes fall, this would support a separable expression response. Concordant receptor losses would weaken that version of model 1. Either pattern can arise from survival and cell selection. Buechler tests maintenance and the Okabe design tests simultaneous exposure in precursors. Neither isolates initial endogenous *Gata6* induction by KLF2 without basal RA, nor measures the consequence of mature-cell KLF2 removal for efferocytosis.

## D. Developmental stage and binding

**Why Q7 remains open.** The [11,121 complete adult comparisons](../../analysis/research/runs/pestal_dialogue_verify_v2/concordance.tsv) argue against broad adult RNA concordance. [Dörr et al. (2022), Fig. 2A–D](https://doi.org/10.1126/sciimmunol.abj0140) already compared embryonic and adult responses to Cebpb loss. The extension asks where the particular Pestal-linked genes diverge in that developmental context.

- **Timing.** In [GSE173970](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173970), the original count file contains E18 pre-AM WT GSM5283688–90 and KO GSM5283691–94. Keep the seven embryo libraries separate from fetal monocytes and from the two adult strata. Estimate the Cebpb contrast within each stage before comparing direction for *Car4*, *Perp*, *Cpne5*, *Fcgr2b*, *Klf2* and *Pparg*. Record low or absent embryonic expression. Check embryo, litter and adult donor grouping. A silent precursor gene is uninformative for timing.
- **Genomic context.** Adult WT C/EBPβ ChIP has two IP/input pairs, GSM6138980–83, with processed peak calls for the two IPs. Adult WT and knockout ATAC records start at GSM5283716 and GSM5283719. Verify file builds, available ATAC matrices and cell gates. Test whether concordantly decreased genes show reproducible promoter binding and altered local accessibility compared with expression-matched genes, keeping the divergent examples visible. Distal assignments require separate support.

Earlier Cebpb dependence would place a subset of genes in a developmental response. Adult-only differences would favor maintenance or late maturation. A common adult response plus C/EBPβ occupancy would prioritize individual loci. All these assays come from the same study. None supplies direct KLF4 occupancy, an early Klf4 perturbation or a test of physical cooperation.

## E. Remaining limits for Q2, Q3 and Q8

**Q2.** [Han et al. (2026), Figs. 1 and 3–4](https://doi.org/10.1126/sciimmunol.aeg8653) used the public series GSE225668. The [GSE225665](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE225665) mouse lavage subset contains three naive libraries, GSM7053956–58. A per-library comparison of *Lyve1*, *Nt5e*, *Icam2*, *Timd4* and *Gata6* can clarify how specific a marker combination is in reference fluid. Treat zero detection carefully. This reuses a published reference. It cannot assign a route to either conditional knockout or identify mesothelial attachment from RNA alone.

**Q3.** Okabe and Medzhitov Fig. 5H already addresses relative donor distribution between fluid and omentum. Rosas Fig. 4A addresses recovery after inflammation. Neither the microarrays nor the new lung references supply matched donor counts across lavage and the omentum with a survival readout in Pestal's chimeras. A replot of published proportions cannot recover those denominators.

**Q8.** The 24-hour factorial comparison can test whether the combined exposure changes gene expression relative to either input alone. It cannot test which input came first. I did not locate a matched cavity precursor series with reciprocal cue order, early MEF2 activity, KLF2 and later receptor responses. Evidence for flow in another tissue leaves the cavity mechanism unresolved.

## Search and source record

**26 December 2026.** I searched publicly indexed primary papers, PubMed, PMC and GEO using unrestricted precedent searches and a 2025–2026 emphasis for newer work. I followed the GEO records attached to the articles, the reciprocal links from the series to their cited publications, and the PU.1 reuse trail from Jarjour to Gosselin. The closest matches above are proposed comparisons. Earlier studies already tested several of the motivating relationships.

| Source version used | Evidence checked |
| --- | --- |
| Rosas, 24 Apr 2014 · Okabe and Medzhitov, 1 May 2014 · Jarjour, 6 May 2019 · Buechler, 20 Jun 2019 · Tang, 13 Jul 2020 | Published articles, available full-text results, legends and methods. GEO series and sample records. |
| McQuattie-Pimentel, 1 Feb 2021 · Dörr, 16 Sep 2022 | Published articles and indexed figure and methods excerpts, linked GEO series, relevant sample descriptions and count headers. Full-text XML retrieval was unavailable for those two studies. |
| Pestal, 12 Mar 2025 · Jin, 14 Jan 2026 | Published articles with retrieved article text, figure descriptions and GEO links. Han's 2026 article and source reuse statement were checked through indexed text and earlier figure readback. The preprint and published version are one source. |

Dates use Europe PMC first-publication fields where checked. Europe PMC linked record checks for the dated papers found comments or related versions where present, with no correction or retraction identified in those records. This is a bounded source check. It does not establish novelty or rule out additional datasets.

**GEO access.** On NCBI GEO I inspected public text records using `targ=self&form=text&view=full` for series and `targ=gsm&form=text&view=brief` for samples. I checked the relevant public file headers and the existing GSE173970 count header. No genotype effects were estimated for new cohorts. Sample labels do not establish animal identity. Some PMC web views presented browser checks, so public Europe PMC, NCBI BioC and indexed article text supplemented the search. Candidate files and assays remain subject to input qualification.

<details>
<summary>Search strings used in this extension review</summary>

- `mouse adult peritoneal macrophage Klf2 inducible deletion mature efferocytosis Timd4 Gata6 deficient RNA seq GEO 2025 2026`
- `peritoneal macrophages resident Gata6 deficient large macrophage RNA gene expression GSE peritoneal Okabe knockout Timd4 macrophage GSE`
- `LPM mouse macrophages PU.1 binding ATAC-seq large peritoneal tissue untreated ex vivo ATAC LPM GSE macrophage motifs`
- `peritoneal macrophages retinoic acid RAR antagonist time course Gata6 BMDM mesothelium retinoic acid transcriptome GEO GSE 2025 KLF2`
- `Klf4 Klf2 alveolar macrophage compensation adult specific double deficient Klf4 AM GEO mouse 2025 2026 lung`
- `alveolar macrophages fate mapped monocyte recruited resident early paired BAL mouse single cell naive influenza origin GSE macrophage Aegerter`
- `Cebpb CD11b alveolar macrophage CEBPB ChIP wildtype knockout ATAC adult GSE173970 PPARg binding GSE`
- `mouse stages alveolar macrophage preAM differentiation Klf4 Cebpb ATAC fetal lung macrophages time development newborn scRNA GEO 2025 2026`
- `peritoneal macrophages Gata6 deletion omentum macrophage single cell RNA paired omentum peritoneal cavity Lyve1 GSE mice Han 2026`
- `mechanical cues peritoneal macrophages KLF2 induction MEF2 retinoic acid fluid shear stress mechanosensing macrophage 2025 2026 transcriptome`
- `site:ncbi.nlm.nih.gov/geo "peritoneal" "ATAC-seq" macrophages large F4/80 LPM tissue resident chromatin accessibility mouse`
- `site:ncbi.nlm.nih.gov GEO ATAC peritoneal resident macrophages chromatin accessibility open resident thioglycollate Gata6 macrophage mouse GSE`
- `Aegerter alveolar macrophage monocyte influenza RNAseq "GSE" accession ATACseq one month E-MTAB`
- `site:ncbi.nlm.nih.gov GEO "Mo-AMs" influenza recruited resident alveolar macrophage lung  mouse RNAseq origin congenic sorted Siglecf day 14 GSE AM monocyte chimera`
- `2026 fate mapping single cell resident macrophages "lineage tracing reveals the origins and dynamics" lung GSE injury monocyte lung injury macrophage resident dataset`
- `Gata6 conditional peritoneal macrophages phagocytosis apoptotic cells Tim4 efferocytosis 2025 GSE47049 Figure`
- `GSE130815 Buechler Gata6 macrophages VitA stromal cells Figure retinoic acid blockade macrophage time`
- `2025 2026 macrophage KLF2 KLF4 efferocytosis peritoneal macrophages large flow shear KLF2 mesothelial gata6 macrophage recent Bhlhe40 functional phagocytosis`
- `GSE116107 F4/80hi resident macrophages ATAC figure primary study genetic effect C57BL6 macrophage chromatin transcription`
- `GSE134397 AMR AMD influenza alveolar macrophages fate lineage study Figure resident recruited origin bleomycin time data`
- `GSE279529 monocyte derived AM resident injured mouse injury Fig time lineage tracing expression Wei lineage origins`
- `site:pmc.ncbi.nlm.nih.gov "GSE56683" ATRA omentum supernatant gata6 Fig 4 LPM macrophages Okabe`
- `site:pmc.ncbi.nlm.nih.gov GSE173970 E18 Pparg ChIP-seq alveolar macrophages Fig 2 ATAC figure C/EBPβ`
- `"GSE130815" LCM BMS stromal WT1 RA figure Buechler retinoic acid independent genes`
- `site:pmc.ncbi.nlm.nih.gov "GSE47049" Gata6 TIM4 Cavity resident macrophages fig survival phenotype F480`
- `site:ncbi.nlm.nih.gov/geo GATA6 large peritoneal macrophage mesothelial lyve1 GSE 2026 macrophage cavity omentum Gata6 intravital knockout`
- `site:jci.org 140299 "21" "60" tissue resident monocyte derived second injury Figure alveolar macrophages 2021 influenza bleomycin`
- `"GSE134397" "21" "60" alveolar macrophages Fig. 6 2021 tissue-resident aging macrophages bleomycin site:pmc.ncbi.nlm.nih.gov`
- `"C/EBPβ regulates lipid metabolism" ChIP-seq Fig Pparg Cebpb ATAC Rörr figure binding 2022`
- `2025 2026 "GATA6" "Tim4" "efferocytosis" resident peritoneal macrophage Gata6 deletion Klf2 Lyve1 macrophage identity Han mice`
- `2025 2026 KLF2 macrophage "fluid" shear MEF2 "peritoneal" KLF2 upstream adipose GSE retinoic stromal macrophage tissue cavity co culture Buechler`
- `site:pmc.ncbi.nlm.nih.gov peritoneal macrophages GATA6 macrophage omentum Lyve1 alternative route Han fate mouse 2026 resident surface CD73`
- `"Tracing LYVE1" peritoneal "GSE" repopulation mouse macrophages pathway figure data availability`
- `"Two differentiation pathways" Han macrophage 2026 LYVE1 GSE225668 GEO data availability monocytes repopulation fate Fig. 3`
- `"GATA6" macrophage peritoneal Tim4 "Rosas" "apoptotic" F4/80 macrophage gene expression correction GSE47049`
- `site:ncbi.nlm.nih.gov/geo "peritoneal" "omentum" macrophage conditional Gata6 omentum peritoneal paired macrophage samples mouse gse`
- `2025 2026 macrophage mechano flow transcription "peritoneal macrophages" Klf2 shear signals cavity MEF2 macrophage transcriptome direct induction`

</details>

Advance only a selected comparison under a fresh exploratory contract with explicit exposure, feature mapping, sample units and exclusion rules. The existing [correction history](DIALOGUE_SOURCES.md) and [measurements](DIALOGUE_RESULTS.md) remain unchanged.
