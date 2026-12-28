# Biological rationale of the A-series questions

27 December 2026 · [Working priorities](../../../RQ_Specified/README.md) · [Waiting on data](../../../RQ_Specified/WAITING_ON_DATA.md) · [Retired questions](../../../RQ_Specified/Retired/README.md) · [Sources and search limits](SOURCES.md)

**A12 is the earlier question I would take to a lab discussion.** It has a
patient-level observation, an unfavorable comparison in another compartment
and a biological explanation that could be wrong. A33 offers a sharper
functional question if a lab already studies activated regulatory T cells.
It remains retired on the available data. Among the later questions, A39
has an unusually clear ambiguity about what the measured sample represents.

The review covers all 45 dossiers. I asked what the source paper had already
established, what changed after the analysis, and which observation could
distinguish two explanations. The same standard applies to every question.
The records do not establish individual authorship for every step. The review
leaves the owner's decisions, registered hypotheses and claim grades unchanged.
A question can justify discussion while the available evidence falls short
of a case for starting a new animal study.

## Five comparisons

<a id="a12"></a>

### A12 · Recipient context in lung adenocarcinoma

In [12 paired patients](../../../RQ_Specified/A12_recipient_context/README.md),
adding the recipient index reduced held-out error for an inflammatory RNA
score in the candidate AT2 compartment (RMSE 0.4271 to 0.3244). Seven patients
improved. The same addition worsened the fibroblast result (0.2098 to 0.2283).
In the [component analysis](../../../RQ_Specified/A12_recipient_context/reports/IL1_COMPONENTS_V1_RESULTS.md),
epithelial *IL1RAP* rose while *IL1R1* fell. A story based on more receptor
RNA alone has difficulty explaining that combination.

[Peng et al.](https://doi.org/10.1016/j.ccell.2025.10.004), Figs. 4D and 5E/K,
describe specific epithelial states and inflammatory neighborhoods in the
same source study. The relative abundance of those states could produce a
predictive index even if cells of a given state respond identically.
[Ciminieri et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12042164/),
Fig. 1B–F, also show that fibroblast exposure history matters in an organoid
model. A poor prediction in the human fibroblast compartment leaves that
biology open.

**Question for discussion.** Among comparable epithelial cells from independent
patients, does the receptor and inhibitor configuration predict the response
to a comparable IL-1 input? If the difference disappears within a cell state,
the index may describe tissue composition. If it survives and distinguishes
IL-1 from a broader inflammatory response, the recipient hypothesis gains
support. A difference shared with other inflammatory inputs would favor
general responsiveness. The original score is an RNA proxy. Its overlapping
training sets and reuse of the same patients preclude a claim of independent
validation.

<a id="a33"></a>

### A33 · Basal expression and evoked amphiregulin release

The [Wang comparison](../../../Research%20Article/gate3_10_wang_2018_ezh2/RESULTS_V1.md#s4--five-exposed-genes-across-separate-activation-contexts)
has lower *Tigit* and *Prdm1* RNA but higher *Areg* RNA in cultured
Ezh2-deficient Tregs. The [DuPage and Peeters comparisons](../../../RQ_Specified/Retired/A33_ezh2_tigit_areg_output/README.md)
vary with cell state and culture. The panels were selected with prior outcome
knowledge. Library counts cannot substitute for verified independent animals.

[Panetti et al.](https://doi.org/10.1038/s41590-025-02300-w), Figs. 5e and 6j–l,
connect TIGIT and TCR signals, Blimp-1 and AREG induction in a primed immune
context. [Arpaia et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4603556/),
Fig. 6A, show another route to secreted AREG through IL-18 or IL-33. A cell
could therefore express abundant *Areg* at baseline and still have little
additional response to TIGIT.

**The discriminating quantity is the extra AREG released after TIGIT
engagement**, relative to the matched activation condition in each genotype.
A smaller increment in the deficient cells would support the registered
prediction if recovery, viability and activation were comparable across
independent preparations. Similar increments would weaken it even if basal
RNA differed. Neither outcome alone assigns mediation to Blimp-1 or measures
tissue repair. Further work on the same expression matrices cannot supply
the missing response.

<a id="a39"></a>

### A39 · Cellular origin of the gastric RNA signal

[Nabhan et al.](https://doi.org/10.1073/pnas.2606113123), Fig. 3G, already
identify the *Becn1* gastric signature. In the [four-marker comparison](../../../Research%20Article/gate2_N2_nabhan_2026/reports/PHASE57_RESULTS.md),
*Becn1* and *Atg16l1* had similar changes in a chromatin-linked RNA subset
(−0.179 and −0.162), yet their gastric scores differed (+2.600 and +0.323).
These are measurements of whole wells from the source screen. A simple
account in which losing that subset predicts the gastric response fits poorly.

The paper describes *Trp53* as a growth comparator without gastric induction.
Ravel's [same-plate descriptive score](../../../analysis/research/runs/nb3_autophagy_v1/summary.tsv)
is positive (+1.272). The authors' signature call and the median four-gene
contrast require a matched scoring and uncertainty check before treating
that difference as a disagreement. The A39 question does not depend on it.

**What would matter.** If both programmes occur in the same target-engaged
cells across independent preparations, a mixed cellular state becomes
plausible. If different populations account for them, the well average
mainly raises a composition or survival question. A single time point would
still leave the direction of any fate change unknown.

<a id="a18"></a>

### A18 · Neighboring clone size and alveolar identity

[England et al.](https://doi.org/10.1016/j.stem.2025.01.011), Figs. 5G–J
and 6E–F, already distinguished a proximity gradient in wild-type clone
growth from the pattern of pro-Sftpc loss. The [deposited-data analysis](../../../Research%20Article/gate2_C2_england_2025/RESULTS_FOLLOWUP.md)
is valuable because the early size gradient survived two summaries while
the later gradient was less stable. Inconsistent marker slopes do not
establish independence from distance. The [spatial-unit audit](../../audits/2026-09-28-england-paper-rqs/REPORT.md)
also limits animal-level inference. I would use this as a critical reading
example. Two causal signals would require evidence beyond the two slopes.

<a id="a4"></a>

### A4 · Wnt history and later inflammatory response

[Choi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7487779/) explicitly
suggested comparing the Il1r1 and Axin2 populations in their Discussion.
The [A4 record](../../../RQ_Specified/Retired/A4_wnt_history_il1_response/README.md)
asks something narrower. Can a lineage with documented prior Wnt response
acquire IL-1 responsiveness, or do lineages already capable of responding
preferentially survive or expand? Separate measurements at two times can
fit either explanation. Even a shared lineage label could conceal selection
among different descendants. I would revisit this question only with a
source that connects earlier state, later response and differential survival.

## Assessment by question

Each identifier links to its dossier, including the originating studies and
the evidence behind the assessment. The accompanying pages group questions
by their recorded working status. The table below follows identifier order
so that related alternatives remain visible across those groups.

| Question | Scientific contribution and remaining limitation |
|---|---|
| [A0 · Epithelial conservation](../../research_dossiers/A0.md) | The failed lung-to-intestine transfer sets a useful boundary. Matching transition states independently matters more than adjusting the gene set after seeing the failure. |
| [A1 · Regulatory competence](../../research_dossiers/A1.md) | A prediction about later AT1 maturation is meaningful if early chromatin adds information among RNA-similar cells. Library and follow-up timing remain entangled. |
| [A2 · AREG delivery](../../research_dossiers/A2.md) | A delivery hypothesis needs evidence of ligand reaching its recipient. Source RNA could rise without changing effective input. Read with A9. |
| [A3 · Macrophage history](../../research_dossiers/A3.md) | The small residual post-pulse signal warrants a timing and cell-origin check. Control timing and unresolved environmental exposure make a claim of memory premature. |
| [A4 · Wnt and IL-1 history](../../research_dossiers/A4.md) | [Lineage selection](#a4) is the useful alternative. The source paper already raised the reporter comparison. |
| [A5 · Developmental reuse](../../research_dossiers/A5.md) | Opposing member directions narrow what the shared panel describes. Junction RNA cannot establish a functional seal, the order of repair or developmental recapitulation. |
| [A6 · IPF macrophages](../../research_dossiers/A6.md) | One control donor supports one key proliferating-state comparison. Resolving donor coverage is worthwhile before nominating an effector. A shift in abundance can itself matter. |
| [A7 · CEBPA dependence](../../research_dossiers/A7.md) | This is a real interaction question. A state assigned after loss can be a consequence of the perturbation. Only an independently defined starting state addresses differential susceptibility. |
| [A8 · AT1 maturation](../../research_dossiers/A8.md) | An early predictor of later output would add to A5. Concurrent, depth-sensitive RNA measurements leave both the temporal prediction and lineage contribution open. |
| [A9 · AREG reception](../../research_dossiers/A9.md) | Lower receptor and feedback RNA could have different implications for sensitivity. This becomes distinct from A2 only at comparable effective ligand input. |
| [A10 · Organoid growth](../../research_dossiers/A10.md) | Useful prediction exercise. Measurements from the same time point and poor plate transfer give little reason to claim a forecast of later growth. |
| [A11 · Lesion RNA](../../research_dossiers/A11.md) | A duplicate feature slightly outperformed the lesion addition in eight patient pairs. Independent, equal-capacity prediction is justified before interpreting a lesion-specific programme. |
| [A12 · Recipient context](../../research_dossiers/A12.md) | [The opposite prediction results](#a12) give a reason to focus on epithelium. The result remains compatible with population mixture or general inflammation. |
| [A13 · Fibroblast contribution](../../research_dossiers/A13.md) | The proxy worsened held-out prediction. A specific independently supported fibroblast product could justify a new comparison. The present screen does not select one. |
| [A14 · Recovery after withdrawal](../../research_dossiers/A14.md) | Published withdrawal data already motivate recovery. Linking exposure duration to later absolute mature output at comparable recovery times would be the additional result. |
| [A15 · Integrin activation](../../research_dossiers/A15.md) | The general activation mechanism is established. The corrected matrix RNA signal cannot distinguish active ligand from total supply or changes in epithelial state. |
| [A16 · CD177 attribution](../../research_dossiers/A16.md) | Attenuation after matching makes the source of the marker the first issue. Prediction of later response is conditional on credible epithelial attribution. |
| [A17 · Clonal persistence](../../research_dossiers/A17.md) | An informative completed simulation. Unequal detection can erase a difference between growth models, which explains why another fit to terminal sizes would be inconclusive. |
| [A18 · Wild-type neighbors](../../research_dossiers/A18.md) | [The paper already separates the two readouts](#a18). Preserve the audit of spatial dependence and missing clone links. |
| [A19 · Fzd withdrawal](../../research_dossiers/A19.md) | A real trade-off could exist between mature output and remaining reserve. The starting population and selective survival could also explain the apparent change. |
| [A20 · Fzd2 and Fzd1](../../research_dossiers/A20.md) | An early pool deficit and a later maturation deficit have different implications. Receptor expression and function in separate donors do not establish differential support. |
| [A21 · Fzd4 and capillaries](../../research_dossiers/A21.md) | The endothelial expression context survives. The inconsistent cycling result weakens the self-renewal argument. Vascular function and survival are still plausible alternatives. |
| [A22 · Epithelial identity](../../research_dossiers/A22.md) | The broad predictor failed plate transfer. An extracellular fibroblast response per comparable amount of viable epithelium is a narrower test of the focal observation. |
| [A23 · Phosphate transport](../../research_dossiers/A23.md) | The external case comparison failed to reproduce the proposed marker pattern. A static cell fraction cannot separate entry from persistence, and transporter RNA cannot resolve activity. |
| [A24 · Bladder stroma](../../research_dossiers/A24.md) | Opposing compartment patterns challenge a generic senescence account. There is no identified stromal factor with an independently observed barrier effect. |
| [A25 · Microglial ageing](../../research_dossiers/A25.md) | The two middle-aged holdouts disagree against flexible age. This is a useful limit on a discrete-state claim, especially with only two animals at that age. |
| [A26 · CD8 tissue contrast](../../research_dossiers/A26.md) | Insufficient paired marrow coverage leaves the contrast unestimated. The main obstacle is coverage per animal, independent of how many cells can be pooled. |
| [A27 · CD8 redistribution](../../research_dossiers/A27.md) | The dependence on receptor eligibility is informative. A within-state effect needs state assignments independent of clone size and evidence of comparable recovery. |
| [A28 · Th17 RNA arms](../../research_dossiers/A28.md) | Decomposition explains why a composite score can move against inflammatory transcripts. Two animals and aggregate RNA cannot show two functions varying independently in the same cell. |
| [A29 · PGAM and effector output](../../research_dossiers/A29.md) | The PEP mechanism has a published precedent. The stress, proliferation and metabolic alternatives make this a mechanism comparison. Transcript scores do not identify the operative route. |
| [A30 · CSF and blood](../../research_dossiers/A30.md) | A paired donor association survives narrower support. Selection of cells entering CSF remains a serious alternative to local induction. This is a useful human observation. |
| [A31 · GRIA1 in fibroblasts](../../research_dossiers/A31.md) | An acute receptor-dependent response would be informative, including a credible negative result. Heterogeneous partner RNA and overlapping donor sources leave receptor function speculative. |
| [A32 · Myeloid ARG1](../../research_dossiers/A32.md) | A decrease in matrix and an increase in mature epithelial output need separate evidence. The joint outcome is biologically useful, but the current studies do not link both outcomes in the same units. |
| [A33 · TIGIT and AREG](../../research_dossiers/A33.md) | [Evoked release](#a33) can diverge from the basal transcript. Activation state, survival and receptor availability remain credible explanations. |
| [A34 · CCR2 and fitness](../../research_dossiers/A34.md) | The Wang direction is unstable under library omission. Separating cell movement from recovery makes sense, but the evidence for a transferable receptor deficit is weak. |
| [A35 · IGFBP4 source](../../research_dossiers/A35.md) | The RNA signal warrants source qualification. Until intact protein is attributed to the cells in question, downstream IGF modulation remains a second, unsupported step. |
| [A36 · Later neuronal output](../../research_dossiers/A36.md) | Short-term marker representation and survival of newly generated neurons are different quantities. The longer-term question is coherent despite mixed short-term results. |
| [A37 · Fibroblast recovery](../../research_dossiers/A37.md) | A lag between epithelial and stromal RNA recovery is plausible. Differences in capture across arms could explain the apparent sequence, and epithelial function is unmeasured. |
| [A38 · Spatial proximity](../../research_dossiers/A38.md) | The effect depends on the neighborhood definition and comparator. Local injury severity is a strong alternative to an effect specific to CTHRC1-positive fibroblasts. |
| [A39 · Gastric programme](../../research_dossiers/A39.md) | [Coexpression versus mixture](#a39) remains open even though the gastric signal itself is published. The comparator perturbations help define the question. |
| [A40 · MARCO and TIM-4](../../research_dossiers/A40.md) | The marker trajectories separate in some contexts. Cargo association could reflect a cell's previous uptake or selective survival, leaving prospective uptake per surviving cell unresolved. |
| [A41 · Shared regulation](../../research_dossiers/A41.md) | Very weak genome-wide concordance argues against a general shared programme. A few common decreases motivate a locus-specific question only if timing and binding can be compared. |
| [A42 · Alveolar recovery](../../research_dossiers/A42.md) | A late difference could reflect greater initial injury. The endurance result in both arms makes it a poor stand-in for a lung-specific recovery mechanism. |
| [A43 · Promoter persistence](../../research_dossiers/A43.md) | Three loci survive the omission check. Consistency while SIRT3 is present says little about persistence after withdrawal or functional recall. The three loci are follow-up selections. |
| [A44 · Recipient marrow](../../research_dossiers/A44.md) | A host-cell effect persisting after donor clearance is an intelligible question. Persistent donor cells or ongoing inflammation could explain the present results without host memory. |
