# Why does WTAP look different in lesional skin?

**Di26-P01 · 26 December 2026 · Exploratory follow-up to [Phases 8A–C](DIALOGUE_SKIN.md)**

[Figure 16](../../analysis/research/runs/dv26_tanplot_v1/Di26_F16.pdf) · [Design and exposure record](DIALOGUE_TAN_PLAN.md) · [Evidence by question](DIALOGUE_RESULTS.md)

**Follow-up on 27 December.** The relative KC5 contrast persisted among matched donors. Its absolute increase was sensitive to donor inclusion. [Phase 9 results](DIALOGUE_NINE.md) · [Clinical source review](DIALOGUE_RELAPSE.md) · [Figures 17–19](../../analysis/research/runs/dv26_nineplates_v2/Di26_Phase9.pdf)

**The positive bulk signal is reproducible in the same tissue data used by Tan et al.** It survives donor and visit matching. In the Phase 8A atlas, WTAP RNA is lower in most paired keratinocyte samples. Giving each cell equal weight can reverse the direction of the *detection percentage* within that atlas, while the difference in *mean captured molecules per cell* remains negative. A residual difference between cohorts remains unexplained.

![WTAP by skin source, cell weighting and differentiation state](../../analysis/research/runs/dv26_tanplot_v1/Di26_F16.png)

## What the studies measured

[Tan et al., Fig. 2e–f and j–n](https://www.jidonline.org/article/S0022202X23031135/pdf#page=3) show both bulk and single-cell comparisons. The [Results](https://www.jidonline.org/article/S0022202X23031135/pdf#page=4) include higher WTAP in lesional (LS) than nonlesional (NL) skin. That rules out a simple explanation based solely on using healthy controls. Their experiments manipulating WTAP in cultured cells address a different question from whether naturally varying WTAP RNA tracks a lesion in another cohort.

| Comparison | Unit and outcome | Result |
|---|---|---|
| GSE193309, Tan Fig. 2e | 111 LS and 116 NL whole-skin biopsies. Difference of median log₂(1 + TMM-normalized count) | +0.280 |
| Same study, matched dates | 59 matched visits in 27 people. Median of donor-average LS − NL differences | +0.279, positive in 22/27 |
| GSE147424, Tan Fig. 2n source | Four LS and five NL libraries. Difference in mean detection percentage, equal library weight, all cells | +5.95 percentage points |
| GSE204762, Phase 8A | Ten people. Median paired keratinocyte log₂(1 + counts per million UMIs) difference | −0.578, negative in 8/10 |
| GSE197023, Phase 8B | Six people. Median paired expression difference in epithelial-rich spots | −0.184, negative in 5/6 |
| GSE193309, Phase 8C | 12 people with repeated paired visits. Rank correlation between change in the expression gap and change in severity | EASI −0.322, SCORAD −0.147 |

The values use different scales and sampling units. Comparisons across studies concern direction and sensitivity. The same GSE193309 biopsies inform several rows. The tissue-level reanalysis reproduces a direction using shared data. Cell weighting and marker-based sensitivity checks do not reconstruct the authors' complete processing.

## What changed when the analysis changed?

### Whole skin retains the positive direction

We matched every one of the 339 released columns to sample metadata and used the 227 AD biopsies for the pooled comparison. We checked that the released normalized matrix was consistent with library-specific scaling of the raw panel. For paired contrasts we applied the Phase 8C date and severity rules, averaged log expression over pieces of the same site and visit, then averaged visit differences within each person. More participants contribute here than in Phase 8C because a single paired visit suffices.

- The first eligible visit alone gave +0.259 in median WTAP, with 21/27 positive. Restricting to LS and NL samples from the same body region within a visit gave +0.238, with 19/24 positive.
- Using counts per million from the filtered raw matrix instead of the released TMM matrix reduced the main paired difference to +0.127, with 19/27 positive. Normalization changed the size more than the direction.
- S100A9 and SERPINB3 were higher in 26/27 donors each under the TMM analysis. Both generally increased in the Phase 8A keratinocytes as well. A global LS/NL label reversal is a poor fit to this combination.

[Fig. 5a](https://www.jidonline.org/article/S0022202X23031135/pdf#page=7) concerns co-expression. Descriptive rank correlations between the paired WTAP difference and the paired S100A9 and SERPINB3 differences were +0.368 and +0.274. These calculations use different units and a different summary from the article. [Fig. 7](https://www.jidonline.org/article/S0022202X23031135/pdf#page=9) compares severity groups. Higher expression in a lesion at a given visit does not imply that its contrast with nearby skin will shrink whenever the patient's overall score improves. Phase 8C tests the latter relationship.

[Bulk contrasts](../../analysis/research/runs/dv26_tan_v1/bulk.tsv) · [Donor differences](../../analysis/research/runs/dv26_tan_v1/donors.tsv) · [Co-expression](../../analysis/research/runs/dv26_tan_v1/association.tsv)

### Cell weighting explains one sign change

In [GSE147424](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE147424), WTAP detection was higher in lesional skin both when pooling the cells (+6.74 percentage points) and when averaging the libraries equally (+5.95 points). The contrast attenuated to +1.88 points with equal library weights among cells expressing at least one of KRT1, KRT5 or KRT15. The estimate ranged from −2.26 to +6.42 points when omitting each library in turn. With at least two markers, it was +3.31 points and ranged from −1.76 to +9.27. Mean released log expression stayed higher across these sensitivity checks. Marker positivity approximates a cell population and can select different stages in lesions and controls. The sample titles do not establish a paired donor key. The nine libraries cannot be counted as nine independent donors.

In the [GSE204762 atlas](https://www.nature.com/articles/s41467-026-69587-7), the same keratinocyte counts can give three answers to the question of how often WTAP is detected.

| Weighting | WTAP detected in LS | WTAP detected in NL | Difference |
|---|---:|---:|---:|
| Each captured cell | 35.40% | 33.18% | +2.22 pp |
| Each library | 39.86% | 43.63% | −3.78 pp |
| Each donor | 39.04% | 44.66% | −5.62 pp |

The last row uses the **mean** paired difference. The earlier Phase 8A report gives the **median** of −5.08 points. Pooled estimates give more influence to donors contributing more cells at a site. The site-specific weights differ. Even with pooled weighting, WTAP counts per cell were lower in LS, 0.544 versus 0.651, and pooled log₂(1 + CPM) was lower by 0.748. Detection asks whether a cell contributed any count. Abundance also depends on how many counts positive cells contributed. Neither measurement identifies writer activity.

[Library-level measurements](../../analysis/research/runs/dv26_tan_v1/he_samples.tsv) · [Leave-one-library-out comparisons](../../analysis/research/runs/dv26_tan_v1/he_contrasts.tsv) · [Atlas analysis](../../analysis/research/runs/dv26_tan_v1/atlas.tsv)

### The unresolved boundary is cell state and sample context

The [atlas Fig. 2a](https://www.nature.com/articles/s41467-026-69587-7#Fig2) distinguishes basal, cycling, spinous and granular states. For donor pairs with at least 20 cells per site in each state, WTAP median differences were negative in KC1, cycling, KC2, KC3 and KC4. The difference was positive in KC5 (+0.408, 4/6 donors) and the hair follicle label (+0.149, 6/10). Neither cornified subtype supplied an eligible pair. The two granular states KC4 and KC5 differ in eligibility as well as direction. A common-donor comparison is needed before claiming a biological switch.

Composition alone is an incomplete explanation. Phase 8A averaging the same state weights on both sides retained a negative WTAP difference. Pooling all recovered cells also gave a negative RNA contrast. Intact skin, recovered cells and epithelial-rich spots have different contributions from differentiated cells, noncellular material and captured RNA. Disease severity, treatment, tissue handling and assay differences may matter. They vary together across studies. A causal explanation is still open. No observation here demonstrates an earlier WTAP pulse, persisting DNA methylation or a causal effect of WTAP on later flares.

## Extensions in priority order

1. **Resolve the state comparison within the same people.** Compare KC4 and KC5 using only donors with both sites in both states. Check the within-donor difference of the two site contrasts, sensitivity to depth and donor omission, then repeat with a common state definition in an independent cohort. Include all keratinocytes as the reference. If the sign difference disappears, prioritize sample support and capture. Direct WTAP protein and RNA modification measurements would be necessary to interpret writer function.
2. **Move from active disease to relapse.** [Subclinical inflammation precedes atopic dermatitis relapses, Figs. 1 and 3–5](https://www.sciencedirect.com/science/article/pii/S0091674925006864) followed recently treated sites for eight weeks and studied keratinocyte and immune differences before recurrence. First verify access to patient-linked expression, prior treatment, site history and follow-up. Ask whether keratinocyte differentiation and WTAP add information beyond residual immune signals, including T-cell IL13. Compare people and report the uncertainty. Even a reproducible association would predict recurrence without identifying a cell-intrinsic memory mechanism. A public analysis-ready matrix with the relevant key has not been verified.
3. **Localize the barrier signal before interpreting tissue averages.** The Phase 8A state restriction discarded about two thirds of captured FLG UMIs while retaining most cells. Phase 8B showed greater lesional S100A9 and a stromal association that extended into an outer ring. Compare histologically matched epidermal layers and distance to dermis, keeping regional cell composition and per-layer RNA separate. Prioritize filaggrin protein and a barrier-function measure wherever available. If only broad location matters, a direct neighbor interaction has little support.

These are proposed extensions. The strongest test of memory still requires documented recovery and a comparable later challenge.

## Evidence and reproduction

- [Pre-analysis comparison](DIALOGUE_TAN_PLAN.md) · [Numerical design](Di26.tan_v1.json) · [Script](dialogue_tan.py) · [Receipt](../../analysis/research/runs/dv26_tan_v1/receipt.json)
- [Figure design](Di26.tanplot_v1.json) · [Arithmetic checks and renderer](dialogue_tan_figure.py) · [Receipt](../../analysis/research/runs/dv26_tanplot_v1/receipt.json)
- Follow the [skin reproduction notes](DIALOGUE_SKIN.md#reproduction). Add the normalized CSV from GSE193309 to the existing local cache. Place the nine individual LS and NL processed matrices from GSE147424 in its tan147424 subfolder, retaining their original GSM names. The earlier library summaries are already tracked. The analysis treats an omitted gene row as unavailable. WTAP was present in all nine files. FLG, S100A9 and SERPINB3 were missing in some libraries. Do not compare the retained subset for those genes as if the panel were complete.
- Supplementary searches on 26 December 2026 included “KC5 Cornified multi-modal skin atlas keratinocyte KC5 KC 5 GSE204762 AD definition”, “atopic dermatitis skin clinical resolved lesions memory keratinocyte scRNA multiome chromatin matched healed challenge relapse barrier filaggrin 2026” and the relapse article title with “sequencing data accession GEO EGAS”. Coverage was targeted. Reported findings and eligibility are distinct. No relapse data were reanalyzed.
