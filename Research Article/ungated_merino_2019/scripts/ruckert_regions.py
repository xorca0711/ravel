"""Lift the original shared EPIC probe positions through the UCSC hg19-to-hg38 chain."""
import csv
import gzip
from collections import defaultdict
from pathlib import Path

RAW = Path("raw_data/ruckert_2022")
INVENTORY = Path("analysis/research/runs/merino19_promoter_v1/sites.tsv")
SHARED = Path("analysis/research/runs/merino19_schlums_subset_v2/site_comparison.tsv")


def regions():
    with SHARED.open() as handle:
        shared = {r["probe"] for r in csv.DictReader(handle, delimiter="\t") if r["coverage"] == "shared"}
    by_chr = defaultdict(dict)
    with INVENTORY.open() as handle:
        for r in csv.DictReader(handle, delimiter="\t"):
            if r["probe"] in shared:
                by_chr["chr"+r["chr"]][r["probe"]] = (int(r["hg19_pos"])-1, r["gene"])
    hits = defaultdict(list)
    with gzip.open(RAW / "hg19ToHg38.over.chain.gz", "rt") as handle:
        for line in handle:
            fields = line.split()
            if not fields:
                continue
            if fields[0] == "chain":
                source, strand, t = fields[2], fields[4], int(fields[5])
                dest, size, orientation, q = fields[7], int(fields[8]), fields[9], int(fields[10])
                targets = by_chr.get(source, {}) if dest == source and strand == "+" else {}
                continue
            length = int(fields[0])
            for probe, (pos, gene) in targets.items():
                if t <= pos < t+length:
                    mapped = q+pos-t if orientation == "+" else size-1-(q+pos-t)
                    hits[probe].append((gene, source, pos, mapped))
            if len(fields) == 3:
                t += length+int(fields[1])
                q += length+int(fields[2])
    if set(hits) != shared or len(shared) != 18 or any(len(set(v)) != 1 for v in hits.values()):
        raise ValueError("Every shared probe must have a unique aligned position on the matching chromosome")
    return {p: v[0] for p,v in sorted(hits.items(), key=lambda x:(x[1][0][0],x[1][0][2]))}
