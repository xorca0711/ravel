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
| Numerical evidence | Of the 37 questions, 36 were checked at varying depth and [A14](../../../RQ_Specified/A14_withdrawal_recovery_and_reception/README.md) was not checkable, because it lacks eligible source measurements. Selected statistics were recomputed from saved values for 20 questions, eleven more received contrast checks and five received coverage checks. No checked current direction reversed. This leaves untested calculations and source assignments open. [The list of these checks is not in the repository](#evidence-for-this-review). |
| Historical links | Ten references in nine frozen documents predate the Gate 4M migration. The [cross-reference table](../../../Research%20Article/README.md#historical-cross-references) maps their five destinations. The original links remain in those documents. |

## Interpretation corrections and sensitivities

- [A2](../../../RQ_Specified/A2_areg_source_delivery/reports/INTERPRETATION_AUDIT_2026-09-27.md).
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

Two files required follow-up after format checks. The A5 [deposited text file](../../../RQ_Specified/A5_developmental_programme_reuse/replication_gate_20260928/sources/GSE303646_sample_GSM9131916_dge_summary.txt)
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

Being listed in a receipt means that the bytes must be recoverable. It does not
mean that another analysis needs them, or that they must live in Git. Of the 55
files over 5 MB (717 MB), 24 (361 MB) are inputs to another recorded run or
summary and 7 (57 MB) are read or written by a named script. The remaining 24
(300 MB) are bound only to their own record. A recorded output can be held in a
hash-locked release, as the 15 Choi files already are. None was moved here. On
27 December 2026 the owner decided to keep the large outputs in the tree.
[Use of each file](storage_uses.tsv)

An isolated copy of [seven earlier outputs](../../../analysis/research/runs/wp_human_signature_transfer_v1/receipt.json)
round-tripped through a ZIP archive with all seven hashes intact, saving 12,956
bytes out of 5,075,783. This measures compression of files that are already
compressed. It says nothing about relocation.

The [reading checkout](../../../REPRODUCIBILITY.md#documentation-only-checkout)
used 20,092,958 bytes for all 1,526 Markdown files, six homepage figures and
four reference files at the reviewed revision. Sizes exclude Git metadata and
local data. A full clone and restored outputs are still required for verification.

## Evidence for this review

[The check script](verify_review.py) recomputes the
[RNA reference figures](rna_reference.tsv) and the [use of each large file](storage_uses.tsv)
from committed files. It needs only Python and a full clone.

```bash
python docs/audits/2026-12-26-repository-review/verify_review.py
```

The storage table describes the tree at this review, so it will differ once large
files are added. Uses that receipts cannot show were found by reading. The script
confirms only that each cited file still names the table.

**Missing.** The numerical review of the 37 questions produced its own tables and
scripts. They were not committed, and neither was the assignment of question IDs
to the recomputed, contrast and coverage groups. Until they are added here, those
counts rest on the reviewer's report and cannot be checked from the repository.
