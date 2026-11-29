# M1 · Mann 2024 · How chronic stimulation changes the next T-cell response

What changes inside a CD8 T cell such that persistent stimulation yields a different response to its next stimulus? The study links selective PKC protein loss to responsiveness and the relative abundance of progenitor and terminal populations. Kinase abundance, substrate phosphorylation, cytokine competence and tumor control have different biological units.

**Starting evidence.** The owner completed the reading on 29 November 2026. This is a prospective, article-local reproduction and interpretation plan. The published outcomes were known when it was written. [Source paper](https://doi.org/10.1101/2024.09.26.615103) · [Literature context and source scope](README.md) · [Execution and output requirements](../../docs/handoffs/2026-11-29-nunez-mann/README.md)

**Biological unit and endpoint.** Preserve primary cell preparations for the four-day protein comparison, donor mice or recipient mice for the transfer experiments, mass-spectrometry samples and donors for human CAR-T assays. Technical lanes, phosphosites and sampled cells cannot substitute for those units.

## S0 · Establish which measurements can be reconstructed

Use the supplied September 27 bioRxiv v1. Map Fig. 1 coreceptor/kinase and subset comparisons, Fig. 2F primary-cell immunoblots, Figs. 3–5 functional and signaling assays, and Fig. 6 mouse and human endpoints. Seek full uncropped images, exposure, loading controls, replicate identity, phosphosite tables and sample assignments via the article, supplement links and public proteomics archives. Record which routes were tried. Fig. 6 cites GSE146771, GSE99254 and GSE98638 for human tumor RNA. These studies measure expression in tumors and cannot reproduce degradation in primary CD8 cells.

## S1 · Replay the protein evidence for differential signal interpretation

In Fig. 2F compare PKCθ and PKCη between four-day agonist and matched control in cultured primary cells. Quantify only identifiable unsaturated lanes with the required matched loading control and linear signal. Within each preparation compute the log₂ treated/control ratio separately for each isoform. Compare those two fold changes within the same preparation where available. Raw intensities from different antibodies have different scales. If only a representative panel is available, give the published direction and conditions and proceed to the separately qualified Fig. 1 and Fig. 2C/G functional comparisons. The agonist experiment models sustained PKC engagement; state separately what the antigen experiments measured.

## S2 · Connect protein loss to subset recovery and function

For Fig. 1 and Fig. 3 disaggregate progenitor and terminal frequencies, their denominators, absolute recovery and cytokine production upon restimulation. Keep treatment, time point and transfer cohort explicit. Compare the original study’s control, WT and stabilized-θ arms within the same experiment and retain null or discordant outcomes. An increase in progenitor frequency could arise from selective survival or expansion. Compare the within-state functional readout where available before inferring changed competence of individual cells.

## S3 · Evaluate downstream pathways and alternative explanations

Reproduce author phosphosite directions in Fig. 4 using matched condition and abundance controls, or read the author’s enrichment at the original assay level if raw tables are unavailable. Compare the MAPK/CDK and η-associated CK1 groups against their measured background. Fig. 5 proximity is distinct from kinase activity. Then evaluate CK1G2 perturbation with the tumor-bearing mouse as the unit (Fig. 6). A concordant functional effect supports a downstream contribution. Direct phosphorylation and a unique signaling route need independent evidence.

## S4 · Test how far the mouse result travels

Place the human repeated-stimulation CAR-T donor results (Fig. 6J/K) beside the mouse findings. Preserve paired donor identities when provided, broad inhibitor versus isoform-specific genetic perturbation, TNF versus IFNγ, and the small η-deletion effect on cytokines. Contrast chronic settings with evidence for early CD8 precursor plasticity. Return separate conclusions about protein loss, cell-state composition, cytokine capacity and in-vivo control.

## Figures and closeout

A per-preparation protein fold-change display only when source lanes qualify. Give independent panels to cell recovery, functional response and the human TNF/IFNγ comparison. Retain a credit and panel locator for any paper-only evidence. Each new plot must link its input values, labels, transformation, script and run receipt. Return the [shared closeout package](../../docs/handoffs/2026-11-29-nunez-mann/README.md#paper-package) with the biological result, consequential alternative and missing discriminator for each eligible comparison.
