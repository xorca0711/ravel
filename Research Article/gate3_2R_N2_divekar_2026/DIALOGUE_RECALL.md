# Does a history of skin inflammation change the next response?

**Di26-P01 · Phase 8D and Phase 9B · 27 December 2026 · Exploratory analyses**

[Phase 10 follow-up](DIALOGUE_TEN.md) evaluates how cell labels transfer across sites, examines treated skin compartments, benchmarks the mouse ATAC observation and bounds the overlap between clinical response and lack of documented barrier normalization.

[Figures 20–21](../../analysis/research/runs/dv26_recallplates_v1/Di26_recall.pdf) · [Design and literature](DIALOGUE_RECALL_PLAN.md) · [Previous skin results](DIALOGUE_NINE.md) · [Clinical source review](DIALOGUE_RELAPSE.md) · [Evidence](#evidence)

**Wounding raised Wtap RNA in both mouse groups. The evidence for a different response after prior inflammation was weak.** Relative accessibility near Wtap was higher at day 30, although that difference did not persist consistently at day 180. In humans, a clinically clear biopsy site could relapse soon afterwards. The available clinical table cannot say whether the people who relapsed had a different WTAP profile.

| Question | Analysis completed | Still needed |
|---|---|---|
| 8D · Is there a response to a common injury that depends on prior inflammation? | Mouse epidermal stem-cell RNA before and after wounding, plus separate accessibility measurements | Matched human skin after recovery and rechallenge, with WTAP activity and functional barrier recovery |
| 9B · Is WTAP in healed skin associated with later local recurrence? | Human clinical outcomes, group overlap and sensitivity to which people are compared | Expression by cell type linked to each remission biopsy and subsequent local outcome |

These are different studies. A mouse wound, spontaneous recurrence at a human biopsy site and a controlled challenge after human skin recovery answer different questions.

## 8D · A response to injury can be shared across histories

![Wtap expression after wounding, baseline sensitivity and ATAC ranks](../../analysis/research/runs/dv26_recallplates_v1/Di26_F20.png)

[Naik et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5808576/) showed faster repair after prior skin inflammation. We asked a narrower question using the same study. Did the Wtap RNA response at the wound edge differ between post-inflammatory and control epidermal stem-cell preparations? At each stage we compared log₂ of one plus the mean normalized count. The history effect on response subtracts the difference present before wounding on day 30. Each group has two deposited RNA libraries per stage. Mouse identities and longitudinal pairing are unresolved.

| Wtap change, log₂ | Control | Post-inflammatory | Difference in changes | Alternative baseline 1 / 2 | Library combination range |
|---|---:|---:|---:|---:|---:|
| 6 h vs day 30 | +0.591 | +0.602 | +0.011 | −0.194 / +0.205 | −0.244 to +0.253 |
| 12 h vs day 30 | +0.590 | +0.428 | −0.162 | −0.368 / +0.032 | −0.485 to +0.148 |

**Why the baseline matters.** At 12 h the post-inflammatory group had lower Wtap RNA in every direct comparison of one library from each group. The range was −0.251 to −0.017 log₂. The stronger question concerns how much each group changed from its own baseline. The two baseline alternatives give different signs at both times. Both alternatives use a single library per history and retain the [sex-marker discrepancy](../gate4M_01_naik_2017/S4B_RESULTS_V1.md). No library was relabelled or dropped. Total-count scaling gives −0.095 and −0.296 log₂. The sensitivity ranges illustrate dependence on the deposited libraries. They are not confidence intervals.

**A separate chromatin observation.** In the same study's pooled ATAC libraries, the post-inflammatory minus control difference in percentile rank around the annotated Wtap boundary reversed direction between day 6 and day 30. Both widths cover the same region.

| ATAC window | Day 6 | Day 30 | Day 180 |
|---|---:|---:|---:|
| ±1 kb | −1.72 | +3.61 | −0.58 |
| ±2 kb | −2.13 | +4.72 | −1.32 |

Values are percentage points within the [S6C window universe](../gate4M_01_naik_2017/S6C_RESULTS_V1.md). All library combinations favored a higher rank at day 30 in both windows. Both day 180 ranges included zero. Day 30 RNA differed by just +0.029 log₂. This is a reason to examine the locus during recovery. The ranks do not measure absolute accessibility, promoter activity or DNA methylation. The assays cannot be linked in the same cell. A day 30 difference alone gives no evidence that it caused the subsequent RNA response.

**Differentiation and inflammatory context.** Krt1 fell less after prior inflammation at 6 and 12 h. Both baseline alternatives retained that direction, although the full library ranges included zero. S100a9 had a large positive estimate at each time with substantial library sensitivity. Aim2 changed direction between times, with a negative 12 h contrast across the library combinations. Mettl3 changed sign with normalization at both times. All seven Flg identifiers failed the joint baseline and wound expression rule at both comparisons. A missing usable Flg RNA contrast cannot be interpreted as normal filaggrin or barrier recovery.

## 9B · Which clinical comparisons are supported?

![Follow-up intervals and participant overlap for overall severity scores](../../analysis/research/runs/dv26_recallplates_v1/Di26_F21.png)

[Table I and Fig. 1 of the 2025 relapse study](https://www.sciencedirect.com/science/article/pii/S0091674925006864) supplied 24 clinically clear former lesion sites. Two participants discontinued with ambiguous outcomes. Of 22 evaluable people, 13 reported a local relapse within eight weeks. Five did so in the first week, five in the second and three later. These are published data, re-tabulated here. Early events make residual inflammation at sampling particularly relevant. Nine people without a reported event over eight weeks cannot be classified as permanently recovered.

Overall severity at sampling was similar by median. Relapsers and nonrelapsers had EASI medians of 1.2 and 1.8 and SCORAD medians of 17.4 and 17.7. Eight of 13 relapsers and two of nine nonrelapsers were female. Eleven of 13 and six of nine had received topical steroids. The other treatment was phototherapy with a different interval to biopsy.

**What changes when eligibility narrows?** Each cell below gives the fraction of cross-outcome comparisons with a higher score in the person who later relapsed, with half credit for ties. Parentheses give the range after dropping one person at a time.

| Comparison | People with / without relapse | Pairs | EASI | SCORAD |
|---|---:|---:|---:|---:|
| All evaluable | 13 / 9 | 117 | 0.415 (0.366–0.457) | 0.521 (0.462–0.577) |
| Same therapy and sex | 12 / 9 | 33 | 0.500 (0.431–0.569) | 0.606 (0.500–0.690) |
| Same therapy and sex, cubital fossa only | 9 / 6 | 26 | 0.365 (0.250–0.432) | 0.538 (0.429–0.636) |

People contribute to multiple pairs. Larger strata contribute more comparisons. One female participant treated with phototherapy had no comparable nonrelapser. Restricting by site changes the people represented again. The two severity measures do not give a consistent ranking of the groups. The table cannot justify assuming equal local inflammation or excluding severity as an explanation.

**What remains unavailable.** The study reports higher keratinocyte CCL27 and lymphocyte IL13 before relapse in Figs. 3C and 5B. These are published observations. The data statement describes a planned EGA upload. No verified accession or authorized cell-by-biopsy matrix was found in the [access review](DIALOGUE_RELAPSE.md). An individual WTAP contrast, its relationship to local inflammation and prediction of recurrence all remain unestimated. The active-lesion atlas cannot be joined to these people. The clinical comparison supplies neither a WTAP measurement nor an independent replication of the paper.

## A narrower hypothesis

The question linking inflammation, WTAP, differentiation and recurrence gives a research direction. Its first test is whether the **difference between cell states survives clinical recovery**. [Phase 9A](DIALOGUE_NINE.md) found a more positive lesional WTAP RNA contrast in KC5 than KC4 in six of six eligible people. In four people with comparable sequencing depth the median KC5 change was close to zero. A uniform WTAP increase is a poor description of that observation.

> In people with atopic dermatitis, after a lesion has clinically cleared, the difference in WTAP RNA between granular states KC5 and KC4 will remain more positive at the former lesion than at a matched, continuously uninvolved site in the same person, even at comparable local inflammatory activity.

- **First test.** Track the same participants and comparable sites from active disease through clearance. Verify that both granular states can be identified independently of WTAP at both visits. Compute KC5 minus KC4 within each site on the same log₂(1 + CPM) scale as 9A. Subtract the uninvolved-site value within each person. Inspect both state components, capture depth, state abundance, sampling depth, treatment and residual local inflammation. Two state labels do not establish a differentiation trajectory.
- **What would change the interpretation?** Reproducible convergence at clearance despite adequate precision would weaken the persistence prediction. A difference confined to sites with ongoing local inflammation would favor continued signaling. A positive contrast after these checks would justify testing whether it precedes impaired barrier recovery. It would still be an association.
- **Follow-up.** Link the pre-existing contrast to time to local relapse in the same people. Separately, assess barrier recovery after a comparable challenge with filaggrin protein and permeability readouts. An association before relapse would not establish a causal effect of WTAP. To ask whether WTAP helps establish the state, distinguish changes in its activity during the initial inflammatory episode from those during recovery. A role during establishment remains possible even with little difference in Wtap RNA upon rechallenge.

The immediate 9B data need is the de-identified ExL key, follow-up, therapy, site, cell labels, captured counts and totals for keratinocyte WTAP, FLG, KRT1 and CCL27 and lymphocyte IL13. Subject to access and quality checks these could support a **between-person** relapse comparison. Testing the within-person persistence hypothesis additionally requires paired uninvolved tissue and validated states. The available clinical table supplies neither comparison on its own.

## Evidence

An independent arithmetic check against the [per-library normalized RNA values](../../analysis/research/runs/naik2017_s4_recall_description_v1/gene_values.tsv.gz) reproduced all 26 response rows, both baseline alternatives and the library extrema. Direct enumeration of the clinical table reproduced all six pair fractions and the participant-deletion ranges. These checks reuse the same biological samples.

[Plan and input reconstruction](DIALOGUE_RECALL_PLAN.md) · [Numerical contract](Di26.recall_v1.json) · [Script](dialogue_recall.py) · [Receipt](../../analysis/research/runs/dv26_recall_v1/receipt.json)

- Mouse [stage differences](../../analysis/research/runs/dv26_recall_v1/rna.tsv), [response sensitivity](../../analysis/research/runs/dv26_recall_v1/response.tsv) and [ATAC windows](../../analysis/research/runs/dv26_recall_v1/accessibility.tsv). All versions and flags retained.
- Human [follow-up](../../analysis/research/runs/dv26_recall_v1/followup.tsv), [clinical summaries](../../analysis/research/runs/dv26_recall_v1/clinical.tsv), [strata](../../analysis/research/runs/dv26_recall_v1/overlap.tsv) and [pair comparisons](../../analysis/research/runs/dv26_recall_v1/comparisons.tsv). Only aggregate results are tracked.
- [Display contract](Di26.recallplates_v1.json) · [Renderer](dialogue_recall_plates.py) · [Receipt](../../analysis/research/runs/dv26_recallplates_v1/receipt.json) · [Gallery](DIALOGUE_FIGURES.md). Both analyses reuse exposed sources. Scientific acceptance is unassessed.
