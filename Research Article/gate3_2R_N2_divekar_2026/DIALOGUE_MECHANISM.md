# Can an inflammatory flare change how epidermal cells repair the next injury?

**Di26-P01 · Biological reassessment · 27 December 2026**

[Primary studies and search record](DIALOGUE_MECHANISM_SOURCES.md) · [Article overview](README.md) · [Earlier literature synthesis](LITERATURE.md)

**Keep the question about inflammatory memory. Treat WTAP as a candidate for establishing it.** There is a plausible route from a short-lived change in RNA regulation to a lasting difference in how skin repairs itself. The strongest evidence concerns the ability of epidermal cells to remember inflammation. The weakest link is whether WTAP-dependent RNA methylation during an atopic dermatitis (AD) flare gives those cells a lasting change in chromatin. No study reviewed here connects all three steps in the same system.

The question that motivated this review was whether inflammation alters WTAP regulation during keratinocyte differentiation, leaving a persistent defect after clinical recovery that contributes to recurrence. The distinction that matters is **what the cell retains after the initiating signal has gone**. WTAP could return to baseline while a consequence of its earlier activity persists. Conversely, continued WTAP expression could simply reflect ongoing inflammation.

## Published starting point

### 1. Does inflammation change the RNA methylation machinery in epidermal cells?

**There is direct evidence for an epidermal response. Its direction and dependence on WTAP remain open.** WTAP helps organize the complex that deposits N⁶-methyladenosine (m⁶A) on RNA. METTL3 is its catalytic component. Their RNA abundance, protein abundance, assembly and modification of particular transcripts are different measurements.

[Tan et al., Figs. 2–4](https://www.jidonline.org/article/S0022202X23031135/pdf#page=5) found higher WTAP in AD lesions and showed that changing WTAP affected cultured human keratinocytes. That establishes a reason to study WTAP in active disease. The two observations leave the upstream question open. Does a flare change WTAP function in the cells that will outlast the lesion?

[Cui et al., 2024, Fig. 1 and Fig. S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446281/) found **lower** epidermal METTL3 and RNA m⁶A during skin inflammation. In two mouse models, METTL3 recovered by day 30. Reducing epidermal METTL3 also changed inflammatory severity through lipid metabolism and neutrophil recruitment. This creates a serious alternative explanation for any later repair difference. The first injury itself may have changed. Measurements of WTAP and METTL3 in different cells and cohorts cannot establish that total writer activity rises or falls together.

### 2. Can a transient change in RNA methylation leave durable chromatin?

**There is a mechanism in other settings and a preliminary lead in skin.** In [Divekar et al., preprint, Figs. 2–3 and S5](https://www.biorxiv.org/content/10.64898/2026.10.21.760774v1.full), losing WTAP impaired the establishment of targeted silencing. Removing writer factors after CLTA was silent produced little reactivation during the short observation period. Tethering WTAP together with DNA methylation machinery enhanced promoter methylation relative to the DNA machinery alone, especially at CD55. The study leaves room for a contribution from protein assembly as well as RNA modification. Its engineered promoters differ from inflammatory regulatory elements in basal keratinocytes.

The closest skin evidence is [Cui et al., 2026, meeting abstract 0674](https://www.jidonline.org/article/S0022-202X%2826%2901985-8/pdf#page=1). The authors report that loss of keratinocyte METTL3 attenuated the wound-healing advantage seen after prior skin inflammation. They implicate FOS and EP300 RNA regulation and histone H3K27 acetylation. The human observation concerned treated psoriasis, the functional result came from mice, and the molecular work included cultured cells. The abstract cannot determine whether METTL3 acts during the flare, recovery or wound response. It provides preliminary support for a link to chromatin and no direct test of WTAP in AD.

**The direction of DNA methylation matters.** [Cowley et al., Fig. 5H and Fig. S8D](https://pmc.ncbi.nlm.nih.gov/articles/PMC13295011/) found that long-lived memory regions in mouse epidermal stem cells retained *lower* DNA methylation after inflammation. Shorter-lived regions gradually regained methylation. A regulatory region that remains accessible and responds faster fits this observation. Applying the CRISPRoff model of methylation gain and silencing directly to the same region would predict a different outcome. A separate route through silencing of a gene that restrains the response remains conceivable, but this review identifies no such WTAP target in AD.

### 3. Does the retained state change a later response?

**The clearest evidence is in mouse epidermis. Its clinical consequence depends on the challenge.** [Naik et al., Figs. 1, 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5808576/) connected previous inflammation to persistent epidermal accessibility, faster responses to wounding and accelerated repair. Loss of AIM2 removed the repair advantage. [Larsen et al., Figs. 4–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC8500942/) separated the stages. STAT3 contributed to opening memory regions during inflammation, yet rapid recall could proceed without STAT3 later. This is a precedent for an early factor whose continuing presence is unnecessary for recall. Whether WTAP behaves this way remains unknown.

In people, [Shibata et al.](https://pubmed.ncbi.nlm.nih.gov/41541552/) found residual accessibility in keratinocytes from healed psoriatic skin. In AD, [Bangert et al.](https://pubmed.ncbi.nlm.nih.gov/33483337/) found persistent immune populations during treatment. In an allergic skin model, [Kwong et al., preprint, Fig. 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC13780667/) implicate fibroblasts and resident CD8 T cells in an amplified response to repeat challenge. A tissue can remember inflammation through several compartments. Faster repair of a wound and greater susceptibility to another flare can therefore have different explanations.

## Repository observation

These are **previously exposed, exploratory results**. The review added no numerical analysis. Paths for the later phases refer to the analysis worktree at commit `256b2b5e` in this article directory. No new cohort was created by repeating a comparison.

| Earlier observation | What it changes biologically | Evidence |
|---|---|---|
| IL-4 and IL-13 gave small, normalization-sensitive WTAP RNA shifts in two donor skin models. | Weak support for uniform transcriptional induction by these cytokines. Target-specific m⁶A activity remains unmeasured. | [Phase 5A](DIALOGUE_RESULTS.md#5a-acute-cytokines) · [donor estimates](../../analysis/research/runs/dv26_acute_v1/acute.tsv) |
| The same whole-skin resource used by Tan gave higher lesional WTAP in 22/27 donors. A separate atlas gave lower keratinocyte RNA in 8/10. The KC5 versus KC4 lesion contrast had a consistent direction in six eligible donors, but the marker-defined population changed composition. | Cell identity and sampling matter. A granular-cell contrast during active disease cannot locate a lasting memory in basal progenitors. The discrepancy between cohorts remains unresolved. | [Phase 8](DIALOGUE_SKIN.md) · `DIALOGUE_TAN.md`, Fig. 16 · `DIALOGUE_NINE.md`, Fig. 17 · `DIALOGUE_TEN.md`, Fig. 22 |
| Wounding raised mouse *Wtap* RNA in both histories. The difference in responses was sensitive to baseline choice. The accessibility shift near *Wtap* was inconsistent over time. | Weakens the idea that more *Wtap* transcription marks recall. An early WTAP effect could leave a change at another gene. The mouse material comes from Naik et al. | `DIALOGUE_RECALL.md`, Fig. 20 · `DIALOGUE_TEN.md`, 10C |
| None of nine treated samples supported the proposed granular-state comparison. The clinical table lacked individual links to WTAP. Treated and uninvolved skin could look similar while differing from healthy skin in water loss. | Persistence in matched recovered cells remains unestimated. Ongoing immune signals and incomplete barrier recovery can both mimic a history effect. | `DIALOGUE_RECALL.md`, Fig. 21 · `DIALOGUE_TEN.md`, 10A–B and 10D, Figs. 22–23 |

## What this question could add

The useful contribution is **distinguishing a role during the first episode from a role in ordinary repair**. The 2026 abstract already makes a broad METTL3–skin memory connection. What remains unresolved is whether WTAP-dependent RNA modification during the first episode leaves a regulatory change that survives recovery in the epithelial lineage and alters its later function. The comparison has value even if the outcome is faster recovery or no impairment. An AD recurrence claim requires separate evidence linking the same recovered site to later disease.

## Current hypothesis and rival

> During an inflammatory flare, WTAP-dependent RNA methylation may help long-lived epidermal progenitors establish a regulatory state that persists after inflammation subsides. When the skin is injured again, their descendants may restore the barrier differently.

This preserves the original biological question. The proposed carrier is chromatin at selected regulatory regions. A specific target, direction of methylation, duration, and benefit or harm remain unknown. Normalization of WTAP RNA is compatible with this model. A lasting WTAP RNA difference is neither necessary nor sufficient evidence for it.

**Strongest rival.** An altered first injury, incomplete barrier recovery or signals from resident immune cells and fibroblasts could account for later differences. In addition, an inflammatory episode might select a different population of progenitors. A change retained by the population could then reflect which cells survived. Even an epithelial contribution can coexist with a niche contribution.

## What the comparison would teach

For the epithelial question the independent unit is a donor or animal, with cells and sites nested within that unit. Compare the response to the same later challenge in previously inflamed and unexposed epithelium. Ask whether that **difference between histories** changes when the writer's function differs only during the initial episode. Distinguish this from writer dependence at recall. The first injury burden, recovery of local inflammation and barrier function, current signaling and cell identity need to be comparable or explicitly accounted for. If they differ, the specific claim about establishment remains ambiguous.

| Observation | Interpretation |
|---|---|
| An early WTAP-dependent change in RNA m⁶A precedes a persistent regulatory difference after recovery. The later barrier response depends on that early exposure even with comparable current conditions. | Supports establishment. Showing that the retained regulatory change itself mediates repair would require evidence that changing it alters recall. |
| WTAP alters repair similarly in both histories, or only matters at the second challenge. | Supports an acute repair role. It weakens the proposed role during establishment. |
| A history effect survives recovery but remains unchanged when early WTAP function is effectively disrupted under comparable conditions. | Supports memory through another route and weakens WTAP as a necessary factor. A WTAP effect without evidence of RNA catalysis leaves a scaffolding mechanism open. |
| A molecular difference persists without a later functional difference, or the response tracks current immune signals or barrier leakage. | The first outcome supports a molecular trace only. The second favors ongoing tissue conditions. Neither establishes epithelial memory of repair. |

## Hypothesis schematic

**Proposed sequence, with a different readout at each step**

| Initial flare | After local recovery | Same later injury |
|---|---|---|
| WTAP complex function and m⁶A on relevant RNA | Accessibility, histone state or DNA methylation at a linked regulatory region in the same lineage | Change in barrier restoration relative to an unexposed history |
| Acute inflammation and cell selection can differ here | Persistent immune signals or a leaky barrier can remain here | Ordinary wound repair can depend on WTAP here |

The first row is a hypothesis. The second gives alternatives at each stage. Filaggrin protein can contextualize differentiation. Barrier permeability and its recovery provide the functional endpoint. A separate versioned mechanistic figure remains pending for this article-local candidate.

## Next literature check

Revisit the model if a full report of abstract 0674 becomes available, if a skin study separates early WTAP function from catalytic activity and later recall, or if a human study links recovered epidermal chromatin, barrier function and recurrence in the same sites. Further rankings of WTAP expression or nearby accessible regions cannot fill those gaps. Numerical extensions are paused. [Search methods, access limits and source locators](DIALOGUE_MECHANISM_SOURCES.md)
