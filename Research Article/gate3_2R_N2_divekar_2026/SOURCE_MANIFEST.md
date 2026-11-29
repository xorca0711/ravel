# Sources and reproducibility · Di26-P01

Study source is bioRxiv v1, posted 22 October 2026, DOI 10.64898/2026.10.21.760774, PMID 42996187 and PMC13738763. Sources were fetched in the Ravel cloud session on 29 November 2026, Asia/Seoul. [Version of record used here](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738763/)

The dispatched branch was explicitly fetched to an isolated checkout at `32ed3cfb0f36abbca64e2bd75fc9ac3a714ae36a`. Its requested `git ls-tree -r -z` returned exactly 14 records and SHA-256 `2736aed1f0758a977206be86eead5573f4be4c5ba5d9b48a3eaa26f32ee28f44`. During fetch, GitHub's recursive tree API independently supplied the same manifest and the recovered handout files were checked against each blob ID. The pinned checkout then provided direct Git verification.

| Public route and locator | What it returned | SHA-256 of saved response or member |
|---|---|---|
| [Europe PMC fullTextXML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13738763/fullTextXML) | v1 text, captions and data-availability statement | `772940e4cfdb4304e9c3b5c422a28c10a6e5643fd9de9618889ad41b0041e4d4` |
| [Europe PMC supplementaryFiles](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13738763/supplementaryFiles) | ZIP containing ten tables, supplementary figures and figure images | `aa3714d73b3c42774cf224b418f01d9ff6ecc1f11c76f90816e2901e78025139` |
| Member `media-1.pdf`, Table S1 | Humagne A guide enrichment | `4870e6aef50a56949c8883762e4f19c64d24713ea9da7c3dcdc82b40db3e1fba` |
| Member `media-2.pdf`, Table S2 | Humagne B guide enrichment | `3f90a91473965822dc3734ee6be3b5b9e24446187dc41e08158ca7e1b00d848a` |
| Member `media-3.pdf`, Table S3 | N-terminal APEX2 at 24 h | `e0753e2260c25166c387fe6999e7afb73b972321af329ac53a0e0968aae64d5d` |
| Member `media-4.pdf`, Table S4 | C-terminal APEX2 at 24 h | `b9086978837b6cef0f2c2ab67f574fbb34ecb51efd5de320755271cf3895b743` |
| Member `media-5.pdf`, Table S5 | Positive APEX2 hits, 48 h assignment per PDF title and Fig. 3C | `e1d4b80e77c299d68a9746cc1af28df1e64f1e6fa0288f136a2acb672d1f0bc9` |
| Member `NIHPP2026.10.21.760774v1-supplement-11.pdf` | Supplementary figure and method locators for readback | `ed31cb751a6e7a89a3a9b98b5c08cfa46037c8e5180e18f00ebab52dbcf4d7db` |
| [NCBI SRA ESearch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term=PRJNA1477060&retmode=json) | Zero hits | `d42b9b10d2bd36969aebd64244e9376a87e8d80e8415f99c3d2faa390a21664a` |
| [NCBI BioProject ESearch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term=PRJNA1477060&retmode=json) | Zero hits | `d42b9b10d2bd36969aebd64244e9376a87e8d80e8415f99c3d2faa390a21664a` |
| [ENA public run report](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1477060&result=read_run&fields=run_accession%2Cstudy_accession%2Cfastq_ftp&format=tsv) | Header only | `4a15d53d233e1ad802f2845568406fc79a0747f57792e3c525d80d931d11bb3c` |

S1–S5 are author-processed, and no raw primary study file entered the calculations. Table extraction preserves the printed numeric precision, and schema fields name the original scale. The visible guide ID can be clipped or carry a PDF artifact. The scored S2 pages do not provide a recoverable no-site group with paired scores. Its last 18 pages list targets without score columns. The aggregate author tables supply no culture IDs.

## Rerun

From the pinned repository with the delivered changes applied, restore the five PDFs into `raw_data/second_round/N2/supplements/`. Python 3.12, PyMuPDF 1.26.6, NumPy 2.3.5 and Matplotlib 3.10.8 were used. The independent PDF check uses Poppler's `pdftotext`. Use a new run ID for any replay.

```bash
contract="Research Article/gate3_2R_N2_divekar_2026/supplement_contract_v2.json"
python analysis/scripts/research_gate.py preflight "$contract" --inputs
python analysis/scripts/research_gate.py run "$contract" --run-id n2_divekar_2026_supplement_v2_replay
python analysis/scripts/research_gate.py verify analysis/research/runs/n2_divekar_2026_supplement_v2_replay/receipt.json
```

The first frozen supplement run dropped two OSBPL9 rows, one per library, carrying an extraneous PDF identifier prefix. The independent Poppler check detected the discrepancy. v2 independently matches every printed numeric pair by page across the five PDFs. The v1 contract and evidence are preserved. The focal score arithmetic was recomputed using Decimal, and all four v2 figures were visually inspected.

[Archived S0 receipt](../../analysis/research/runs/n2_divekar_2026_source_v1/receipt.json) · [S0 replay](../../analysis/research/runs/n2_divekar_2026_source_v1_replay/receipt.json) · [Supplement v1 receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v1/receipt.json) · [Supplement v2 receipt](../../analysis/research/runs/n2_divekar_2026_supplement_v2/receipt.json)
