"""Rebuild human coefficients independently and check matched contrasts against archived DE."""
import gzip
import sys
from pathlib import Path as P
import h5py
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.stats import spearmanr,linregress

out = P(sys.argv[1])
runs = P("analysis/research/runs")
keys = runs/"nb3_keys_v2"
b = runs/"nb3_binding_v1"
h = runs/"nb3_human_v1"
def rd(p):
    return pd.read_csv(p,sep="\t")
def save(x,n):
    x.to_csv(out/n,index=False,sep="\t",lineterminator="\n")

# Habermann setup and potential sample duplication flags, before reading outcomes.
d = P("raw_data/GSE135893")
labs = pd.read_csv(d/"GSE135893_IPF_metadata.csv.gz",index_col=0,low_memory=False)
bars = pd.Index(gzip.open(d/"GSE135893_barcodes.tsv.gz","rt").read().splitlines())
genes = gzip.open(d/"GSE135893_genes.tsv.gz","rt").read().splitlines()
assert bars.is_unique and labs.index.is_unique
with gzip.open(d/"GSE135893_matrix.mtx.gz","rt") as stream:
    assert "coordinate integer" in next(stream)
    assert next(stream).split()[:2]==[str(len(genes)),str(len(bars))]
hh = rd(keys/"keys.tsv.gz").query("species=='human'")
sig = set(zip(hh.barcode,hh.umi,hh.genes))
labs["linked"] = labs.index.isin(bars)
labs["duplicate_flag"] = [int((s.split("_")[-1],n,f) in sig) for s,n,f in zip(labs.index,labs.nCount_RNA,labs.nFeature_RNA)]
labs["at2"] = labs.celltype.eq("AT2")
lab = labs.groupby(["Sample_Name","Diagnosis","Sample_Source"],dropna=False).agg(libraries=("orig.ident","nunique"),
        n=("linked","size"),matched=("linked","sum"),AT2=("at2","sum"),possible_overlap=("duplicate_flag","sum")).reset_index()
save(lab,"habermann.tsv")
gn = "ISG15 IFIT1 IFITM3 IRF7 ZBP1 KRT8 SPRR1A CLU NDRG1 NDRG2 ALDOA HILPDA CLDN4".split()
save(pd.DataFrame([dict(gene=g,occurrences=genes.count(g)) for g in gn]),"features.tsv")

# Treat native CSC buffers as the transposed CSR and use label barcodes, not column IDs.
rows = []
pri = rd(h/"subjects.tsv").query("comparison=='primary'").set_index("subject")
for u in rd(keys/"libraries.tsv").query("species=='human'").itertuples():
    cells = hh[(hh.subject==u.subject)&(hh.label=="AT2 Cells")]
    with h5py.File(P("raw_data/GSE122960")/u.file) as f:
        z = f["GRCh38"]
        order = pd.Index(z["barcodes"][:].astype(str)).get_indexer(cells.barcode+"-1")
        assert min(order)>=0 and len(set(order))==len(cells)==pri.at[u.subject,"n"]
        g = list(z["gene_names"][:].astype(str))
        ex = csr_matrix((z["data"][:],z["indices"][:],z["indptr"][:]),shape=tuple(z["shape"][:][::-1]))[order]
        x = ex[:,[g.index(s) for s in gn[:8]]].toarray().astype(float)
        dep = np.asarray(ex.sum(axis=1)).ravel()
        assert (dep==cells.umi).all()
        val = np.log1p(x*10000/dep[:,None])
        def resid(v):
            y = np.log1p(dep)
            fit = linregress(y,v)
            return v-(fit.slope*y+fit.intercept)
        observed = spearmanr(resid(val[:,:5].mean(axis=1)),resid(val[:,5:].mean(axis=1))).statistic
        rows.append(dict(subject=u.subject,cells=len(cells),original=pri.at[u.subject,"rho"],recalculated=observed,
                         gap=abs(observed-pri.at[u.subject,"rho"])))
    print(u.subject,flush=True)
save(pd.DataFrame(rows),"human_check.tsv")

# Verify retained pair membership and compare joint-reference pairs with the original archived gene tables.
effects = rd(b/"effects.tsv")
pairs = rd(b/"matches.tsv").query("window==1000 and group=='b' and abs(delta)<=0.1")
assert pairs.gene.is_unique
check = []
for t,z in effects.query("window==1000 and group=='b' and reference=='joint'").groupby("target"):
    raw = rd(P("raw_data/GSE307112/Nb3_v1/DE/mouse")/(t+".tsv.gz"))
    y = raw[~raw.symbol.duplicated(keep=False)].set_index("symbol").logFC
    other = (y.loc[pairs.gene].values-y.loc[pairs.control].values)
    assert set(zip(pairs.gene,pairs.control))==set(zip(z.gene,z.control))
    check.append(dict(target=t,n=len(z),archived_median=np.median(other),new_median=z.difference.median(),
                  max_diff=np.max(abs(np.sort(other)-np.sort(z.difference)))))
save(pd.DataFrame(check),"binding_check.tsv")
