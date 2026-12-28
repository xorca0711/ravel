# Nabhan et al. (2026) — Epithelial identity and fibroblast programs in alveolar organoids

<a id="nb3--nabhan-2026-alveolar-stem-cell-identity-and-the-fibroblast-niche"></a>

<a id="how-epithelial-identity-shapes-the-fibroblast-niche"></a>

[Figure gallery](FIGURES.md) · [Ravel D · 22-page PDF](../../analysis/research/runs/nb3_standard_d_v1/Nabhan_gallery.pdf)

## Published findings

```text
Mouse alveolar epithelial stem cells cultured with human lung fibroblasts
  ├─ Perturb 201 epithelial candidate genes and image the resulting organoids.
  │    Organoid number reports successful establishment. Organoid size reports
  │    subsequent growth. A perturbation can affect those two features differently.
  └─ Read mouse and human transcripts separately from the same organoid well.
       Epithelial Nkx2-1 loss → attenuation of AT2 identity in the mouse compartment
         └─ Human fibroblasts in that well lose part of their lung chemokine program.
            Spatial profiling in mouse lung relates altered epithelial identity to
            shifts in nearby fibroblast populations.
```

Nabhan et al. used the species of origin of each transcript to separate epithelial and fibroblast responses in the same well. The study links AT2 identity to surrounding fibroblast programs. The signal responsible for the change is still unknown. [Paper, Figs. 2 and 4](https://doi.org/10.1073/pnas.2606113123)

## Ravel analyses and results

**Which features of AT2 identity change together?** In the organoid screen, gastric markers could rise with little change in the broader set of genes linked to NKX2-1. During lung repair, the AT2 and transitional marker panels also followed different time courses. These observations leave open whether an individual cell that retains AT2 markers can still generate AT1 cells.

**Reproduction.** Ravel recovered the decreases in AT2 markers and fibroblast chemokine RNA after epithelial *Nkx2-1* targeting. Agreement with the published differential expression estimates was closer for mouse epithelium than for human fibroblasts. The numerical discrepancy with human Table S5 remains unresolved. [Reproduction review](reports/REPRODUCTION_REVIEW.md) · [S5 audit](reports/CONCORDANCE_AUDIT.md)

### Alveolar identity and regulatory plasticity

[Nabhan et al., Fig. 3G](https://doi.org/10.1073/pnas.2606113123) already
show the gastric response to *Becn1* targeting in this screen. [A39](../../docs/research_dossiers/A39.md)
asks whether individual cells retain both programmes.


*Becn1* and *Atg16l1* targeting produced similar relative decreases in genes linked to sites that lost accessibility after *Nkx2-1* deletion. Yet the median change in four gastric markers was **+2.60** log₂ units for *Becn1* and **+0.32** for *Atg16l1*. The similar RNA changes in this subset did little to explain the difference in gastric markers. A well can contain separate populations expressing gastric and alveolar markers. [Figures 12, 16 and 19](#study-figures) · [Target comparisons](reports/PHASE57_RESULTS.md#q1--does-the-gastric-response-generalize-across-perturbations)

### Inflammation and transitional epithelial states

In two human cohorts the weak association between interferon and transition markers within AT2 cells diminished when IFITM3 was omitted. After low-dose bleomycin in mice, *Cldn4* and *Sprr1a* fell between days 14 and 42 while *Krt8* and *Clu* rose. A nearly stable panel average can therefore obscure different responses among its markers. [Human and influenza analyses](reports/DIALOGUE_RESULTS.md) · [Mouse recovery](FIGURES.md#figure-17-epithelial-and-fibroblast-programs-during-injury-recovery)

### Epithelial growth and fibroblast remodeling

At similar organoid coverage, wells with higher epithelial transition scores had more fibroblast CTHRC1 RNA. The median difference fell from **+0.176 to +0.043** log₂ units when matching also accounted for organoid number and mean size. Rematching changed which wells qualified, so this decrease cannot quantify the fraction attributable to proliferation. [Growth matching and tissue comparisons](reports/PHASE34_RESULTS.md)

<details>
<summary>Additional analysis results</summary>

<a id="findings-at-a-glance"></a>

### Evidence by biological question

| Earlier comparison | What the evidence supports | Remaining limit |
|---|---|---|
| Growth and source reconstruction | Imaging and selected source tables were recovered. | Mouse S4 agreed broadly. Human S5 differed numerically. |
| NKX2-1 and the niche | AT2 and fibroblast chemokine markers fell and wound markers rose across sensitivity checks. | Secretion and immune recruitment were unmeasured. |
| Interferon and hypoxia | The two signatures varied across perturbed wells. | Their temporal order within individual cells is unknown. |
| ELOVL1 and ATP6V0E | Lower AT1 marker expression persisted. | The contribution of Wnt signaling remains uncertain. |
| SLC34A2 | Three transition markers rose with less AT2 marker loss than after *Nkx2-1* targeting. | The contribution of phosphate transport remains open. |
| ERBB3 and EGFR | The external E5 pilot found different inflammatory RNA responses after irradiation. | Sparse AT2 markers limit inference about normal AT2 renewal. |

[Initial extension review](reports/EXTENSION_REVIEW.md) · [Marker and control comparisons](reports/FOLLOWUP_RESULTS.md) · [E5 pilot](reports/E5_EXTERNAL_FEASIBILITY.md)

</details>

## Data and methods

The organoid analyses compare wells. Human single-cell analyses summarize associations within each donor, and the mouse recovery series compares sample groups collected on different days. Analyses that reuse the same screen share its experimental limits. [Dataset inventory](DATASETS.md) · [Literature and public sources](reports/DIALOGUE_LITERATURE.md)

<details>
<summary>Experimental and computational methods</summary>

### Data and biological units

| Source | Comparison and unit | Main limitation |
|---|---|---|
| Organoid screen, GSE307112 and Tables S1–S7 | Imaging and 886 RNA libraries per species, with 771 wells retained for the paired analysis. | Preparation identities are unresolved. Target, guide and plate position are confounded. |
| Human AT2 cells, GSE122960 and GSE135893 | Within-donor correlations in 16 and 28 subjects, respectively. | Detection depth and marker selection affect coexpression. |
| Mouse influenza injury, GSE262927 | AT2 interferon RNA and Krt5-labelled epithelial fraction within the same sampling day. | Dissociation removes the locations of persistent pods. |
| Human lung tissue, GSE250346 | AT2 nuclei near and far from CTHRC1-positive fibroblasts in the same lesion, summarized by donor. | Tissue structure and shared injury can affect both measurements. |
| Mouse AT2 chromatin, GSE158024, GSE247271 and GSE247130 | Accessibility after *Nkx2-1* deletion, NKX2-1 and CEBPA binding, and a separate pooled *Cebpa* comparison. | Site proximity cannot establish a direct regulatory effect. The pooled assay has one pool per genotype. |
| Mouse injury, GSE264278 and GSE234198 | Four RNA panels across 62 sample tags and a separate spatial comparison in six eligible sections. | The time points are unpaired. A spot can contain several cell types. |
| Original mouse spatial data, GSE307128 | Block labels checked against the published injury model. | The treatment and animal keys remain unresolved. |
| External E5 pilot, GSE306184 | Fourteen human epithelial libraries across seven groups. | Donor independence is unclear and uninjured knockdown groups are missing. |

The first mouse time-course selection retained too few epithelial cells. The [revised analysis](reports/PHASE57_RESULTS.md) used relative lineage expression after that coverage result was known. Both versions are retained. Source PDFs, workbooks and private annotations stay in the local cache.

### Analysis stages

| Stage | Comparison | Report and design |
|---|---|---|
| Intake | Paper, supplementary data, annotations, joins and design inventory | [Source synthesis](SOURCE_SYNTHESIS.md) · [historical intake](reports/INTAKE.md) |
| Reproduction | Imaging, species QC, 395 target DE fits, panels and source comparison | [Review](reports/REPRODUCTION_REVIEW.md) · [v1 contract](config/Nb3_execution_v1.json) |
| Concordance audit | Internal S5 consistency, source directions and independent count XML checks | [Audit](reports/CONCORDANCE_AUDIT.md) |
| Initial extensions | E1–E8 candidates and feasibility | [Extension review](reports/EXTENSION_REVIEW.md) |
| Follow-up | Marker/control/well/depth sensitivities, target-transcript checks and Hallmarks | [Results](reports/FOLLOWUP_RESULTS.md) · [contract](config/Nb3_followup_v1.json) |
| RQ review | A22/A23 derivation and strict integration into earlier RQs | [Derivation](reports/RQ_DERIVATION.md) · [integration review](reports/RQ_INTEGRATION_REVIEW.md) |
| External E5 | Metadata audit and four-contrast receptor/context pilot | [Results and candidate](reports/E5_EXTERNAL_FEASIBILITY.md) · [contract](config/Nb3_E5_external_v1.json) |
| Phases 1–2 | Human coexpression, influenza injury and matched NKX2-1-linked genes | [Results](reports/DIALOGUE_RESULTS.md) · [Plan](DIALOGUE_ANALYSIS_PLAN.md) |
| Phases 3–4 | Growth matching, human spatial associations and imaging availability | [Results](reports/PHASE34_RESULTS.md) · [Design](reports/PHASE34_DESIGN.md) |
| Phases 5–7 | Chromatin, injury recovery and autophagy comparisons | [Results](reports/PHASE57_RESULTS.md) · [Q6](reports/Q6_PLAN.md) · [Q7](reports/Q7_PLAN.md) · [Q1](reports/Q1_PLAN.md) |

</details>

## Interpretation and open questions

[A37 literature update](../../docs/research_reviews/2026-12-27-waiting-literature/README.md#a37) · Jones et al. report an AT2 proliferation response in a fibroblast perturbation model. The late functional consequence of the RNA lag in the injury time course remains open. [Partial loss of epithelial identity](../../docs/research_reviews/2026-12-27-waiting-literature/PAPERS.md#nabhan) connects Q5 and Q8.

The clearest distinction is between **what an AT2 cell expresses and what it can do**. After low-dose bleomycin, AT2 marker expression approached the untreated level by day 42 while resident fibroblast markers remained lower. The data leave open whether cells expressing those AT2 markers had recovered the capacity to renew or generate AT1 cells.

### Eight questions from the paper

The [Q1–Q8 reading questions](DIALOGUE_ANALYSIS_PLAN.md#eight-questions-and-their-next-decisions) below are distinct from the earlier [E1–E8 candidates](CANDIDATE_HYPOTHESES.md).

| Question | What changed after analysis | What remains open |
|---|---|---|
| [Q1 · BECN1](FIGURES.md#figure-19-gastric-rna-across-autophagy-and-stress-perturbations) | *Becn1* produced the largest gastric response among the selected autophagy and lysosomal targets. | Do the same edited cells express both gastric and alveolar markers? |
| [Q2 · Interferon and transition](FIGURES.md#figure-10-interferon-and-transition-markers-in-human-at2-cells) | Human coexpression was weak and sensitive to IFITM3 and KRT8. | Do the programs occur in distinct cells or at different times during repair? |
| [Q3 · KRT5⁺ repair](FIGURES.md#figure-11-basal-like-repair-and-at2-interferon-rna) | At matched times, higher Krt5-labelled cell fractions did not consistently accompany higher AT2 interferon RNA. | Is there a local response in AT2 cells next to persistent pods? |
| [Q4 · Fibroblast remodeling](FIGURES.md#figure-13-epithelial-transition-scores-and-fibroblast-rna) | The CTHRC1 difference shrank when organoid number and size were also matched. | How much does epithelial state contribute at comparable growth? |
| [Q5 · Identity and function](FIGURES.md#figure-12-nkx2-1-linked-expression-and-epithelial-markers) | Gastric, alveolar and transitional RNA changed by different amounts across perturbations. | Could a partial reduction in NKX2-1 impair AT1 production while AT2 markers persist? |
| [Q6 · SLC34A2 and NKX2-1](FIGURES.md#figure-16-chromatin-near-slc34a2-and-matched-gene-expression) | *Slc34a2* targeting modestly reduced expression of genes linked to accessibility loss after *Nkx2-1* deletion, relative to other linked genes. | Does phosphate status account for the shift? Reciprocal regulation remains unproven. |
| [Q7 · Niche feedback](FIGURES.md#figure-15-sensitivity-of-the-spatial-association) | In 16 of 20 donors with interstitial lung disease, AT2 cells closest to CTHRC1-positive fibroblasts had lower surfactant RNA than those farthest away. The median difference nearly vanished at a fixed 60 µm cutoff. | Does the remodeled niche affect genetically intact neighbors, or do both compartments reflect local injury? |
| [Q8 · Budding](reports/PHASE34_RESULTS.md) | The available data lack AT1 and AT2 staining linked to bud and lumen boundaries in individual organoids. | Is luminal AT1 differentiation preserved as AT2-rich buds expand? |

<details>
<summary>Interpretation and related questions</summary>

<a id="questions-and-next-decisions"></a>

### Outstanding research questions

[A22](../../RQ_Specified/A22_epithelial_identity_niche_response/README.md) asks how broadly epithelial identity influences fibroblast chemokine RNA and whether that change extends to secreted protein. [A23](../../RQ_Specified/Retired/A23_slc34a2_transition_homeostasis/README.md) asks whether impaired phosphate homeostasis changes entry into a transitional state or the time cells spend there. The article analyses leave both questions open.

The [ID correction](reports/RQ_ID_CORRECTION_2026-10-01.json) records the earlier numbering. The [pre-RQ plan](reports/PRE_RQ_ANALYSIS_PLAN.md) documents outstanding source, spatial and cancer-data requirements, including the original DepMap comparison.

</details>

## Figures and supporting documentation

| Study materials | Location |
|---|---|
| Data and design | [Datasets](DATASETS.md) · [Eight-question plan](DIALOGUE_ANALYSIS_PLAN.md) · [Literature](reports/DIALOGUE_LITERATURE.md) |
| Computational methods | [Analysis code](scripts/) · [Execution guide](EXECUTION.md) |
| Results | [Reproduction](reports/REPRODUCTION_REVIEW.md) · [Phases 1–2](reports/DIALOGUE_RESULTS.md) · [Phases 3–4](reports/PHASE34_RESULTS.md) · [Phases 5–7](reports/PHASE57_RESULTS.md) |
| Figures | [Full gallery and source tables](FIGURES.md) · [Selected figures](#figure-gallery) |

### Study context and analysis history

*Mapping the dialogue: Decoding alveolar stem–niche interactions.* Nabhan et al., PNAS 123, e2606113123. [Paper](https://doi.org/10.1073/pnas.2606113123) · Gate **2N, item 2** · Roadmap paper **14** · Analysis **Nb3**

**Updated 23 December 2026.** Seven exploratory phases extend the October reproduction and E5 pilot. The [gallery](FIGURES.md) now covers Figures 1–19 and S1–S3. The human S5 discrepancy, the original mouse spatial comparison, exact embeddings and the DepMap comparison remain unresolved.

<details>
<summary>Source material and earlier analyses</summary>

<a id="read-this-study"></a>

### Study overview and references

| To understand | Read |
|---|---|
| What was reproduced, what failed and what remains open | [Reproduction review](reports/REPRODUCTION_REVIEW.md) · [S5 audit](reports/CONCORDANCE_AUDIT.md) |
| Initial E1–E8 candidates | [Extension review](reports/EXTENSION_REVIEW.md) · [Completed follow-up](reports/FOLLOWUP_RESULTS.md) |
| Generated plots, units, source tables and captions | [Figure gallery](#figure-gallery) · [all figures](FIGURES.md) |
| Hypotheses, rivals and decisive outcomes | [Eight candidate cards](CANDIDATE_HYPOTHESES.md) · [A22/A23 derivation](reports/RQ_DERIVATION.md) |
| Contributions to earlier RQs after strict review | [Integration review](reports/RQ_INTEGRATION_REVIEW.md) · [cross-article review](../../docs/audits/2026-10-01-cross-article-rq-review/README.md) |
| E5 public datasets, executed pilot and refined candidate | [External feasibility and results](reports/E5_EXTERNAL_FEASIBILITY.md) |
| Source paper, annotations and original plan | [Source synthesis](SOURCE_SYNTHESIS.md) · [analysis plan](ANALYSIS_TRIAL_PLAN.md) · [repository context](REPOSITORY_CONTEXT.md) |
| Data, environments, run order and verification | [Datasets](DATASETS.md) · [execution guide](EXECUTION.md) |

</details>

<a id="figure-gallery"></a>

### Study figures

| Phase | Figures and comparisons | Download |
|---|---|---|
| 1–2 | [10–12](FIGURES.md#figure-10-interferon-and-transition-markers-in-human-at2-cells) · Human AT2 coexpression, influenza and day-14 perturbations | [PDF · original](../../analysis/research/runs/nb3_gallery_v4/Nb3_phase1_2.pdf) |
| 3–4 | [13](FIGURES.md#figure-13-epithelial-transition-scores-and-fibroblast-rna) · Growth matching · [14](FIGURES.md#figure-14-at2-cells-near-cthrc1-positive-fibroblasts) · Human lesions · [15](FIGURES.md#figure-15-sensitivity-of-the-spatial-association) · Distance sensitivity | [PDF · original](../../analysis/research/runs/nb3_gallery34_v1/Nb3_phase3_4.pdf) |
| 5–7 | [16](FIGURES.md#figure-16-chromatin-near-slc34a2-and-matched-gene-expression) · Chromatin · [17](FIGURES.md#figure-17-epithelial-and-fibroblast-programs-during-injury-recovery) · Recovery · [18](FIGURES.md#figure-18-neighboring-fibroblast-rna-and-epithelial-programs) · Mouse sections · [19](FIGURES.md#figure-19-gastric-rna-across-autophagy-and-stress-perturbations) · Autophagy and stress | [PDF · original](../../analysis/research/runs/nb3_gallery57_v1/Nb3_phase5_7.pdf) |

**Figure 12. Alveolar and gastric marker responses.** *Becn1* targeting increased gastric markers while the broader NKX2-1-linked expression difference was close to zero. *Slc34a2* targeting showed a larger decrease in linked genes with a small decrease in gastric markers.

[![AT2-linked gene contrasts and separate marker profiles](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F12_binding.png)](FIGURES.md#figure-12-nkx2-1-linked-expression-and-epithelial-markers)

**Figure 16. Chromatin and linked RNA.** Of 349 matched genes, 86 were linked to sites meeting the accessibility-loss criterion after *Nkx2-1* deletion. The additional RNA decrease in that subset was much smaller after *Slc34a2* targeting than after *Nkx2-1* targeting.

[![AT2 chromatin at Slc34a2 and RNA contrasts for genes grouped by accessibility change](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F16_chromatin.png)](FIGURES.md#figure-16-chromatin-near-slc34a2-and-matched-gene-expression)

**Figure 17. Recovery after lung injury.** The four panels follow separate epithelial and fibroblast programs. Each time point summarizes different samples, so the curves cannot trace a single cell through repair.

[![AT2, transitional epithelial, remodeling fibroblast and resident fibroblast RNA across injury time points](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F17_time.png)](FIGURES.md#figure-17-epithelial-and-fibroblast-programs-during-injury-recovery)

**Figure 19. Gastric RNA across 11 perturbations.** All four gastric markers rose with *Becn1* targeting. The other selected autophagy perturbations showed much smaller changes. Editing efficiency and survival could contribute to the difference.

[![Gastric markers, stress panels and chromatin-linked expression differences across eleven targets](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F19_autophagy.png)](FIGURES.md#figure-19-gastric-rna-across-autophagy-and-stress-perturbations)

<details>
<summary>Original figures and external E5 pilot</summary>

The [original 11-page atlas](figures/Nb3_complete_figure_atlas_v2.pdf) and [external E5 figure](../../analysis/research/runs/nb3_standard_d_v1/Nb3_F09_E5_external_pilot.pdf) remain available. The [full gallery](FIGURES.md) includes 300 dpi PNG, PDF and SVG formats.

| Browse by biological question | Figures |
|---|---|
| [Growth and reconstruction](FIGURES.md#figure-1-imaging-reconstruction-across-focal-perturbations) | F01 imaging · F02 concordance · S01 QC |
| [Epithelial identity and niche response](FIGURES.md#figure-4-epithelial-identity-and-paired-fibroblast-responses) | F03 panels · F04 paired niche · F07 sensitivity · S03 depth/influence |
| [Transition, homeostasis and pathways](FIGURES.md#figure-5-candidate-state-patterns-and-component-activities) | F05 candidates · F08 Hallmarks · S02 source components |
| [Receptor context](FIGURES.md#figure-6-receptor-expression-and-growth-context) | F06 expression and growth |
| [External E5 epithelial-response pilot](FIGURES.md#figure-9-external-e5-epithelial-response-pilot) | F09 receptor response, inflammatory genes and AT2 coverage |

</details>

<a id="identifier-guide"></a>

### Study and analysis identifiers

| Label | Meaning |
|---|---|
| Nb3 | Nabhan 2026 reproduction and extension package |
| Paper figures and Tables S1–S7 | Published source evidence |
| Nb3 F01–F09 and S01–S03 | Original analyses and external E5 pilot |
| Nb3 F10–F19 | Exploratory analyses in Phases 1–7 |
| E1–E8 | Earlier article candidates |
| Q1–Q8 | Reading questions examined across Phases 1–7 |
| A22 and A23 | Repository questions on fibroblast chemokines and alveolar phosphate homeostasis |

<a id="question-literature-and-visual-companions"></a>

### Related literature and hypotheses

- [A22 · Epithelial identity and fibroblast chemokine output](../../RQ_Specified/A22_epithelial_identity_niche_response/LITERATURE_CONTEXT.md)
- [A23 · Phosphate homeostasis and transitional states](../../RQ_Specified/Retired/A23_slc34a2_transition_homeostasis/LITERATURE_CONTEXT.md)
- [A9 · Published premises, proposed increment and hypothesis schematic](../../docs/research_dossiers/literature_context_2026-10-03/A9.md)

<a id="additional-display-archive"></a>

### Supplementary figures

[Approved public-data portfolio figures](portfolio_figures_20261113/README.md) (13 November 2026). Existing results and inference limits are unchanged.
