"""Shared sample and reference checks. Inputs are hash-locked in each contract."""
import gzip
import re
import tarfile
from pathlib import Path

import pandas as pd

DATA = Path("raw_data/mu26d")
PANEL = "Il1b Il1r1 Il6 Tnf Nlrp3 Tlr4 Myd88 Nfkbia Rela Stat3 Ccl2 Cxcl2 Tnfrsf1a Traf6 Socs3 Cebpb".split()
PROJECT = {"307123": "1314590", "307432": "1321691", "335257": "1477819", "307908": "1327779"}


def save(df, out, name):
    df.to_csv(out / (name + ".tsv"), sep="\t", index=False, na_rep="NA", lineterminator="\n", float_format="%.9g")


def audit(series):
    """One row per GEO library. Check accession, title, genotype, assembly and ENA runs."""
    data = gzip.open(DATA / f"GSE{series}.soft.gz", "rt", encoding="utf8", errors="replace").read()
    ena = pd.read_csv(DATA / f"PRJNA{PROJECT[series]}.tsv", sep="\t")
    rows = []
    with tarfile.open(DATA / f"GSE{series}_RAW.tar") as tf:
        members = tf.getnames()
    for part in data.split("^SAMPLE = ")[1:]:
        gsm = part.splitlines()[0].strip()
        title = re.search(r"!Sample_title = ([^\n]+)", part)[1].strip()
        sample = re.search(r"!Sample_relation = SRA: .*?(SRX[0-9]+)", part)[1]
        geno = re.search(r"genotype: (\S+)", part)[1]
        build = re.search(r"Assembly: (\S+)", part)[1]
        files = [m for m in members if m.startswith(gsm + "_")]
        assert len(files) == 1 and files[0] in part
        assert build == ("GRCm39" if series == "307908" else "mm10")
        runs = ena[ena.experiment_accession == sample]
        assert len(runs) and set(runs.sample_title) == {title}
        assert (geno == "T3TG" and "T3" in title) or (geno == "WT" and ("Cre" in title or "WT" in title))
        rows.append(dict(series=series, gsm=gsm, title=title, group="T3" if geno == "T3TG" else "control",
                         build=build, file=files[0], srx=sample, runs=",".join(sorted(runs.run_accession)),
                         fastq_bytes=sum(int(v) for b in runs.fastq_bytes for v in b.split(";"))))
    assert len(rows) == len(members) and len(set(ena.experiment_accession)) == len(rows)
    return pd.DataFrame(rows)


def tss(build):
    """Longest curated coding RefSeq transcript per autosomal gene symbol."""
    df = pd.read_csv(DATA / (build + ".txt.gz"), sep="\t", header=None, usecols=[1, 2, 3, 4, 5, 12])
    df.columns = ["tx", "chrom", "strand", "left", "right", "gene"]
    df = df[df.tx.str.startswith("NM_") & df.chrom.isin([f"chr{i}" for i in range(1,20)])].copy()
    df["tss"] = df.left.where(df.strand == "+", df.right - 1)
    df["length"] = df.right - df.left
    return df.sort_values(["length", "tx", "chrom", "left"], ascending=[False, True, True, True]).drop_duplicates(
        "gene").sort_values(["chrom", "tss", "gene"])[["chrom", "tss", "gene", "tx"]].reset_index(drop=True)
