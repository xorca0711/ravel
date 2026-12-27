# Can recovered skin WTAP be linked to a subsequent flare?

**Phase 9B · 27 December 2026 · Di26-P01 · Source qualification**

[Phase 9 results](DIALOGUE_NINE.md) · [Selection rationale](DIALOGUE_NINE_PLAN.md) · [Earlier biopsy audit](DIALOGUE_AUDIT.md#skin-studies)

**The published clinical key is available.** The missing component is a verified expression matrix with sample and cell labels that join to that key. The proposed association remains unestimated. The clinical counts below are published findings.

**Follow-up to qualification.** The [clinical analysis](DIALOGUE_RECALL.md) now quantifies overlap and the sensitivity of overall severity comparisons using Table I. No cell-by-biopsy expression join was established. The [proposed within-person hypothesis](DIALOGUE_RECALL.md#a-narrower-hypothesis) additionally requires paired uninvolved skin. The clinical endpoint in this cohort is spontaneous local recurrence.

## What the study supplies

[Subclinical inflammation precedes atopic dermatitis relapses](https://www.sciencedirect.com/science/article/pii/S0091674925006864), final article, J Allergy Clin Immunol 156 (2025), 1234–1246.e9. [PubMed](https://pubmed.ncbi.nlm.nih.gov/40562080/).

| Requirement | Evidence and decision |
|---|---|
| Comparable starting point | Fig. 1A and Methods. Biopsies were taken at clinically clear, previously affected sites, 1–2 weeks after topical corticosteroids or 3–6 weeks after phototherapy. These are two treatment histories with different washout periods. |
| Participant and endpoint | Table I gives ExL identifiers and follow-up fields. Fig. 1B and the first Results section report 24 remission participants, two ambiguous outcomes excluded, 13 local relapses and nine remaining in remission during eight weeks. Relapse was assessed by self-report. Use ExL as the biopsy key and check one person per key before analysis. |
| Disease and timing controls | Treatment, site and clinical characteristics are available in Table I. The groups differed in sex distribution. Analyze only remission biopsies for the outcome comparison. The six healthy and four active references have a different purpose. |
| Molecular context | Fig. 2 and Fig. E2A describe unequal numbers of recovered cells across groups. Fig. 3C reports higher keratinocyte CCL27 before relapse. Fig. 5B reports higher IL13 in a patient-level comparison of lymphocytes. Both findings motivate an immune-context check. Neither measures WTAP-mediated memory. |
| Expression and linkage | The data availability statement names EGA as the intended repository. No matching accession, count matrix or barcode-to-ExL key could be verified from the sources below. No participant-level WTAP comparison was calculated. |

## What would make an estimate possible?

Obtain the study accession and permission for the expression files, or a de-identified table giving the following per ExL biopsy.

- Keratinocyte and lymphocyte numbers, gene counts and total captured counts by cell class. Include WTAP, FLG, KRT1 and CCL27 in keratinocytes and IL13 in lymphocytes, the supplied cell labels, and any documented filtering, batch and ambient RNA correction.
- A link from the sample key to local outcome, time under observation, treatment history, anatomical site and disease severity. Confirm the two excluded outcomes and count donors after molecular quality control. Do not infer outcomes from expression.

The first comparison would give people equal weight and report baseline keratinocyte WTAP among later relapsers and nonrelapsers. Show donor values and treatment overlap, then examine whether the direction persists among people with comparable residual immune activity. With at most 22 evaluable people, limited overlap could preclude that conditional comparison. Keep such a result exploratory. A prediction claim would need separate evaluation in held-out people and an appropriate reference model. A lasting methylation mechanism would require additional measurements and a matched challenge after recovery.

## Access review

The 27 December 2026 review covered indexed article text, the clinical table, PubMed and indexed GEO, EGA, BioStudies, Figshare and Zenodo records. Queries included the exact paper title with “EGAS EGAD accession identifiers data EGA”, “ExL24 ExL12 atopic dermatitis relapse GEO scRNA dataset”, “site:ega-archive.org atopic dermatitis skin lesions relapse remission Hannover Beiersdorf CCL27” and “site:ncbi.nlm.nih.gov/geo atopic dermatitis remission relapse scRNA ExL Kiel Hannover skin”. This was a targeted index search. It cannot exclude an unindexed, renamed or controlled-access deposit.

- [EGAD00001010106](https://ega-archive.org/datasets/EGAD00001010106) covers atopic dermatitis and psoriasis. [phs004337](https://ega-archive.org/studies/phs004337) includes a distinct active-skin cohort. Neither record established the required remission-to-recurrence link.
- A [2026 preprint on ex-tissue-resident memory T cells](https://www.medrxiv.org/content/10.64898/2026.09.02.26362057v1.full), abstract and treatment-response results, offers a competing immune explanation for recurrence. Its circulating-cell findings cannot stand in for keratinocyte expression at the sampled site.
- The [Phase 8C cohort](DIALOGUE_SKIN.md) supplies repeated site contrasts with global severity scores. These visits lack an equivalent local recovery and follow-up definition. Phase 8D remains open because spontaneous recurrence is different from a standardized later challenge with barrier function and WTAP activity measured.
