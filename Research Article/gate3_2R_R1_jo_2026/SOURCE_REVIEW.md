# Jo source review · 30 November 2026 (Asia/Seoul)

| Route | Qualification |
|---|---|
| [bioRxiv DOI API](https://api.biorxiv.org/details/biorxiv/10.64898/2026.07.12.738073) and [PMC v1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13404888/) | v1 July 17, DOI 10.64898/2026.07.12.738073. PMC HTML SHA-256 `0895250b262f6eceedd0e4157be8f83e11cd2f92484928d4c92a56e041280e0d`. |
| [PMC Figure 4 asset](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ee53/13404888/4dc876ad9c67/nihpp-2026.07.12.738073v1-f0004.jpg) | SHA-256 `679f6c3b968cf4c60099fad7373f806d8a98b15719e8dc188aa3ccdf69719e1a`. Read visually for doses and readout only. |
| [bioRxiv supplementary route](https://www.biorxiv.org/content/10.64898/2026.07.12.738073v1.supplementary-material) and [JATS](https://www.biorxiv.org/content/early/2026/07/17/2026.07.12.738073.source.xml) | HTTP 429. Europe PMC PMC13404888 supplementary and XML REST requests timed out. PMC inline supplementary legends were visible, including Supplementary Fig. 4 for viability, IFN-γ and unstimulated controls. No numeric Fig. 4 donor table was located there. |
| PMC availability and correspondence | The authors identify GSE336796 as their RNA-seq release, list no custom code and refer reanalysis information requests to the lead contact, David Raulet. No outreach was made. |
| [GEO TPM](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE336nnn/GSE336796/suppl/GSE336796_ab_combo_TPM_processed.csv.gz) | SHA-256 `1c732e6833f5817b96e063abf0fb87b2d173f4cac19bdde1f091a24a8a892883`. Save intact to `raw_data/jo_2026/`. |
| [GEO family SOFT](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE336nnn/GSE336796/soft/GSE336796_family.soft.gz) | SHA-256 `7e30e66cb8b012cf7d8ddc95aa52100fdf291e5d745e328541a0162558befe7c`. Save intact to `raw_data/jo_2026/`. |
| [GPL24247 series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE336nnn/GSE336796/matrix/GSE336796-GPL24247_series_matrix.txt.gz) and [GSM9842585](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9842585&targ=self&form=text&view=full) | Matrix SHA-256 `e3ffa62d938fe16db87f49de2b777d4a36a09d23d13cfb98269b8070a117a37d`. Both routes preserve the title-description conflict. |

Web discovery used `"738073" Jo Karampatzakis source data GNF362 figure 4 GSE336796`. The missing human input is the Fig. 4C/D numeric Raji-specific lysis table or original instrument/export data with dose, ratio, history, donor key or explicit source symbol, and experimental-repeat handling. The missing mouse input is a reconciled nine-row treatment and column key, preferably traceable to library quantification identifiers. The already retrieved GEO files alone cannot resolve the conflict.

## 22-hour source addendum · 1 December 2026 (Asia/Seoul)

[Deposited TPM matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE336nnn/GSE336796/suppl/GSE336796_vehicle_vs_iono_TPM.csv.gz) SHA-256 `94b147b6d8ee9224b084d6543ff6ff12876f5add32ca0e125d2928218331ee99`. Store under `raw_data/jo_2026/` alongside the previously hashed family SOFT. The submitted conditions and GSM-to-column descriptions matched the study contrast. [Results](IONOMYCIN_RESULTS.md)
