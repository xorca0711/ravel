# AT2 identity and its niche — literature and public-data decisions

**22 December 2026 · Nb3 reading note.** [Proposed comparisons and decision rules](../DIALOGUE_ANALYSIS_PLAN.md) · [Original source eligibility](CONTEXT_ELIGIBILITY.md). This targeted review updates the options for this article. It does not modify registered hypotheses or certify novelty.

## Update after analysis on 22 December 2026

The [measured results](DIALOGUE_RESULTS.md) now supersede the preliminary availability notes below for Phases 1 and 2. The [Little workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8096971.1/41467_2021_22817_MOESM4_ESM.xlsx), Sheet1, columns A–G, supplies the reported category, assigned gene and TSS distance. We used the archived GSE307112 count extract after checksum verification. All 16 filtered Reyfman libraries matched the author annotations. The mouse comparison uses 25 labelled GSE262927 samples.

An additional source search used `Habermann GSE135893 overlap Reyfman explant donor samples Northwestern Vanderbilt tissue dataset fibrosis single cell 2020 GSE122960 samples`. The [Habermann publication](https://doi.org/10.1126/sciadv.aba1972) discusses Reyfman in its comparison to published studies. The deposited [Habermann file set](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893) and [Reyfman labels](../../../docs/roadmap_runs/2026-09-27-followthrough/inputs/GSE122960_author_meta.tsv.gz) have different identifiers. The [overlap check](../../../analysis/research/runs/nb3_audit_v1/habermann.tsv) cannot certify donor independence. Treat Habermann as a second context.

## What the human tissue comparison adds

[Phases 3 and 4](PHASE34_RESULTS.md) connect Q4 and Q7 through CTHRC1. In the screen, a smaller association remained after matching organoid number and size. In the [Vannan study](https://www.nature.com/articles/s41588-025-02080-x), the within-field RNA comparison depended on relative distance and tissue selection. The data leave open whether a shared feature of damaged tissue produces the pattern. Distinguishing that explanation from a return effect on intact AT2 cells requires a verified recipient identity and temporal order. The [source refresh and design](PHASE34_DESIGN.md) record the literature and data decisions. Q8 still needs regional staining in the same organoids.

## Extension literature and observations · 23 December 2026

The three plans record the primary studies, search terms and accession roles. [Q6](Q6_PLAN.md) compares the binding and accessibility evidence with the phosphate and lung adenocarcinoma precedents. [Q7](Q7_PLAN.md) asks whether recovery and spatial patterns fit persistent coupling of epithelial and fibroblast responses. [Q1](Q1_PLAN.md) compares developmental Beclin evidence with autophagy, endosomal and stress alternatives.

The [observations](PHASE57_RESULTS.md) narrow each interpretation. The *Slc34a2* RNA contrast is modest, spatial associations vary between sections and similar chromatin-linked changes do not predict a shared gastric response. The screen is reused across Q6 and Q1. The two human metadata checks add no independent validation.

## Published starting point

[Nabhan et al., PNAS 2026](https://doi.org/10.1073/pnas.2606113123) report per-well profiles in Figs. 3–4, human AT2 clusters in S6, a perturbation-associated component in S7F, and mouse spatial distributions in Fig. 5 and S9. S10 reuses Toth data. The organoids pair mouse epithelium with human fibroblasts. They lack immune cells and may miss species-specific signals. The Discussion's contact-dependent interpretation and the Results' local paracrine model can both produce short-range associations. Spatial enrichment alone cannot adjudicate them.

| Primary work and inspected location | Consequence for the analysis |
|---|---|
| [Choi et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7487779/), chronic IL-1β and differentiation results, Fig. 7. [Sawhney et al. 2025](https://www.nature.com/articles/s41467-025-64224-1), Fig. 7h–i and defender-state discussion. | An inflammatory transition can stall, but IFN-rich and regenerative AT2 states can also segregate. The concrete question is whether those programs coincide in individual adult human AT2 cells. A change in cell abundance is a separate result. |
| [Lu et al. 2026](https://doi.org/10.1016/j.stem.2025.12.005), Summary and postviral T-cell retention results. [Major et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/mid/EMS86540/), recovery-phase IFN and epithelial repair experiments. | Lu links KRT5-positive cells to T-cell retention and IFN-γ to impaired airway secretory cell-mediated repair. Major examined type I/III IFN in a different setting. Neither demonstrates that IFN-γ produced the organoid signature. |
| [Baez Vazquez et al., bioRxiv, 12 June 2026](https://doi.org/10.64898/2026.06.10.731366), abstract and IFN-I priming results. **Preprint.** | A counterexample to interpreting all interferon RNA as failed repair. ISG-high Sca-1-positive mouse AT2 cells exhibited more proliferative and organoid-forming capacity, and responded to macrophage OSM. Distinguish IFN class, timing, cell type and endpoint. The OSM catalog entry below is a separate study. |
| [Yeganeh et al. 2019](https://www.jci.org/articles/view/127307/figure/9), Fig. 9. [Toth et al. 2023](https://www.nature.com/articles/s41467-023-44184-0), Figs. 1H–M, 7–9. | Developmental *Becn1* loss reduced NKX2-1 staining. In a different model Toth found peripheral proliferation, mixed central epithelium and Krt8-positive clones following *Nkx2-1* loss. These motivate comparisons in adult organoids. They do not establish mediation by NKX2-1 or where mutant AT1 differentiation occurs. |
| [Little et al. 2021](https://www.nature.com/articles/s41467-021-22817-6), Fig. 1c–d, Supplementary Data 1 and Fig. 2. | Purified adult AT1 and AT2 nuclei show distinct and shared NKX2-1 occupancy. The short-term deletion assay measures accessibility. The binding map can define an external comparator, but transcriptional direction still needs evidence. Check promoter and gene links before using the supplement. |
| [Lv et al. 2023](https://pubmed.ncbi.nlm.nih.gov/37139431/), Results §3.2, Figs. 3–4 as traced in the [A23 review](../../../docs/research_dossiers/A23.md). [Zhu et al. 2025](https://www.nature.com/articles/s41417-025-00928-2), Figs. 4F–N and 5. | Phosphate-linked SLC34A2 dysfunction and impaired regeneration already have experimental support. Zhu's gain-of-function result involves A549 and H1299 cancer cells. Ask if an NKX2-1 target response is detectable in normal AT2-derived cultures. A stronger claim needs direct tests of both directions. |
| [Hoffman et al. 2025](https://www.nature.com/articles/s41467-025-63735-1), Fig. 6d–g. [Tsukui et al. 2024](https://www.nature.com/articles/s41586-024-07660-1), Fig. 3. | Intermediate epithelial conditioned medium induced fibroblast *Cthrc1*, attenuated with ALK5 inhibition. Lineage tracing also supports fibroblast state changes. Bulk induction could include selection of an existing population. Neither result assigns the mechanism in this screen. |
| [Nabhan et al. 2018](https://pubmed.ncbi.nlm.nih.gov/29420258/), Wnt niche results. [Wang et al. 2023](https://www.jci.org/articles/view/165612), Fig. 5C–E and proposed Fig. 8 model. [Cardoso et al. 2026](https://www.nature.com/articles/s41586-026-10399-6), AREG–EGFR / tenascin–TLR4 results in early tumorigenesis. | The reverse pathway is plausible. Persistent fibroblasts can sustain transitional epithelium, and an oncogenic epithelial–stromal–immune circuit already exists. The unresolved question concerns **neighboring intact cells after focal loss of identity**, not the general existence of niche feedback. |
| [Vannan et al. 2025](https://www.nature.com/articles/s41588-025-02080-x), Figs. 3b,d and 4, Extended Data 7–9. | The spatial study already links CTHRC1/FAP fibroblasts with abnormal KRT5-negative/KRT17-positive epithelium. A useful extension asks whether less abnormal neighboring epithelium differs at comparable remodeling severity. A repeat map of the reported niche is source reproduction. |

## Repository observation

Read [current marker findings](FOLLOWUP_RESULTS.md), [the S5 audit](CONCORDANCE_AUDIT.md) and [candidate decisions](RQ_DERIVATION.md) alongside [A1](../../../RQ_Specified/Retired/A1_transitional_epithelial_state_distinction/README.md), [A8](../../../RQ_Specified/Retired/A8_maturation_component_at1_contribution/README.md), [A22](../../../RQ_Specified/A22_epithelial_identity_niche_response/README.md) and [A23](../../../RQ_Specified/Retired/A23_slc34a2_transition_homeostasis/README.md). The original [E2 contrasts](EXTENSION_REVIEW.md) separate IFN-high *Csnk2a1* from hypoxia-high *Nkx2-1*. The records do not show which cells express both. A22 and A23 retain their negative or mixed external checks.

## What this question could add

The first comparison estimates within-donor coexpression. The second asks whether independent transcriptional targets move beyond the markers that prompted the hypothesis. The third compares neighboring epithelial cells within similar tissue architecture. These are distinct from ordering cells in pseudotime, refitting the broad organoid growth predictor or assigning causal feedback from paired signatures.

## Current hypothesis and rival

An IFN-associated response may accompany a transitional program in the same cells, or separate populations may contribute both programs to a well. Detection depth can create false overlap. In the spatial comparison, shared injury and shifting cell composition compete with local communication. An AT2-only label may omit the cells that lost identity most strongly.

## What the comparison would teach

See the [analysis plan](../DIALOGUE_ANALYSIS_PLAN.md) for the primary estimand and mixed or unsupported outcomes. Inspect source support in this order.

| Source | Evidence available and boundary |
|---|---|
| [Reyfman GSE122960](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE122960) | The [A13 label export record](../../../docs/roadmap_runs/2026-09-27-followthrough/A13_external_coverage_results.json) resolves an annotation lead absent from the article-local inventory. It does not supply Nabhan's AT2 subcluster assignments. The [prior coverage table](../../../docs/roadmap_runs/2026-09-27-followthrough/A13_external_subject_coverage.csv) ranges from 25 AT2 cells in IPF 2 to 4,197 in Donor 7. Do not weight biological evidence by cell count. |
| [GSE135893](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135893) and [GSE262927](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE262927) | Local matrix/metadata paths exist for the human fibrosis and mouse influenza cohorts. Verify versions and unit keys under the new contract. Both were used elsewhere in Ravel. See [Cardoso trials](../../gate2_05_cardoso_2026/trials/README.md) and [Niethamer](../../gate1_01_niethamer_2025/README.md). |
| [GSE307112](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307112), [GSE307128](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307128), [GSE215824](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215824) | [Local count and imaging inventory](../DATASETS.md) and [GEO audit](CONTEXT_ELIGIBILITY.md). Mouse spatial blocks 8/16 and 10/15 require identity reconciliation before genotype inference. The eight Toth libraries include five RNA and three ATAC libraries. |
| [GSE295269](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE295269) | Perinatal Cebpa WT/Fl and Fl/Fl libraries. The four GSMs do not prove independent animals or provide a matched adult recovery series. Use only for age-specific context after resolving lineage and pool keys. |
| [GSE237155](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237155) and [GSE291698](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE291698) | The former catalogs an immune-cell experiment at day 14. It cannot locate AT2 cells next to pods. The latter lists day-2 OSM/influenza lung data, four GEX and four HTO records. The eight records do not count as eight animals. |
| [GSE250346](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE250346) | Phase 4 used the corrected August 2024 RDS after reviewing the correction notice. The [probe inventory](../../../analysis/research/runs/nb3_xenium_keys_v2/probes.tsv) and [core linkage](../../../analysis/research/runs/nb3_xenium_extract_v1/crosswalk.tsv) support an annotated within-donor comparison. The [exclusion table](../../../analysis/research/runs/nb3_xenium_extract_v1/inclusion.tsv) preserves merged captures and overlapping annotations as exclusions. |

## Hypothesis schematic

```text
Individual epithelial cell      Same organoid well         Tissue neighborhood
IFN and transition RNA          mouse AT2 perturbation     abnormal epithelium
  | same cell or mixture?         | human stromal RNA        | nearby stroma and immune cells
  v                               v                          v
donor-resolved overlap          area-matched contrasts     epithelial gradient outside lesion

Proposed return path: altered niche -> reduced repair by intact neighbors
Missing: independent cell identity, selective perturbation and linked later output
```

## Next literature check

Search date **22 December 2026**. Web search covered indexed primary articles, PubMed/PMC, journal sites and GEO. Emphasis on 2025–26 with no date filter on precedents. The paper and supplement were read directly. Prior full-text or figure-specific readings in this discussion were reused, including Toth, Zhu and Wang. Additional studies and accessions were checked at the cited indexed Results, figure-caption, abstract or catalog level. Direct GEO HTML requests returned browser challenges for several records. Local archived SOFT summaries and indexed catalog entries are distinguished above. No new matrix was downloaded. This is a targeted review, not a systematic search.

Representative queries actually used, including searches that did not establish a match:

- `NKX2-1 ChIP-seq adult mouse AT2 specific occupancy AT2 lung alveolar epithelial sorted AT2 Nkx2-1 deletion binding sites dataset GEO Little chromatin adult lung epithelial AT2 CUT RUN`
- `"GSE122960" AT2 cells ISG IFN responses coexpression "KRT8" transitional cells human interstitial lung disease IFIT1 ISG15 AT2 IPF 2025 2026`
- `interferon stimulated AT2 KRT8 CLDN4 AT2 defender IFN response differentiation single cell 2026 IPF human co-expression interferon-stimulated AT2 transitional epithelial cells`
- `"Image-based spatial transcriptomics" fibrosis alveolar AT2 KRT5 CTHRC1 "Fig." 2024 2025 single cell distal lung remodeling niches Habermann KRT8 spatial niche xenium Nature authors`
- `"Interferon" "alveolar" Krt8 suppresses repair IFN epithelial proliferation Major 2020 IFN lambda lung Fig influenza type I type III`
- `"GSE291698" "Samples" "Osm" mouse lung totalSeq hashtag GSM WT PBS days time scRNA-seq`
- `site:ncbi.nlm.nih.gov/geo GSE307351 GSE307128 Nabhan Visium block GSE307112 filenames`
- `"Nkx2-1" Tfcp2l1 KO lung Toth single cell adult Nkx2-1 KO "GSE" whole lung GSE215824 GSE progenitor AEP single-cell 2023`
- `"SLC34A2" "phosphate" "Lv" repair alveolar regeneration PF acute lung epithelial dysfunction AT2 2023 PMID 37139431 fibroblasts data TRIB3 AT2 SLC34A2`
- `2025 2026 CTHRC1 myofibroblast inhibition AT2 differentiation alveolar regeneration signaling damage Krt8 fibroblast niche causal support after injury opposing mouse lineage`
- `"Mapping the dialogue" "Nabhan" "Correction" or retraction pnas 2606113123 2026 publication month`

Backward checks used the Nabhan references and supplements. Forward coverage was limited to keyword searches for subsequent and contrary results. No complete citing-paper index or comprehensive corrections review was performed. Before fixing a new numerical comparison, verify the latest versions and notices, read the complete methods of the selected comparator, obtain the annotation provenance and confirm the exact gene and donor overlap. Do not infer novelty from this search.
