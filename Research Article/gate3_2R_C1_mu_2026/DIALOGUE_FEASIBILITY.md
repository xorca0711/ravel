# Mu et al. · Five phases for the eight questions

**Mu26-P01 · Proposed execution order · 27 December 2026**

[Mu et al., Nature Aging](https://www.nature.com/articles/s43587-026-01175-2) · [Existing estimates](RESULTS.md) · [Prior source decisions](CLOSEOUT.md) · [Receipts](EVIDENCE.md) · [Biological context](LITERATURE_CONTEXT.md)

**Start with the lung measurements in Fig. 7f.** They extend an existing transfer comparison using one workbook. Then assess blood reconstitution before processing sequencing reads. The main molecular question is whether two histone marks and chromatin accessibility implicate the same inflammatory loci.

The organizing question is how the inflammatory history of a blood stem cell might affect its descendants and distant tissues. The experiments measure parts of that process in different animals. Q1–Q8 retain their reading order. Phases 1–5 below describe the proposed extension. The earlier [S0–S6 plan](ANALYSIS_PLAN.md) and its records keep their original identifiers.

## Execution order

| Phase | Questions | First input | Deliverable and decision |
|---|---|---|---|
| [1 · Lung structure](#phase-1-lung-structure) | Q8 | Fig. 7f and the existing endurance comparison | Four group estimates. Does the lineage pattern extend to another organ? |
| [2 · Blood regeneration](#phase-2-blood-regeneration) | Q4, Q6 with Q1 as context | ED2a–c and the existing recall results | Donor contribution by time and transplant stage. How long is the advantage visible? |
| [3 · Shared regulatory regions](#phase-3-shared-regulatory-regions) | Q2, Q3 | Aged HSC bulk ATAC, H3K18la and H3K4me3 | Assay-specific estimates at common promoters. Do the marks converge beyond background accessibility? |
| [4 · Progenitor composition](#phase-4-progenitor-composition) | Q5 | Lineage-negative marrow fragments and existing blood counts | Cell proportions and within-state accessibility in each deposited sample. How much changes after reweighting? |
| [5 · Recipient response](#phase-5-recipient-response) | Q7 and synthesis of Q1–Q8 | Figs. 4–6 and the completed comparisons | An evidence table separating donor effects, recipient inflammation and unmeasured recipient memory. |

**Starting evidence.** Reuse [S1–S4](RESULTS.md) for Q1 recall, Q5 blood counts, Q7 transfer and blockade, Q8 endurance and the four HSC RNA libraries. Do not rerun those analyses to populate a new figure. The publication and prior results were visible before planning. No new biological estimates have been made.

**Dependencies.** Phases 1 and 2 can proceed separately. Check sequencing identities and resource requirements during the workbook work. Phases 3 and 4 use different samples and can change order if either is delayed. Finish Phase 5 with the available evidence, including inconclusive or unavailable comparisons. No phase requires a favorable result in another phase.

Before new numerical work, register and freeze the applicable [research contract](../../docs/RESEARCH_GOVERNANCE.md), verify the inputs, run preflight and use the Ravel runner. Keep exposed outcomes exploratory. The first contract should cover Fig. 7f alone, with group labels, scale checks and an explicit fallback if the two lineages use different normalization references.

## Phase 1. Lung structure

**Q8 · Does the lineage pattern extend to lung structure?**

[Existing Fig. 7b–d contrasts](../../analysis/research/runs/mu2026_s3_v1/contrasts.tsv) show an endurance difference of +26.58 minutes with myeloid transfer and +1.32 minutes with T-cell transfer (T3 minus Cre, 13 vs 12 recipients per lineage). Inverted-screen latency increased in both arms. The lung offers a distinct endpoint in the same design.

- **Primary comparison.** In [Fig. 7f](https://www.nature.com/articles/s43587-026-01175-2#Fig7), estimate the T3-minus-Cre difference in relative alveolar size within each lineage, then subtract the T-cell difference from the myeloid difference. Comparing two significance labels cannot answer this. Verify the shared scale, normalization reference and tissue aggregation first.
- **Source check.** MOESM9, Feuil1, A56:F56, G56:L56, M56:R56 and S56:X56 contain six values each in Cre-myeloid, Cre-T, T3-myeloid, T3-T order. The summary columns AB:AE use a different order. Keep the named groups and compare against the displayed summaries. Do not treat fields as mice or assume independent donor preparations. Without the nesting key report descriptive contrasts and individual values only.
- **Decision.** A more negative myeloid contrast with smaller airspaces in the T3 myeloid group would extend the endurance pattern to morphology. Similar contrasts, a reversal or sensitivity to a single value would narrow that interpretation. If scales differ by lineage, keep the within-lineage comparisons separate. Use Fig. 3j (MOESM5, A87:P87, 8/8) and Fig. 6j (MOESM8, A80:O80, 9/6) as context only. The former measures aging after marrow transplantation, the latter a four-week mixed-cell transfer. Neither is a repeat of the two-week enriched transfer.

## Phase 2. Blood regeneration

**Q4 and Q6 · How durable is the reconstitution advantage?**

[ED2](https://www.nature.com/articles/s43587-026-01175-2) MOESM11, B3:O6 and P3:AC6 contain peripheral donor percentages at 4, 8, 12 and 16 weeks (14 recipients per arm). Report each time separately. ED2b A13:B21 and A25:B34 contain primary (9/8) and secondary (9/10) recipient groups. Confirm the stage labels against the caption. Keep ED2c 7-AAD separate. A persistent contrast into the secondary transplant would support lasting regenerative performance under continued expression. A small or unstable late contrast would restrict the timing claim. No individual trajectories, paired changes, donor-cluster inference or causal cost of memory without the corresponding keys.

**Q1 provides the separate recall comparison.** Place the [early-priming contrasts](../../analysis/research/runs/mu2026_s1_v1/contrasts.tsv) beside the reconstitution panels. The cultures and recipients lack an individual link. Seeing both effects would leave open whether the same HSCs retained a memory, whether that memory cost them regenerative capacity and whether late intervention could reverse it. Reopen division-matched recall only if division histories linked to progeny become available.

## Phase 3. Shared regulatory regions

**Q2 and Q3 · Do the two histone marks implicate the same loci?**

[Fig. 8a and ED6](https://www.nature.com/articles/s43587-026-01175-2#Fig8) show pathway-level results. Different genes can produce similar enrichments. The archived [S4 review](CLOSEOUT.md) correctly held reconstruction from exported tracks. Public reads allow a separate exploratory question about **direction at shared genomic regions**, contingent on read-level qualification.

**3A · Qualify the libraries.** Reconcile the control labels, run-to-library mapping, reference build, available controls, storage and processing requirements against the [public inventory](#public-sequence-inventory). If an assay cannot be qualified, retain any interpretable single-assay results and mark dependent comparisons unavailable.

**3B · Estimate each assay separately.** Define a common mouse annotation, promoter universe and independent inflammatory gene set before inspecting signals. Check library identity, input or antibody controls, read quality, coverage and assay-specific normalization. Combine technical runs only within their documented libraries. Estimate T3–control differences separately for each mark and ATAC.

**3C · Compare eligible regions.** Compare sign and magnitude within each assay to promoters of similar baseline accessibility and coverage. Report the full eligible set and the matched subset. Show per-library sensitivity given the small groups. Keep RNA as separate gene-level context.

Concordant changes beyond those at comparable promoters would prioritize loci for later persistence studies. Discordance would argue against inferring a common locus from pathway names. Strong dependence on scaling, poor coverage or unknown controls limits interpretation. Avoid global occupancy claims, cell-level co-occupancy, mouse pairing and mediation. Recreating the authors’ exact enrichment still needs the original features, assignment rules, ranking and universe.

## Phase 4. Progenitor composition

**Q5 · Can changes in cell proportions account for the accessibility pattern?**

Start with the [S2 fraction and count estimates](../../analysis/research/runs/mu2026_s2_v1/summaries.tsv). For Fig. 8b–f, check whether each nucleus can be assigned to a source mouse. With the current release, use the two genotype files as descriptive samples. Never use nuclei or sequencing runs as independent mice.

Compare progenitor proportions in the two fragment files and check how much the apparent accessibility difference changes after giving common cell states the same weights. Repeat with alternative annotations and depth matching. Attenuation would support a mixture contribution in these samples. A residual could reflect cell state, unmeasured composition or batch. Keep this descriptive unless mouse identities can be recovered. A 10x barcode labels a nucleus, not an HSC clone.

Keep lineage-negative marrow and sorted HSC assays separate. An apparent mixture effect in the former cannot statistically adjust the latter. If annotations are unstable or a state is absent in one sample, report the coverage gap and omit that within-state comparison.

## Phase 5. Recipient response

**Q7 · How far does the evidence extend into the young recipient?**

Use the [existing transfer estimates](../../analysis/research/runs/mu2026_s3_v1/contrasts.tsv) once. Keep old versus young splenocytes (Fig. 4), prophylactic IL-1β blockade versus IgG (Fig. 5) and splenocytes from aged T3 versus Cre marrow recipients (Fig. 6) in separate rows. Add the lineage-specific outcomes from Phase 1. Distinguish final recipient, timing and endpoint in every row.

Close each of the eight questions with the measured result, remaining explanation and observation needed to distinguish it. A transferable phenotype and an IL-1β-sensitive response can coexist without demonstrating that SIRT3 acts through IL-1β. A recipient-memory analysis still requires evidence of resolution and a subsequent challenge in identified host-derived progeny. Do not join these cohorts into a mediation model.

## What each question gains

| Question | What Mu can tell us | What the comparison cannot identify |
|---|---|---|
| **Q1 · Acquisition of memory** | [S1](../../analysis/research/runs/mu2026_s1_v1/contrasts.tsv) already separates early and late priming. With no later priming, early β-glucan increased TNF by 410 pg/mL in Cre and 202 in T3 cultures. The difference also favored attenuation with later priming and for IL-6. Three values per condition, preparation identities unclear. | Fig. 1b measures cycling at one time. ED1c–d measure output after lineage-negative marrow differentiates. No division counts connect individual HSCs to the responding cells. A smaller increment may reflect which precursors were present. |
| **Q2 · H3K18la persistence** | Compare the location and direction of H3K18la differences in aged HSCs with accessibility and RNA under continued SIRT3 expression. ED6a gives pathway enrichment. | No return to baseline SIRT3, post-withdrawal measurement or matched descendants. A terminal signal cannot predict later recall here. |
| **Q3 · H3K4me3 removal** | In the same regions, ask whether H3K4me3 differences accompany H3K18la or occur at distinct promoters (ED6b). | One age and time point cannot distinguish deposition from removal. No matched α-ketoglutarate levels, KDM5B activity or turnover measurements. |
| **Q4 · Regenerative cost of memory** | ED2a–c can quantify how donor contribution changes over time and across transplant stages, alongside a separate HSC death measurement. | No HSC or clone has both a measured history of training and subsequent regenerative output at comparable activation and stress. Group averages across studies cannot supply that link. |
| **Q5 · Balanced production or a different mix of clones** | [S2](../../analysis/research/runs/mu2026_s2_v1/summaries.tsv) found a lower myeloid fraction at 24–25 months (48.68% T3 vs 66.69% Cre, 8 per group). The separate blood-count panel showed higher lymphocytes (8.44 vs 5.77 thousand/µL, 6 vs 7) with small neutrophil and monocyte differences. Fig. 8c adds progenitor composition. | Flow and blood counts are separate cohorts. Cell states do not identify clones. Neither preferential survival of balanced clones nor reprogramming of an individual HSC follows from a fraction. |
| **Q6 · Functional reversal** | Use the Q4 transplant analysis once to measure preservation through secondary transplantation. | SIRT3 was induced early. No late induction in already aged animals and no matched pre/post memory assay. A second transplant does not switch SIRT3 off. |
| **Q7 · Feedback into recipient marrow** | [S3](RESULTS.md) already separates old vs young splenocyte transfer (Fig. 4), anti-IL-1β vs IgG with old cells (Fig. 5), and the separate T3 vs Cre source comparison (Fig. 6). The recipient response includes an IL-1β-sensitive component. | Blockade began before transfer. There is no recipient HSC profile after resolution, donor-clearance measure or rechallenge of identified host progeny. These experiments cannot show recipient memory or direct mediation of the T3 effect by IL-1β. |
| **Q8 · Distant tissue repair** | Test whether the lineage difference in recipient endurance extends to relative alveolar size (Fig. 7f). Compare direction separately in Figs. 3j and 6j. | Only endpoint morphology is measured. Without comparable initial injury, a recovery series or epithelial fate measurements, reduced injury and better repair remain compatible. |

## Public sequence inventory

GEO series and sample records plus ENA read-run manifests were checked on 27 December 2026. Each link names the exact series or project. The middle column gives sample records and sequencing runs, **not independent animals**. ENA returned FASTQ paths for every listed run. Individual files were not downloaded or quality checked.

| GEO and assay | Records / runs | Product and limit |
|---|---|---|
| [GSE307123](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307123) HSC ATAC | [6 / 12](https://www.ebi.ac.uk/ena/browser/view/PRJNA1314590) | 3 + 3 mm10 bigWig tracks. Technical runs cannot increase biological replication. |
| [GSE307432](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307432) H3K18la | [4 / 4](https://www.ebi.ac.uk/ena/browser/view/PRJNA1321691) | 2 + 2 mm10 bigWigs labelled raw. |
| [GSE335257](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE335257) H3K4me3 | [6 / 6](https://www.ebi.ac.uk/ena/browser/view/PRJNA1477819) | 3 + 3 mm10 bedGraphs. Reconcile WT labels with the paper’s Cre controls. |
| [GSE307126](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307126) HSC RNA | [4 / 4](https://www.ebi.ac.uk/ena/browser/view/PRJNA1314604) | 2 + 2 count libraries. [S4](../../analysis/research/runs/mu2026_s4_rna_v1/hsc_counts.tsv) examined four respiratory genes. Transcript levels do not measure flux. |
| [GSE307908](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307908) lineage-negative snATAC | [2 / 8](https://www.ebi.ac.uk/ena/browser/view/PRJNA1327779) | One GRCm39 fragment file per genotype. Fig. 8 reports n = 3. No nucleus-to-mouse key found in these records. |
| [GSE307434](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307434) recipient muscle RNA | [8 / 8](https://www.ebi.ac.uk/ena/browser/view/PRJNA1321694) | 4 + 4 gastrocnemius libraries from aged marrow recipients. Supports a separate tissue response comparison. No lung recovery or young transfer profiles. |

**Source trace.** Used the article's data availability statement, figure captions and supplementary workbooks. For each GEO accession queried NCBI `acc.cgi` with `targ=self` and `targ=all`, `form=text`, `view=full`. For each BioProject queried ENA `portal/api/filereport` with `result=read_run`, TSV fields `run_accession,experiment_accession,sample_accession,sample_title,fastq_bytes,fastq_ftp`. Rerun and freeze the manifests, download checksums, reference builds, analysis decisions and unit map in a versioned contract before any new numerical work.

## Lessons from earlier articles

- [Divekar](../gate3_2R_N2_divekar_2026/DIALOGUE_RESULTS.md) followed individual genomic intervals. Its [skin comparison](../gate3_2R_N2_divekar_2026/DIALOGUE_SKIN.md) still lacked a matched challenge after healing. That is the distinction between shared loci and persistence in Q2–3.
- [Pestal](../gate3_2R_B2_pestal_2025/EXTENSION_RESULTS.md) showed how accessibility matching changed both overlap estimates and eligible sites. Use both comparisons here, retaining unmatched regions and uncertainty.
- [Nabhan](../gate2_N2_nabhan_2026/README.md) separated epithelial and stromal recovery from cell fate. A smaller alveolar space in Mu cannot establish AT2-to-AT1 maturation.
