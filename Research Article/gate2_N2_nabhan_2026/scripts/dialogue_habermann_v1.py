"""Stream the integer Matrix Market file, retaining only fixed genes and QC totals."""
from pathlib import Path as P
import gzip
import sys
import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

out = P(sys.argv[1])
d = P("raw_data/GSE135893")
rng = np.random.default_rng(135893)
genes = gzip.open(d/"GSE135893_genes.tsv.gz","rt").read().splitlines()
bars = pd.Index(gzip.open(d/"GSE135893_barcodes.tsv.gz","rt").read().splitlines())
labels = pd.read_csv(d/"GSE135893_IPF_metadata.csv.gz",index_col=0,low_memory=False)
coverage = pd.read_csv("analysis/research/runs/nb3_audit_v1/habermann.tsv",sep="\t")
at = labels[labels.celltype=="AT2"].copy()
assert len(at)==coverage.AT2.sum() and bars.is_unique and at.index.is_unique
idx = bars.get_indexer(at.index)
assert min(idx)>=0
sel = "ISG15 IFIT1 IFITM3 IRF7 ZBP1 KRT8 SPRR1A CLU NDRG1 NDRG2 ALDOA HILPDA CLDN4".split()
lut = np.full(len(genes)+1,-1,dtype=np.int16)
for i,g in enumerate(sel):
    assert genes.count(g)==1
    lut[genes.index(g)+1] = i
ct = np.zeros((len(bars)+1,len(sel)),dtype=np.int64)
depth = np.zeros(len(bars)+1,dtype=np.int64)
features = np.zeros(len(bars)+1,dtype=np.int64)
nnz = 0
for part in pd.read_csv(d/"GSE135893_matrix.mtx.gz",skiprows=2,sep=" ",header=None,
                        dtype="int32",chunksize=1500000,engine="c"):
    g,j,v = part.to_numpy().T
    assert min(g.min(),j.min(),v.min())>0
    depth += np.bincount(j,weights=v,minlength=len(depth)).astype(np.int64)
    features += np.bincount(j,minlength=len(depth))
    k = lut[g]
    use = k>=0
    np.add.at(ct,(j[use],k[use]),v[use])
    nnz += len(g)
    if nnz%30000000==0:
        print(nnz,flush=True)
assert nnz==338061955
depth = depth[idx+1]
ct = ct[idx+1]
at["umi_check"] = depth==at.nCount_RNA
at["gene_check"] = features[idx+1]==at.nFeature_RNA
at["depth"] = depth
for i,g in enumerate(sel):
    at[g] = ct[:,i]


def save(data,n):
    pd.DataFrame(data).to_csv(out/n,sep="\t",index=False,lineterminator="\n",na_rep="NA")


qc = at.groupby(["Sample_Name","orig.ident"]).agg(n=("depth","size"),umi=("umi_check","sum"),
                                               detected=("gene_check","sum")).reset_index()
save(qc,"linkage.tsv")
checks, cells, results = [],[],[]
for u in coverage.itertuples():
    y = at[at.Sample_Name==u.Sample_Name]
    assert len(y)==u.AT2
    if len(y)<4 or not (y.umi_check & y.gene_check).all():
        checks.append(dict(subject=u.Sample_Name,n=len(y),reason="under four cells" if len(y)<4 else "QC mismatch"))
        continue
    y = y.reset_index(drop=True)
    dep = y.depth.to_numpy()
    a = y[sel].to_numpy()
    cells.append(dict(subject=u.Sample_Name,n=len(y),**dict(zip(sel,(a>0).sum(axis=0)))))
    bins = []
    lib = list(y.groupby("orig.ident").indices.values())
    for ii in lib:
        bins += list(np.array_split(ii[np.argsort(dep[ii],kind="stable")],min(10,max(1,len(ii)//10))))
    def resid(v):
        if np.ptp(v)==0:
            return np.full(len(v),np.nan)
        X = np.column_stack([np.ones(len(v)),np.log1p(dep)])
        return v-X@np.linalg.lstsq(X,v,rcond=None)[0]
    log = np.log1p(a*10000/dep[:,None])
    for k,g1,g2 in [("primary",[0,1,2,3,4],[5,6,7]),("omit_IFITM3",[0,1,3,4],[5,6,7]),
                    ("omit_KRT8",[0,1,2,3,4],[6,7]),("hypoxia_transition",[8,9,10,11],[5,6,7]),
                    ("ifn_cldn4",[0,1,2,3,4],[12])]:
        u1,u2 = (resid(log[:,gg].mean(axis=1)) for gg in [g1,g2])
        rho = spearmanr(u1,u2).statistic
        null = np.nan
        if k=="primary" and np.isfinite(rho):
            def scale(v):
                x = rankdata(v)
                return (x-x.mean())/np.linalg.norm(x-x.mean())
            v,w = scale(u1),scale(u2)
            assert abs(v@w-rho)<1e-10
            null = sum((rng.permuted(np.tile(v[j],(499,1)),axis=1)@w[j]).mean() for j in bins)
        results.append(dict(subject=u.Sample_Name,diagnosis=u.Diagnosis,n=len(y),libraries=len(lib),comparison=k,
                            rho=rho,null_mean=null,excess=rho-null))
save(pd.DataFrame(checks,columns=["subject","n","reason"]),"excluded.tsv")
save(pd.DataFrame(cells,columns=["subject","n"]+sel),"detection.tsv")
save(pd.DataFrame(results,columns=["subject","diagnosis","n","libraries","comparison","rho","null_mean","excess"]),"subjects.tsv")
