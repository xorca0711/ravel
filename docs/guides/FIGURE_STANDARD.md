# Ravel figure standard

Use **D** for new Ravel figures. Start with the [style module](../../analysis/lib/figure_style_v1.py) and [colour definitions](../../analysis/config/figure_style_v1.json). The earlier `palette.json` stays available to reproduce archived runs.

[Mu](../../Research%20Article/gate3_2R_C1_mu_2026/FIGURES.md) · [Nabhan](../../Research%20Article/gate2_N2_nabhan_2026/FIGURES.md) · [Pestal](../../Research%20Article/gate3_2R_B2_pestal_2025/FIGURES.md) · [Divekar](../../Research%20Article/gate3_2R_N2_divekar_2026/DIALOGUE_FIGURES.md)

![Four groups of lung measurements showing the same specimens under alternative plotting conventions. D is the default.](../../analysis/research/runs/mu26d_sem_v1/palette_comparison.png)

## Read the design before choosing a graph

Write down the unit represented by **one point**, which units share a donor or preparation, the comparison and the quantity being summarized. An animal, a donor, a culture, a library and a gene support different interpretations. The same endpoint can call for different plots.

| Data and question | Display | Example |
|---|---|---|
| Small independent groups with a meaningful arithmetic mean | Individual points, short black mean bar, clearly identified uncertainty if justified | Recipient-level muscle performance or one lung measurement per mouse |
| Paired or repeated observations | Connect measurements by verified ID or plot each within-unit difference. Label missing partners. | Two regions from one skin donor or matched library blocks |
| Cell fractions | One fraction per independent unit and a clear denominator. Use stacked bars by sample for whole mixtures. | Myeloid fraction vs the complete blood composition |
| A few RNA markers | Normalized expression per biological sample or per library on a named scale. Identify technical libraries. | Pestal S1 and S5 show library values and group means |
| Many genes, loci or proteins | A heatmap, ranked values or feature scatter with a legend and an explicit missing-value code | Log fold changes, APEX2 hit lists or promoter signal |
| Agreement and robustness | For comparable paired measurements, plot against the identity line or plot differences against averages. For sign agreement show counts and denominators. Show omission ranges separately. | Source concordance, matched peak overlap, leave-one-out comparisons |

For agreement, correlation measures association and can stay high in the presence of systematic bias. A difference-versus-average plot is meaningful when both measurements refer to the same quantity on commensurate scales. See [Bland and Altman](https://pubmed.ncbi.nlm.nih.gov/10501650/).

## Summaries and uncertainty

- Use a mean tick only when the mean answers the question. State the scale of the average. Preserve medians, effect estimates and matched contrasts where those quantities were analyzed.
- With independent units, one SEM is the sample SD divided by the square root of the number of independent units. SEM describes precision of the mean. SD describes the spread of observations. Label intervals, quantities and units explicitly. [Error bars](https://www.nature.com/articles/nmeth.2659) explains these distinctions.
- Keep all visible sample values for small groups. Use jitter only along the categorical axis. Preserve pairing, donor identity and nesting. [Weissgerber et al.](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128) illustrate what a summary alone can conceal.
- A source-reproduction panel may reproduce an independently checked published SEM. Label that convention and any unresolved dependence. Mu's [90 checks](../../analysis/research/runs/mu26d_sem_v1/sem_audit.tsv) are an example. Avoid estimating biological precision from technical wells, sections, libraries, cells or genes by treating them as independent animals.
- Label missingness and sensitivity ranges. A range after one omission tells the reader how the estimate changes with that omission. It carries no confidence level.

## Presentation

Use white paper, compact bold panel labels and dark text. Keep colour assignments stable within a study. Use navy circles (`#004488`) and rose squares (`#BB5566`) for a new two-group display. The pair comes from [Paul Tol's high-contrast scheme, Fig. 2](https://sronpersonalpages.nl/~pault/). Keep a second cue such as marker, position or direct labelling. Existing marker shapes may encode other variables. Use a light-to-navy ramp for unsigned measurements and a zero-centred navy–white–rose scale for signed effects. Identify limits and any clipping.

When several heatmap values appear similar, label the cells and keep the original measurement scale. [Pestal S6](../../analysis/research/runs/pe25_standard_s6_v2/Pe25_S06.pdf) uses a sequential yellow–green–blue ramp, a shared 0–11 scale and numbers in every cell. Row scaling would change the comparison to within-gene variation.

Use `use_style()` before creating axes. `group_points` takes a unit name and defaults to points only. Request `summary="mean"` for a descriptive tick. For `summary="mean_sem"`, provide either `independent=True` for justified independent units or a verified `source_sem` for reproduction. `paired_points` accepts one row per matched unit. Use `export` for a searchable PDF, an editable SVG and a 300-dpi PNG. Dense scatter layers can be rasterized within vector panels.

The [page index](../../analysis/research/runs/ravel_d_audit_v2/page_index.tsv) compares searchable labels in all 78 pages with their individual exports. Its [receipt](../../analysis/research/runs/ravel_d_audit_v2/receipt.json) records the display tests. Each gallery links its source evidence and run receipt. Register the display code, style configuration and source data with the owning study before rendering. Keep original evidence and earlier editions accessible. The display scripts use Matplotlib and NumPy. The gallery runner also uses pandas and PyMuPDF.
