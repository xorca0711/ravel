"""Independent arithmetic and join checks for saved Nu21-P01 outputs."""
import csv
import gzip
from collections import defaultdict
from math import isclose, log2
from pathlib import Path

root = Path("analysis/research/runs")
raw = Path("raw_data/NU21")

def records(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

rna = root/"nu21_rna_v1"
libraries = {r["accession"]:r for r in records(rna/"libraries.tsv")}
targets = records(rna/"target_libraries.tsv")
assert len(libraries) == 26
for file in sorted(raw.glob("*read_counts*")):
    expected = {r["column"]: int(r["assigned_counts"]) for r in libraries.values()
                if r["matrix"] == file.name}
    totals = dict.fromkeys(expected, 0)
    keep = {r["gene_id"] for r in targets}
    values = {}
    with gzip.open(file, "rt") as f:
        reader = csv.reader(f, delimiter="\t")
        columns = next(reader)[6:]
        assert set(columns) == set(expected)
        for row in reader:
            for col, value in zip(columns,row[6:],strict=True):
                totals[col] += int(value)
                if row[0] in keep:
                    values[row[0],col] = int(value)
    assert totals == expected
    for r in targets:
        unit = libraries[r["accession"]]
        if unit["matrix"] != file.name:
            continue
        count = values[r["gene_id"], unit["column"]]
        assert count == int(r["count"])
        assert isclose(count*1e6/totals[unit["column"]],float(r["CPM"]))
for r in records(rna/"targets.tsv"):
    query = [t for t in targets if all(t[k] == r[k] for k in ("block","comparison","gene_id"))]
    a,b = [sum(float(t["CPM"]) for t in query if t["arm"]==arm)/2
           for arm in (r["comparison"], "NT")]
    assert isclose(log2((a+.5)/(b+.5)),float(r["log2_ratio"]))
print("RNA: all 26 column totals, target-library counts and CPM ratios agree.")

chrom = root/"nu21_chromatin_v1"
sites = defaultdict(list)
starts = {"CLTA":36190856,"DYNC2LI1":43774039}
for r in records(chrom/"wgbs_sites.tsv"):
    m,u = int(r["methylated"]),int(r["unmethylated"])
    if abs(int(r["source_position"])-starts[r["locus"]])<=750 and m+u>=5:
        sites[r["accession"]].append((m,u))
summaries = records(chrom/"wgbs_promoters.tsv")
assert len(summaries)==12
for r in summaries:
    calls = sites[r["accession"]]
    m,u = map(sum,zip(*calls,strict=True))
    assert len(calls)==int(r["calls_ge5"]) and m==int(r["methylated"]) and u==int(r["unmethylated"])
    assert isclose(m/(m+u),float(r["read_weighted_fraction"]))
    assert isclose(sum(a/(a+b) for a,b in calls)/len(calls),float(r["mean_call_fraction"]))
print("WGBS: all 12 reported promoter summaries agree with exported calls.")

import pyBigWig
bins = records(chrom/"chip_bins.tsv")
assert len(bins)==2400
groups = defaultdict(list)
for r in bins:
    groups[r["accession"]].append(r)
for acc, rows in groups.items():
    file, = raw.glob(acc+"_*.bw")
    with pyBigWig.open(str(file)) as track:
        for r in rows[::23]:
            start,end = int(r["start0"]),int(r["end0"])
            segments = track.intervals(r["chr"],start,end) or []
            parts = [(min(end,b)-max(start,a),v) for a,b,v in segments]
            covered = sum(n for n,_ in parts)
            assert covered == int(r["covered_bp"])
            if covered:
                assert isclose(sum(n*v for n,v in parts)/covered,float(r["mean_signal"]),rel_tol=1e-6)
print("ChIP: nine bins per each of all 12 IP tracks checked against original intervals.")
