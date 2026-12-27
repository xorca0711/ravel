# Inflammatory history and subsequent skin responses

Di26-P01 · 27 December 2026 · Exploratory extension to 8D and 9B

## Why separate these comparisons?

The [current Phase 9 evidence](DIALOGUE_NINE.md) concerns active disease. A relative difference between two granular states in six people could reflect local inflammatory exposure or state composition. It does not follow those states through recovery. [The relapse source](DIALOGUE_RELAPSE.md) identifies outcomes but lacks a verified molecular join. The original targets remain matched human barrier recovery following a defined challenge and an association between healed-site WTAP and subsequent local recurrence. This extension uses two separately interpretable parts of that question. No cross-species pooling, participant linkage across studies or substitution of a new endpoint for either original target.

## 8D · Prior inflammation and a common wound in mouse epidermis

[Naik et al., Nature 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5808576/) Figs. 1, 3–5 and [GSE92967](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE92967) supply a post-inflammatory history, day 30 baseline and wound response. The published accelerated repair motivates looking for a response difference. Faster repair in mice does not predict harmful relapse in humans. Use frozen [S4](../gate4M_01_naik_2017/S4_RESULTS_V1.md), [S4B](../gate4M_01_naik_2017/S4B_RESULTS_V1.md) and [S6C](../gate4M_01_naik_2017/S6C_RESULTS_V1.md) tables, all reused evidence. The [sample audit](../gate4M_01_naik_2017/S1M_RESULTS_V2.md) and prior whole-genome descriptions are known. Treat all results as exposed.

- Ask whether the early relative RNA response of Wtap differs by prior inflammation. No direction is inferred from the human KC5 versus KC4 contrast. At 6 and 12 h subtract the uninjured day 30 history contrast from the corresponding wound-edge history contrast. Preserve both within-history responses. Each contrast uses log2 of group mean normalized counts plus one. Show the median-of-ratios analysis, total-count sensitivity, both alternative baseline references and exhaustive library combinations. These are sensitivity ranges. Two libraries per role and stage, animal mapping unresolved, baseline sex-marker discrepancy retained. No paired mice, longitudinal cell tracking, significance tests or inferred independence.
- Wtap is primary. Mettl3 and Ythdc1 contextualize the writer and reader machinery. Krt1 and Flg mark differentiation, S100a9 and Aim2 give inflammatory context. Preserve every versioned identifier including seven Flg records, zero counts and existing expression flags. An unstable contrast would lower confidence in a distinct RNA response. A stable contrast would motivate measurement of the relevant protein and cell compartment. Neither establishes activity, necessity or RNA methylation.
- Inspect day 6, 30 and 180 ATAC percentile differences at all available gene-boundary proxies and widths. These are cross-sectional rank comparisons with no linkage to individual wound libraries. Preserve missing mappings and library ranges. A day 30 difference would motivate locus-resolved work, without identifying a functional regulatory site, DNA methylation or lasting mark.

## 9B · How comparable are the healed-site groups?

[JACI 2025 Table I and Fig. 1](https://www.sciencedirect.com/science/article/pii/S0091674925006864) give cleared local sites and participant-wide severity measures. Both clinical rows and the reported 13 relapses and nine nonrelapses among 22 evaluable people were visible before design. Use the 24 ExL entries, retain both discontinued outcomes in accounting, exclude those two from comparisons. Summarize events on days 1–7, 8–14 and 15–56. Do not fit a survival model. Report sex, therapy and site overlap. Compare overall EASI and SCORAD medians and fraction of relapser vs nonrelapser pairs with higher relapser score, ties counting half. Recompute within therapy and sex, then restrict to the common cubital-fossa site. Show unique people covered, pair counts and ranges after removing one participant. Weight each eligible comparison equally. People recur in pairs, so counts cannot serve as sample sizes. Restricted estimates describe a different subset. No classifier, p-values, causal adjustment or comparison of treatment efficacy.

If severity separates groups, future WTAP work must address clinical context. If it does not, residual local immune activity could still explain recurrence. No WTAP, IL13, methylation or permeability measurements are created from these clinical data. Hold the 9B molecular analysis pending the authorized sample join.

### Clinical input construction

Reproduce the local untracked raw_data/dv26/p9/relapse_key.tsv from Table I, ExL1 through ExL24 in numerical order. UTF-8, tabs, LF including final newline. Columns id, sex, cubital, scorad, easi, therapy, outcome, days use sample name, sex, 1 for Cub. fossa and 0 otherwise, both overall scores exactly as printed, therapy, patient type, and relapse day with NR and NA preserved. Two indexed table extractions agreed row for row. The contract binds this file by hash. Release only group summaries.

## Literature and access update

27 December 2026. Indexed primary literature and repository records, building on [the previous search](DIALOGUE_RELAPSE.md). The [spontaneous remission report](https://pubmed.ncbi.nlm.nih.gov/33717163/) abstract Results describes broadly normalized keratinocyte expression in long-term remission, challenging a universal persistent RNA signature. [Kwong et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13780667/) preprint abstract on repeated allergic challenges describes a stromal and CD8 circuit, a possible source of tissue recall. [JID abstract 0674](https://www.jidonline.org/article/S0022-202X%2826%2901985-8/pdf#page=1) concerns METTL3 and skin injury. Its preliminary findings cannot establish a WTAP-dependent human outcome. No matched human WTAP rechallenge or verifiable ExL expression accession was located. Direct shell access to source servers had DNS failures. Search results bound the accessible evidence, not all possible deposits.

Search strings included

- human atopic dermatitis keratinocytes inflammatory memory restimulation IL-4 IL-13 washout rechallenge skin barrier RNA sequencing GEO transcriptome
- site:ncbi.nlm.nih.gov/geo "inflammatory memory" epidermal keratinocytes rechallenge skin wound RNA-seq human therapy IL-13
- "Spontaneously Resolved Atopic Dermatitis" accession GSE single cell data study ex lesional healthy epidermis spontaneously healed gene expression healthy controls
- "A fibroblast-CD8+ T cell circuit" GSE GEO access datasets repeated allergic challenge SC RNA single cell datasets WTAP KCs data availability
- "Subclinical inflammation precedes atopic dermatitis relapses" datasets EGA accession GEO CCL27 DOI JACI single cell upload EGAS
- keratinocyte METTL3 inflammatory memory skin priming wound healing m6A wound recall epidermal stem cells 2026
- site:ncbi.nlm.nih.gov/geo "Inflammatory Memory in Epidermal Stem Cells" "txt" RNA Seq post wound GSE92967 GSE wound counts Naik 12hr
