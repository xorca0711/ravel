# Reproduce Mn24-P01

Base Git revision `32ed3cfb0f36abbca64e2bd75fc9ac3a714ae36a`. The archive retains repository-relative paths. The handout tree manifest is NUL-separated with 14 records and SHA-256 `2f2109d60c9b73bf40d2952ed031b4dca3887621693d28a1093f235b7da35894`.

The integrated checkout contains the frozen CRC contract, the exact derived tables and the original deposited-data plot. The [original source manifest](../../docs/handoffs/2026-11-29-nunez-mann/source-records/mann-public-sources.tsv) identifies the accession files and their hashes. Retrieve the two GEO inputs from the repository root before a new replay.

```bash
mkdir -p raw_data/second_round/M1
geo=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE146nnn/GSE146771/suppl/GSE146771_CRC.Leukocyte.Smart-seq2
curl -fL "$geo.Metadata.txt.gz" -o raw_data/second_round/M1/crc_meta.tsv.gz
curl -fL "$geo.TPM.txt.gz" -o raw_data/second_round/M1/crc_tpm.tsv.gz
p='Research Article/gate3_2R_M1_mann_2024'
python analysis/scripts/research_gate.py preflight "$p/crc_context_v1.json" --inputs
python analysis/scripts/research_gate.py run "$p/crc_context_v1.json" --run-id m1_mann_2024_crc_context_v1_replay
python analysis/scripts/research_gate.py verify analysis/research/runs/m1_mann_2024_crc_context_v1_replay/receipt.json
```

Matplotlib 3.10.8 generated the original plot. Compare result tables across environments before comparing image digests, as font and renderer versions can affect PNG bytes. The exact TPM rows are included in the run's `cell_values.tsv` with the GEO cell, source sample and cluster identifiers. The main and supplementary paper PDFs were used as published-panel evidence.

The bundle's verification directory retains the exact source URLs, hashes, retrieval outcomes and literature-search responses. The only numerical endpoint executed was the GEO sample-level transcript comparison. The original draft remains available for source qualification of Fig. 2F.
