# Nu21-P01 reproducibility

The execution started at the requested immutable Ravel handout revision `32ed3cfb0f36abbca64e2bd75fc9ac3a714ae36a`, fetched explicitly from the public named branch. The full package and binary tree manifest are in the delivery archive with run receipts. The runner freezes each numerical contract and code in a separate local commit. The GitHub CLI login matched the requested account and both Git identities were checked against the verified primary email before commits. No remote publication was performed.

From the repository root, use Python 3.12 plus NumPy, pandas, Matplotlib, pyBigWig and openpyxl. A writable `MPLCONFIGDIR` and approximately 8 GB for release files are needed. The fetcher reads sources sequentially and verifies their SHA-256. The WGBS files lack an interval index and are streamed one at a time. ChIP reads are interval-restricted. Look up exact paths and hashes in the freeze contracts and the source ledger.

```bash
paper='Research Article/gate3_2R_N1_nunez_2021'
python "$paper/fetch_sources.py"
for stage in rna chromatin readback screen supplement; do
  python analysis/scripts/research_gate.py preflight "$paper/${stage}_contract_v1.json" --inputs
  python analysis/scripts/research_gate.py run "$paper/${stage}_contract_v1.json" --run-id "nu21_${stage}_v1_replay"
  python analysis/scripts/research_gate.py verify "analysis/research/runs/nu21_${stage}_v1_replay/receipt.json"
done
python "$paper/verify_nu21.py"
```

The supplementary sensitivity consumes the frozen `nu21_chromatin_v1/wgbs_sites.tsv` output, which is included in the package. Lightweight original input matrices are included for the RNA replay. Large track and call sources are recoverable from their exact URLs and hashes. Source manifests distinguish the original GEO count matrices, author-processed tracks/call tables and published-panel readbacks. No raw sequencing realignment, FCS gate replication, Fig. 2H DESeq2 peak model or genome-wide DSS Manhattan reconstruction is claimed. All comparison outputs are descriptive or readback at the stated unit and evidence scope. Prior exposure to published outcomes applies throughout.

Independent arithmetic checked RNA column totals, all target counts and CPM ratios, WGBS local coverage and methylation summaries, and nine intervals per ChIP track against the original bigWigs with relative tolerance 1e-6 for floating-point precision. Table S3 author means are checked against both released technical scores in the generating script. The final package includes receipt verification, test and repository-check transcripts and the verification montage.
