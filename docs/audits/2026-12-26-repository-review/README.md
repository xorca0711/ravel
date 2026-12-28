# Repository and evidence review

26 December 2026 · [Reviewed revision](https://github.com/xorca0711/ravel/tree/93c4bce7c9402fde432a9aec4b8392e9c521d343) · [Documentation](../../README.md) · [Numerical review](../../methods/NUMERICAL_REVIEW.md)

## Scope and findings

The review covered the Git tree at `93c4bce7`. File checks included all
11,188 tracked paths. Scientific review used selected comparisons from the
[37 registered questions](../../../RQ_Specified/README.md#current-questions)
and a source inventory of [38 papers](../../../Research%20Article/README.md#studies-with-ravel-analyses).
No raw-data pipelines were rerun. The review leaves question status, claim
grades, frozen evidence and the interpretation of unresolved experiments intact.

| Scope | Finding and disposition |
|---|---|
| Paper and question indexes | The [nine topics](../../guides/RESEARCH_TOPICS.md) now cover every study. The [roadmap](../../../Research%20Article/ROADMAP.json) retains the original second-round selection alongside all nine entries. Dossiers link to the owning results. |
| Sources | The [source register](../../DATASETS.md#article-source-updates) gained 107 GEO series and 21 other identifiers from the article folders. All 274 article series returned matching GEO summaries. Fifty appeared in several studies. A shared series needs a sample-level check before a claim of independent replication. |
| Older sources | Of 302 additional series, 298 returned matching summaries. Four direct GEO records reported private access. The register retains earlier source observations, including a conflicting public listing. |
| Numerical evidence | Of the 37 questions, 36 were checked at varying depth and [A14](../../../RQ_Specified/Retired/A14_withdrawal_recovery_and_reception/README.md) was not checkable, because it lacks eligible source measurements. Selected statistics were recomputed from saved values for 20 questions, eleven more received contrast checks and five received coverage checks. No checked current direction reversed. This leaves untested calculations and source assignments open. [Question coverage and arithmetic](#numerical-evidence). |
| Historical links | Ten references in nine frozen documents predate the Gate 4M migration. The [cross-reference table](../../../Research%20Article/README.md#historical-cross-references) maps their five destinations. The original links remain in those documents. |

## Interpretation corrections and sensitivities

- [A2](../../../RQ_Specified/Retired/A2_areg_source_delivery/reports/INTERPRETATION_AUDIT_2026-09-27.md).
  The current register links the correction beside the earlier synthesis.
  A positive, imprecise estimate across 22 donors leaves coupling unresolved.
- [A22](../../../RQ_Specified/A22_epithelial_identity_niche_response/README.md).
  The sensitivity analysis excluded four NKX2-1-targeted wells. The target
  holdout therefore used 668 wells and 200 targets. Its small gain disappeared.
- [A33](../../research_dossiers/A33.md), [A34](../../research_dossiers/A34.md)
  and [A35](../../research_dossiers/A35.md). The three questions draw on the
  same Wang libraries. The omission checks retain full-set normalization.
  The Ccr2 contrast changes sign across omissions.
- [Pestal, phase 3](../../../Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_SOURCES.md).
  The three GSE62826 processing records specify mm10. The compressed files
  matched the recorded hashes. These checks address assembly and file identity
  separately.

### RNA reference distribution

In the [Pestal lung table](../../../analysis/research/runs/pestal_dialogue_phase2_v2/origin_reference.tsv),
10,358 genes had complete measurements for the two knockout and two control
libraries. Recalculating mean log₂(TPM + 1) in each group reproduced the saved
knockout minus control contrasts to within 10⁻¹⁴. Their median was +0.118955.
The [stable reference groups](../../../analysis/research/runs/pestal_dialogue_phase2_v2/origin_summary.tsv)
illustrate how the reference changes interpretation.

| Group in the origin reference | Genes | Median contrast | Relative to the median of the 10,358 genes |
|---|---:|---:|---:|
| Higher in monocyte-derived macrophages | 66 | +0.1406 | +0.0216 |
| Higher in tissue-resident macrophages | 46 | 0.0000 | −0.1190 |

The last column subtracts the same constant from both medians. It leaves the
difference between groups unchanged. A negative relative value can occur at
zero observed change. This arithmetic supplies no evidence of an error in the
original normalization.

Two further facts matter when reading the page. Both support its conclusion
that the resemblance to the reference is weak.

- The direction counts change. The page reports 38 of 66 and 22 of 46 genes
  agreeing in direction. Relative to the median of all genes these become 35 of
  66 and 30 of 46. Before centering, 59.8% of all 10,358 genes are above zero,
  so 38 of 66 (57.6%) is no more than background.
- One library carries most of the offset. The median is +0.230 without knockout
  library 1 and +0.009 without knockout library 2.

The [library sensitivity](../../../Research%20Article/gate3_2R_B2_pestal_2025/DIALOGUE_RESULTS.md)
and the small number of libraries still limit inference.

## Execution records and file integrity

The inventory found 378 completed receipts and 21 paths containing failure
receipts. Two paths preserve the same Peng metadata receipt. The 20 distinct
failure records span 16 analysis families. Each has a later completed record
with the same owner and analysis family. A subsequent execution can change
the comparison or leave a source limitation unresolved. The original failures
remain available for inspection.

Two files required follow-up after format checks. The A5 [deposited text file](../../../RQ_Specified/Retired/A5_developmental_programme_reuse/replication_gate_20260928/sources/GSE303646_sample_GSM9131916_dge_summary.txt)
contains a readable gzip stream despite its suffix. The [Python check](../../../tools/check_python_sources.py)
recognizes the archived Song v1 syntax failure. The [subsequent script](../../../Research%20Article/gate3_2R_C2_song_2024/scripts/analyze_v2.py)
remains separate. File parsing cannot validate model choice or biological meaning.

## Windows checkout integrity

Automatic conversion to CRLF changed the local bytes of 180 paths whose Git
blobs matched the recorded LF hashes. These included 40 migration destinations,
59 execution contracts, 77 code or configuration files and four additional
input records. This also caused the ten historical link checks to fail locally.
The [article](../../../Research%20Article/.gitattributes),
[analysis](../../../analysis/.gitattributes) and [documentation](../../.gitattributes)
checkout rules specify LF for those paths. The original repository-wide
attributes file remains bound to the Choi execution records.
No stored source, output, hash or verification rule changed.

Earlier input hashes can refer to an older version or a specified checkout.
Eight migrated inputs matched their original source revisions with CRLF.
The A8 README and A13 dossier matched the versions at the recorded execution
revision. Their current text remains in place. Use the recorded revision
when checking these historical inputs.

## Storage and access

The initial tree contained 1,981,612,433 bytes of tracked files. All 2,821
recorded outputs, including 15 [restored Choi files](../../../analysis/research/published_outputs/choi_figure1_v1.json),
and 3,401 legacy entries matched their records. Of 55 files at least 5 MB in
size, 41 were recorded outputs and 11 were legacy evidence. The other three
were a bound annotation snapshot, an input to a second analysis and a linked
historical portfolio. The 533 empty files were logs.

**27 December update.** The [current inventory](storage_uses.tsv) covers 56 files
of at least 5 MB, totalling 722,807,904 bytes. The [Mu gallery](../../../analysis/research/runs/mu26d_gallery_v1/receipt.json)
uses a promoter table added after the review. The [Divekar recall analysis](../../../analysis/research/runs/dv26_recall_v1/receipt.json)
uses three Naik tables, one previously listed without downstream use.
The current counts are 26 inputs to recorded runs, five files read by named
scripts and 25 with no downstream use identified.

The [original 55-file inventory](https://github.com/xorca0711/ravel/blob/dc24ff7bd3cdd4ac86ef2c2697a8a242426ceb46/docs/audits/2026-12-26-repository-review/storage_uses.tsv) underlies the original findings below.
The 55 files of at least 5 MB total 717,445,207 bytes. Sizes below are decimal
megabytes rounded independently. All files remain in the tree.

| Evidence of use | Files | MB |
|---|---:|---:|
| Input to another recorded run or summary | 24 | 361 |
| Read by a named script | 5 | 43 |
| No downstream use found in the review | 26 | 314 |

Four of the five scripts read results for verification. The [Murthy pipeline](../../../analysis/scripts/run_scrna_analysis.py)
both reads and writes its own cell metadata. That read supplies no evidence of
a separate analysis. Among the 26 files, the mouse-context script writes its
summary and the portfolio script writes a PDF to a different directory. Neither
reads the archived file. These records, including the linked portfolio, still
have preservation value.

An isolated copy of [seven earlier outputs](../../../analysis/research/runs/wp_human_signature_transfer_v1/receipt.json)
round-tripped through a ZIP archive with all seven hashes intact, saving 12,956
bytes out of 5,075,783. This measures compression of files that are already
compressed. It says nothing about relocation.

The [reading checkout](../../../REPRODUCIBILITY.md#documentation-only-checkout)
used 20,092,958 bytes for all 1,526 Markdown files, six homepage figures and
four reference files at the reviewed revision. Sizes exclude Git metadata and
local data. A full clone and restored outputs are still required for verification.

## Numerical evidence

The [question matrix](Question-numerical-coverage.csv) records the comparison,
unit, scope, limitations and source paths reviewed at `93c4bce7`. The
assignments below come from reading the evidence. They describe the depth
of this audit, without assigning scientific grades.

| Review depth | Questions | IDs | Evidence examined |
|---|---:|---|---|
| Arithmetic | 20 | A2, A3, A5, A6, A10, A11, A12, A13, A15, A22, A24, A25, A27, A29, A30, A32, A33, A34, A35, A36 | Selected quantities recomputed from retained values |
| Contrast | 11 | A0, A1, A7, A9, A16, A18, A19, A20, A21, A23, A28 | Reported direction and comparison checked against saved tables |
| Coverage | 5 | A4, A8, A17, A26, A31 | Available sources, units or eligible comparisons checked |
| Source | 1 | A14 | Source manifest only. Preparation-linked values needed for the comparison were unavailable. |

The separate [45 arithmetic checks](Arithmetic-verification.csv) cover A2
(3), A11 (4), A22 (12), Wang (3), Divekar (16) and Pestal (7). They include
denominator checks, paired differences, prediction errors and RNA contrasts.
They reproduce selected calculations, leaving the rest of the original
question review dependent on inspection of the sources in the matrix.

## Evidence for this review

Run the [verification script](verify_review.py) from the root of a full
checkout with Python 3.10 or later. It checks the [RNA reference](rna_reference.tsv),
the [storage inventory](storage_uses.tsv), the original A0–A36 review cohort,
its question homes, review groups and cited paths, and the [arithmetic checks](recheck_selected_results.py).

```bash
python docs/audits/2026-12-26-repository-review/verify_review.py
```

The default check writes no tables. Use `verify_review.py --write` to regenerate
only the two TSVs, or `recheck_selected_results.py --write` for the arithmetic
CSV. The question matrix is a curated record. The storage check uses blob sizes
from HEAD and receipt inputs from the checkout. For the five script reads and
two writers it checks the cited code excerpts and line numbers. Other named
uses outside receipts rely on manual review and a filename check. Changes in
the large-file inventory or cited scripts require a new review.
