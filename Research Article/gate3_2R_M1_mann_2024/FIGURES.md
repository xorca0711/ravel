# Mn24-P01 figure gallery

## GSE146771 · PRKCH and PRKCQ across colorectal tumor CD8 states

![Paired colorectal tumor sample expression](../../analysis/research/runs/m1_mann_2024_crc_context_v1/crc_paired_tpm.png)

Both panels use author-processed Smart-seq2 TPM and the corresponding GEO metadata. Each line connects CD8-GZMK and CD8-LAYN from one of seven GEO sample codes with both clusters. Transform each cell to log₂(1 + TPM), including zeros, then calculate the sample-by-cluster mean. TPM values are processed expression and the published Mann panel used an integrated analysis. The left panel measures PRKCH transcript and the right panel measures PRKCQ transcript. [Source accession](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE146771) · [Generating script](scripts/crc_context_v1.py) · [Contract](crc_context_v1.json) · [Cell source values](../../analysis/research/runs/m1_mann_2024_crc_context_v1/cell_values.tsv) · [Sample summaries](../../analysis/research/runs/m1_mann_2024_crc_context_v1/sample_summary.tsv) · [Paired contrasts](../../analysis/research/runs/m1_mann_2024_crc_context_v1/paired_contrasts.tsv) · [Result receipt](../../analysis/research/runs/m1_mann_2024_crc_context_v1/receipt.json)

The [closeout](CLOSEOUT.md) credits the published-only panels and records the inputs needed for new plots of protein abundance, cell recovery, mouse function and human TNF/IFNγ.
