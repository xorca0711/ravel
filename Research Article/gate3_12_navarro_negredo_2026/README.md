# Navarro Negredo et al. (2026) — Aged neural niches and IL-10 responses

<a id="navarro-negredo-2026--ungated-aged-brain-il-10"></a>

<a id="neural-markers-and-behavior-after-il-10-treatment-in-aged-mice"></a>

**Gate 3-12 · DuPage extension.** This study follows the [DuPage reading branch](../gate3_09_dupage_2015/README.md) from immune-cell regulation to a measured tissue outcome in the aged brain. [Saxton IL-10](../gate3_07_saxton_2021_il10/README.md) supplies the receptor-selectivity comparison. The source analysis is Nn26-P01.

## Published findings

```text
Aged mouse brain: T-cell and microglial inflammatory programs in the neural niche
  ├─ Immune-cell profiling identifies T-cell activation/exhaustion signatures and
  │  interferon-responsive programs in the surrounding tissue.
  └─ Local treatment with the IL-10 variant D25K
       ├─ Neural endpoints: DCX+ cells in the subventricular zone and newly labelled
       │  DCX+/EdU+ or NeuN+/EdU+ cells in the olfactory bulb assess neurogenesis.
       └─ Behavioral endpoints: treated mice perform above chance on recognition tasks.
          A within-group comparison with chance answers a different question from
          the treatment-versus-vehicle comparison between mice.

Implication: immune modulation in the aged niche accompanies increased neuronal
             labelling. The marker and behavioral assays cannot by themselves link
             the new neurons to performance on either memory task.
```

Neural-marker counts and behavioral tests measured different outcomes after treatment in aged mice. Figures 6G–J quantify neurogenesis markers. Figures 7G–H report the memory-task comparisons. [Paper, Figs. 6G–J and 7G–H](https://doi.org/10.1016/j.immuni.2026.01.016) · [Published correction](https://doi.org/10.1016/j.immuni.2026.06.019)

## Ravel analyses and results

Ravel recovered more newly labelled neurons in the olfactory bulb of D25K-treated mice than in vehicle controls. In the behavioral tests, D25K-treated mice performed above chance, but the direct D25K versus vehicle differences were inconclusive for both Y-maze discrimination and novel-object recognition. The behavioral findings therefore depend on which comparison is used. Sustained production of surviving neurons remains a separate question. [Animal results for Fig. 7G–H](RESULTS.md)

<details>
<summary>Additional analysis results</summary>

<a id="what-the-completed-work-changed"></a>

### Results by comparison

- Animal/source reproduction retains 16 panels and 40 direct comparisons.
  Thirty-eight exact-rank statistics reconcile; the two residuals remain
  unresolved after a new fixed-convention and workbook-formula audit.
- Direct cognition tests remain nonsignificant; neural-marker comparisons do
  not establish D25K superiority over WT. Combined nesting mixes doses.
- The main RNA object supports bounded pooled descriptions. Eight aliases versus
  six published libraries, uncertain doses, missing individual mouse assignment,
  downstream cell exclusions and the original hallmark file remain explicit holds.
- Newly sourced GSE318914/GSE318915 provide a **separate human-cell context**:
  108 libraries with three reported donors per series. Five fixed markers yield
  540 measurements and 540 paired contrasts. T-cell GZMB directions are
  consistent for IL-10–PBS and agonist–IL-10; IFNG directions are mixed.
  The different engineered agonist is not D25K and does not supply aging or repair data.

The published T-cell/IFN mechanism remains a premise. Existing results leave
the recipient neural response and sustained neuronal output unresolved. The
proposed next paper extension would distinguish state representation from
within-state neural/glial RNA responses, after checking whether the published
supplements already answer that contrast. The possible RQ asks about later surviving neuronal
output following transient D25K versus WT IL-10/vehicle exposure. These are
proposals, with informative contrary outcomes and exact limits in the assessment.
The original seven-stage analysis and three follow-up stages are executed;
biological resolution remains separate from execution completion.

</details>

## Data and methods

Animal-level neural-marker and behavioral measurements were recovered from the source tables. Comparing treated mice with vehicle controls addresses a different question from testing performance against chance. [Animal data and tests](RESULTS.md)

## Interpretation and open questions

The direct behavioral comparisons were inconclusive. The duration of the neuronal response and its relationship to behavior remain open.

## Figures and supporting documentation

| Study materials | Location |
|---|---|
| Data and design | [Sources and study design](DATA_USAGE.md) |
| Computational methods | [Analysis code](scripts/) |
| Results | [Study results](RESULTS.md) |
| Figures | [Figures and captions](FIGURES.md) |

<details>
<summary>Supporting records and figures</summary>

### Study context and analysis history

**A36 registered, 10 November 2026:** the owner-authorized [later-neuronal-output question](../../RQ_Specified/A36_aged_il10_sustained_neuronal_output/README.md) now has its own plan, source/representation run and results. Nn26-P01 remains the originating reproduction; the earlier extension assessment and all frozen findings remain historical evidence. Registration is not scientific acceptance.

**Biological question for development:** when does selective immune modulation
restore neuronal production in an aging niche, and which part of the response
limits sustained recovery? The [10 November extension assessment](QUESTION_DEVELOPMENT_20261110.md)
distinguishes this organizing purpose from completed reproduction and proposed
future comparisons. This remains **Nn26-P01**, a Gate 3 DuPage extension with a separate link to
Gate 3A/Saxton; no new global RQ or scientific acceptance is recorded.

[Latest follow-up results](followup_20261110/README.md) ·
[Figure gallery](FIGURES.md) · [Animal results](RESULTS.md) ·
[Pooled mouse RNA](RNA_RESULTS.md) · [Stage record](STAGE_STATUS.md)

<a id="folder-map"></a>

### Study materials

| Purpose | Read / use |
|---|---|
| Biological progression, plausible extensions and provisional RQ | [Question development](QUESTION_DEVELOPMENT_20261110.md) |
| Current follow-up, remaining holds and new public-data results | [followup_20261110/README.md](followup_20261110/README.md) |
| All original and new figures, separated by evidence type | [Figure gallery](FIGURES.md) |
| Original animal and pooled RNA evidence | [RESULTS](RESULTS.md), [RNA_RESULTS](RNA_RESULTS.md), [STAGE_STATUS](STAGE_STATUS.md) |
| Biological question, published premises and interpretation | [CANDIDATE](CANDIDATE.md), [LITERATURE_CONTEXT](LITERATURE_CONTEXT.md), [8 November interpretation](INTERPRETATION_20261108.md) |
| Original plan and diagnostic amendments | [ANALYSIS_PLAN](ANALYSIS_PLAN.md), [animal v2 amendment](ANIMAL_AMENDMENT_V2.md), [metadata v2 correction](METADATA_AMENDMENT_V2.md) |
| Dated follow-up plans and executable stages | [Follow-up plan](followup_20261110/PLAN.md), [human-context plan](followup_20261110/HUMAN_CONTEXT_PLAN_V1.md), [follow-up files](followup_20261110/) |
| Original source/access history | [DATA_USAGE](DATA_USAGE.md), [METADATA_FOLLOWUP](METADATA_FOLLOWUP.md); later recovery/execution supersedes their old pending notes |
| New public-source access and exact input hashes | [SOURCE_ACCESS](followup_20261110/SOURCE_ACCESS.md) |
| Original frozen code/configuration | [contracts](contracts/), [scripts](scripts/), [config](config/); retained at original paths |
| Validation, cloud transfer and byte preservation | [VALIDATION](VALIDATION.md), [CLOUD_TRANSFER](CLOUD_TRANSFER.md), [PORTABILITY](PORTABILITY.md); [CLOUD_READINESS](CLOUD_READINESS.md) is historical |

New follow-up plans, contracts and scripts are grouped in `followup_20261110/`.
Immutable outputs remain under `analysis/research/runs/`; raw downloaded inputs
remain ignored. Historical files retain their provenance paths. No additional
routine run is queued. The proposed partial RNA screen needs its own qualified
scope/contract; later survival, age modification and repair comparisons each
need the specific additional evidence named in the extension assessment.



<details>
<summary>Original paper assessment and 8 November execution notes (historical)</summary>

8 November 2026 (Asia/Seoul). **Nn26-P01 source/animal stages, cloud RDS
qualification and bounded RNA description are complete, with explicit source holds.** The Gate 3-12 package retains a separate comparison with Saxton IL-10.
[Current results and figures](RESULTS.md), [stage record](STAGE_STATUS.md),
[candidate dossier](CANDIDATE.md), [literature context](LITERATURE_CONTEXT.md),
[original data audit](DATA_USAGE.md), [metadata follow-up](METADATA_FOLLOWUP.md),
and [seven-stage plan](ANALYSIS_PLAN.md).

The recovered S4 direct cognition tests are nonsignificant (nominal Y-maze P=0.1299;
nominal NOR P=0.649), separately from reproduced tests against chance. Neurogenesis
comparisons reproduce, including nonsignificant D25K-versus-WT results.
Combined nesting mixes doses/cohorts. [Exact source discrepancies](RESULTS.md#unresolved-source-discrepancies-and-interpretation-limits)
and [cloud readiness](CLOUD_READINESS.md) remain explicit.

The following biological assessment retains the published premises and their
relationship to existing Ravel questions. Current numerical authorities are
[animal results](RESULTS.md) and [RNA results](RNA_RESULTS.md); the
[dated interpretation](INTERPRETATION_20261108.md) distinguishes published
findings from same-source observations.

**Assessment: a strong biological companion to Gate 3A Saxton IL-10, with a
useful but replication-limited single-cell deposit.** It connects cytokine
engineering to the aged immune/stem-cell niche and measured tissue/behavioral
outcomes. Aging already exists in Ravel's Nb5/A3/A25/A26/A27 work; this paper adds a
particularly direct link between that context and engineered IL-10 intervention.

The source is [Navarro Negredo et al., Immunity 2026](https://doi.org/10.1016/j.immuni.2026.01.016),
*Targeting immune cells in the aged brain reveals that engineered cytokine IL-10
enhances neurogenesis and improves cognition*. The owner-supplied final-format
PDF is the main reading source. A [later correction](https://doi.org/10.1016/j.immuni.2026.06.019)
changes the Fig. 2K color labels and replaces the duplicated WT IL-10 image in
Fig. 4J; the authors state the original quantitative analysis and conclusions
were unaffected. Cite the correction alongside these panels.


<a id="what-it-contributes-biologically"></a>

#### Biological interpretation

Navarro Negredo et al. (2026), Figs. 1–5, place the Saxton selectivity problem
inside an aged tissue. Aged brain niches contain more T cells and altered
microglial inflammatory programs. WT IL-10 suppresses some microglial outputs
but also stimulates T-cell-associated IFN responses. The engineered **D25K
variant, called IL-10\***, retains suppression of selected myeloid responses
while producing less T-cell activation and secondary microglial IFN response.
It is a human IL-10 protein tested in mouse systems, not a new mouse-specific
variant (STAR Methods, engineered protein production).

The central inference is more specific than “less inflammation improves repair”:
one ligand can have beneficial direct effects and harmful indirect effects in
the same niche. Figs. 5B–F test microglia with/without T cells and IFN-gamma
neutralization. Figs. 5G–I show in-vivo suppression of the WT-associated IFN
readout with combined IFN-gamma/IFNAR blockade. IFN-gamma blockade alone has only
a non-significant trend in vivo (S5O, described in Results). Thus, the T-cell/
IFN loop has experimental support, but neither an exclusive T-cell mechanism
nor the causal route to cognition is fully established. The primary-microglia
cultures use neonatal animals of both sexes; they are not aged-brain microglia.

RIPR-PD1 is an informative unfavorable intervention: checkpoint inhibition
expands T cells and increases microglial IFN responses without improving the
reported neurogenesis/nesting endpoints (Fig. 2; Results referring to S2K–M;
Fig. 7C). “Exhaustion” marker reduction or immune activation should not be
assumed to benefit the tissue.

<a id="aging-damage-and-repair-are-distinct-comparisons"></a>

#### Ageing, injury and repair comparisons

This study addresses **physiological aging-associated decline and its partial
functional improvement**. It does not impose a defined stroke, toxin or other
injury and then measure repair of that lesion. Intracerebroventricular pump
surgery is itself a possible inflammatory influence, acknowledged by the
authors; vehicle-operated controls support treatment comparisons under that
procedure, not an absence of surgical effects.

The main IL-10 sequencing comparison has young vehicle, old vehicle, and old
WT/D25K groups at two concentrations. There are **no young WT/D25K treatment
groups**. Therefore, it cannot estimate whether age changes the D25K-versus-WT
treatment effect. Age is a biological context and reference, not a fully tested
effect modifier. Nor does the short treatment and later behavioral assessment
establish durable cellular memory, full rejuvenation, lifespan extension or
restoration after injury.

The useful framing for Ravel is: **how does an aged immune environment alter
the net consequence of a cytokine intervention for a regenerative niche?**
This is an organizing direction, not an adopted new RQ or a claim of novelty.

<a id="how-strong-are-the-different-endpoints"></a>

#### Evidence by endpoint

| Evidence | What was measured | What should be retained in Ravel |
|---|---|---|
| Figs. 3–4 sequencing | Cell-type RNA, pathway/signature contrasts | Descriptive pooled-source evidence; not animal-level treatment estimates |
| Figs. 3H–J, 4F–J, 5 | Secreted cytokines in cultures; mouse-level microglial surface/staining endpoints; co-culture/blockade | Functional/perturbational evidence beyond RNA; assays and biological units remain separate |
| Fig. 6G–J | SVZ DCX-positive cells; olfactory-bulb DCX/EdU and NeuN/EdU-positive cells | Newborn-neuron-associated measurements, stronger than a clock score; no demonstrated integration, long-term survival or lesion repair |
| Fig. 7 | Nesting, Y-maze, novel-object recognition; open-field control | Behavioral evidence, with the comparison-specific qualifications below |
| Fig. 6A/K | Predicted transcriptomic ages and distance to a young/old expression reference | Molecular summaries, not independent proof of rejuvenation or function |

The neurogenesis experiment uses individual mice, with 8–9 old mice per group
combined across two experiments (Fig. 6 legend). D25K differs from old control
for NeuN/EdU-positive cells, but the plotted **D25K-versus-WT comparison is NS**
(Fig. 6J). Significance against control for one ligand does not establish its
superiority over the other ligand. The same distinction applies to nesting:
the D25K-versus-WT bracket in Fig. 7B is NS.

The cognition cohort compares old vehicle with old D25K; it has **no WT IL-10
arm**. After deaths/exclusions, Y-maze n=11/14 and novel-object recognition
n=13/11. Fig. 7G/H stars test each group against chance. One group significant
and the other not is not itself a treatment-group difference. Methods say
between-group tests are in Table S4, now recovered from the public publisher CDN. The [animal audit](RESULTS.md#cognition-and-attrition)
reproduces the direct tests and shows that neither establishes a significant
D25K-versus-vehicle difference. No causal chain from SVZ neurogenesis to cognition
was demonstrated; the paper explicitly leaves the mediating cells unresolved.

<a id="exact-relationship-to-the-repository"></a>

#### Relationship to prior studies

| Current repository evidence | Relationship to this paper | What it does not resolve |
|---|---|---|
| [Sx10-P01 / Saxton IL-10](../gate3_07_saxton_2021_il10/README.md), [current RNA results](../gate3_07_saxton_2021_il10/RESULTS.md) | Direct biological continuation of the published separation of myeloid suppression and T-cell stimulation, now in an aged neural niche | GSE160332 tests WT, super-10 and 10-DE in activated human CD8 cells; **D25K is absent**. This is not replication of its IFNG/GZMB pattern or an explanation of super-10's gene-specific effects |
| [Saxton extension results](../gate3_07_saxton_2021_il10/extensions_20261108/RESULTS.md) and [development dossier](../../docs/research_reviews/2026-11-08-saxton-reading/RQ_DEVELOPMENT.md) | Strengthens the need to specify recipient cells, exposure and interacting cell populations | Does not supply human engineered-IL10 × IL18 arms; does not rescue the Gorby mismatch or establish a universal affinity-response rule |
| [Sx22-P01](../gate3_08_saxton_2021_il22/README.md) | Related principle: a cytokine's net effect depends on recipient context and IFNs | Different ligand, receptor and tissue; no IL-22 B3/WT priming data or new evidence for Osmr induction |
| [A3](../../docs/research_dossiers/A3.md) | Useful age/reference-versus-history distinction in a myeloid niche | Brain microglia are not lung NAMs; no resolved injury, withdrawal or macrophage-memory comparison |
| [A25](../../docs/research_dossiers/A25.md) | Directly related age-dependent microglial context; A25 retains mixed held-out gain against flexible age | Young/old SVZ pooled interventions cannot validate A25's middle-age cortical component or establish a discrete state |
| [A26](../../docs/research_dossiers/A26.md), [A27](../../docs/research_dossiers/A27.md) | Related tissue-dependent CD8 state/repertoire biology; brain/lung and RIPR TCR data exist | Pooling removes individual animal attribution; brain/lung data are old-only and do not fill A26's paired age contrast or A27's state/animal requirements |

**Attribution:** the T-cell/IFN-mediated microglial response is already directly
tested by Navarro Negredo et al. (2026), Fig. 5. It should be treated as a
published premise when considering that mechanism. It is related evidence,
not a new mechanistic inference from Ravel's existing human CD8 RNA results.

The paper also does not introduce “immune regulation of aging” to an otherwise
age-free portfolio. Its value is connecting existing themes to a tested
engineered cytokine and a richer set of phenotypic readouts.

<a id="sensible-use-and-next-decision"></a>

#### Interpretation and remaining questions

**Owner-selected placement:** Gate 3-12 in the DuPage reading branch, with a cross-link to Gate 3A/Saxton IL-10. Its datasets
and study identity remain separate. The owner subsequently authorized technical execution under article-local
**Nn26-P01**. No global A ID, scientific acceptance or old-question retirement is created.

The owner's subsequent metadata request establishes the sequence in the
[current plan](ANALYSIS_PLAN.md): qualify the source
crosswalk, prioritize S4's animal-level outcomes, then inspect that single
object for a bounded **D25K-versus-WT description within each verified dose**.
The branches have separate eligibility requirements; an inaccessible outcome
table need not stop independent object-metadata work. Suppression-associated
and IFN-associated endpoints remain separate, including attenuation and null
differences. Pooling limits animal-level inference even if every file loads.

The [follow-up](METADATA_FOLLOWUP.md) recovers six BioSamples' collection dates,
ages and tissues, four treatment libraries' chemistry, and assay-specific
exposure/unit details. Main RNA figures and cognition use 0.02 mg/mL, whereas
olfactory-bulb neurogenesis methods specify 0.1 mg/mL. Random assignment is
reported for cognition; image acquisition and nest scoring are blinded.
S1/S4 now qualify endpoint-specific counts and direct behavioral statistics;
code dose aliases and some source discrepancies remain unresolved. No individual mouse identities were recovered
from the checked sequencing metadata.

For a genuinely new age-boundary question, compare the same ligand contrast in
young and old biological units under matched exposure and a defined functional
endpoint. A larger age-dependent divergence would support context dependence;
similar divergence would limit an age-specific interpretation. This requires
new data, a focused precedent review and fit-for-purpose precision, not merely
reanalyzing the present old-only intervention. Add injury conditions only if
the intended question is specifically post-injury repair.

Do not start by downloading all raw reads, refitting an aging clock, pooling
this dataset with Saxton, or treating cell-level P values as animal replication.
The source inventory and existing code already establish the relevant design
limits without a costly biological rerun.

<a id="literature-boundary-and-remaining-work"></a>

#### Published evidence and unresolved questions

The [dated source log](DATA_USAGE.md#search-and-access-log) records the bounded
2024–2026 context search, older direct precedents, access limits and versions.
Sanchez-Molina et al. (2022) provide a useful contrary boundary: chronic
astrocytic IL-10 overproduction impairs hippocampal neurogenesis/memory in a
different model. This prevents treating IL-10, duration and tissue compartment
as interchangeable. The 2025 Groh and Mason papers were identified as contextual
leads with different T-cell/microglial consequences, not fully audited here.
No novelty or laboratory-readiness claim follows from this search.

The [stage record](STAGE_STATUS.md) records nine successful verified runs,
including source/animal work and completed cloud qualification/description.
The failed first metadata execution is preserved separately. The authorized
main RDS was acquired and qualified; no FASTQ or optional biological object
was acquired. [RNA synthesis](RNA_RESULTS.md) retains mixed marker directions,
pooled units and unresolved alias/dose identities. No further environment
change is needed for this completed run; source holds remain scientific limits.

</details>

<a id="additional-display-archive"></a>

### Supplementary figures

[Approved public-data portfolio figures](portfolio_figures_20261113/README.md) (13 November 2026). Existing results and inference limits are unchanged.

</details>
