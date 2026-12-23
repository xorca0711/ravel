"""Reconcile published keys before testing any response. Run through research_gate."""
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path as P

import h5py
import numpy as np
import pandas as pd
from scipy.sparse import csc_matrix

ART = P("Research Article/gate2_N2_nabhan_2026")
HUM = P("raw_data/GSE122960")
MOU = P("raw_data/GSE262927")
LAB = P("docs/roadmap_runs/2026-09-27-followthrough/inputs/GSE122960_author_meta.tsv.gz")


def save(df, path):
    df.to_csv(path, sep="\t", index=False, na_rep="NA", lineterminator="\n")


def matrix(path):
    with h5py.File(path) as f:
        z = f["GRCh38" if "GRCh38" in f else "matrix"]
        name = z["gene_names" if "gene_names" in z else "features/name"][:].astype(str)
        raw = z["barcodes"][:].astype(str)
        key = pd.Index([re.sub("-1$", "", k) for k in raw])
        assert key.is_unique
        x = csc_matrix((z["data"][:], z["indices"][:], z["indptr"][:]), shape=tuple(z["shape"][:]))
        x.sum_duplicates()
        x.eliminate_zeros()
        assert x.shape == (len(name), len(key))
    return name, key, raw, x


def sources():
    h = pd.read_csv(LAB, sep="\t", dtype=str).rename(columns={"Subject ID": "subject", "Cluster": "label",
        "Number of UMIs": "umi", "Number of genes": "genes", "Condition": "condition"})
    h["barcode"] = h.Cell.str.extract("([ACGT]{14,})")[0]
    h["prefix"] = h.Cell.str.split("_").str[0]
    meta = json.loads((ART/"runs/R5_v1/GSE122960_metadata.json").read_text(encoding="utf8"))["samples"]
    for m in meta:
        title = m["title"][0].replace("Myositis_ILD_01", "Myositis-ILD_01")
        if "Cryo" in title:
            continue
        p = HUM / (m["gsm"]+"_"+title+"_filtered_gene_bc_matrices_h5.h5")
        assert p.name in str(m)
        k = re.sub("_0", " ", title)
        k = {"HP 1": "HP", "Myositis-ILD 1": "PM-ILD"}.get(k, k)
        yield "human", p, k, h[h.subject == k].copy()
    m = pd.read_csv(MOU/"GSE262927_CellMetaData.csv", dtype=str, keep_default_na=False).rename(
        columns={"cb":"barcode", "orig.ident":"prefix", "celltype":"label", "nCount_RNA":"umi",
                 "nFeature_RNA":"genes", "experimental_group":"condition"})
    for p in sorted((MOU/"GSE262927_RAW").glob("*.h5")):
        k = p.stem.split("EEM-")[-1]
        yield "mouse", p, k, m[m.prefix.str.split("_").str[0].eq(k)].copy()


def cross(p, df):
    name, key, raw, x = matrix(p)
    ix = key.get_indexer(df.barcode)
    df["column"] = ix
    df["original"] = np.where(ix >= 0, raw[ix], "")
    df["count_umi"] = np.where(ix >= 0, np.asarray(x.sum(axis=0)).ravel()[ix], -1)
    df["count_genes"] = np.where(ix >= 0, np.diff(x.indptr)[ix], -1)
    df["ambiguous"] = df.barcode.duplicated(keep=False) | df.barcode.isna()
    df["kept"] = (ix >= 0) & ~df.ambiguous
    df["exact"] = df.kept & (df.count_umi == pd.to_numeric(df.umi)) & (df.count_genes == pd.to_numeric(df.genes))
    return df, name, key, x


def main(out):
    units, labels, manifest = [], [], []
    for species, p, k, df in sources():
        d, name, key, x = cross(p, df)
        z = d[d.kept]
        u = dict(species=species, subject=k, gsm=p.name.split("_")[0], file=p.name,
                 sha256=hashlib.sha256(p.read_bytes()).hexdigest(), prefix="|".join(sorted(set(d.prefix))),
                 condition="|".join(sorted(set(d.condition))), day="|".join(sorted(set(d.get("sacrifice_day", [])))),
                 annotation=len(d), library=len(key), matched=len(z), ambiguous=int(d.ambiguous.sum()),
                 unmatched=len(d)-len(z), unannotated=len(key)-len(z), umi_exact=int((z.count_umi == pd.to_numeric(z.umi)).sum()),
                 genes_exact=int((z.count_genes == pd.to_numeric(z.genes)).sum()), both_exact=int(z.exact.sum()))
        units.append(u)
        for group, n in z.groupby(["label"] + (["lineage","subtype"] if species=="mouse" else []), dropna=False).size().items():
            lab, lin, sub = group if isinstance(group,tuple) else (group, "", "")
            labels.append([species,k,lab,lin,sub,n])
        manifest.append(d.assign(species=species,subject=k,gsm=u["gsm"])[["species","subject","gsm","prefix","barcode",
            "original","column","label","kept","ambiguous","exact","count_umi","umi","count_genes","genes"]])
        print(species,k,len(z),u["both_exact"],flush=True)
    save(pd.DataFrame(units),out/"libraries.tsv")
    save(pd.DataFrame(labels,columns=["species","subject","label","lineage","subtype","cells"]),out/"labels.tsv")
    with gzip.GzipFile(filename=str(out/"keys.tsv.gz"),mode="wb",mtime=0) as stream:
        pd.concat(manifest).to_csv(stream,sep="\t",index=False,lineterminator="\n")


if __name__ == "__main__":
    main(P(sys.argv[1]))
