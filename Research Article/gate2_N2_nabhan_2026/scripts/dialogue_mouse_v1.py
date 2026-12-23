"""Animal-labelled samples are shown individually. No pooled time correlation."""
import sys
from pathlib import Path as P
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from dialogue_keys_v2 import MOU, matrix, save

out = P(sys.argv[1])
r = P("analysis/research/runs/nb3_mousekeys_v1")
checks = pd.read_csv(r/"checks.tsv",sep="\t")
meta = pd.read_csv(MOU/"GSE262927_CellMetaData.csv",keep_default_na=False)
meta["subject"] = meta["orig.ident"].str.extract(r"(scRNA-\d+)")[0]
rows, details, by_day = [],[],[]
panels = {"IFN":"Isg15 Ifit1 Ifitm3 Irf7 Zbp1".split(),"TR":"Krt8 Sprr1a Clu".split(),
          "HY":"Ndrg1 Ndrg2 Aldoa Hilpda".split(),"AT2":"Sftpb Sftpc Sftpd Abca3".split()}
for unit in checks.itertuples():
    p = MOU/"GSE262927_RAW"/(unit.gsm+"_EEM-"+unit.subject+".h5")
    d = meta[meta.subject==unit.subject].reset_index(drop=True)
    name, key, raw, x = matrix(p)
    j = key.get_indexer(d.cb)
    assert len(j)==unit.linked==unit.annotations and min(j)>=0 and len(set(j))==len(j)
    ids = {g:np.flatnonzero(name==g) for g in sum(panels.values(),[])+["SiteA","SiteB","Krt5","Trp63"]}
    rep = np.flatnonzero(np.isin(name,["SiteA","SiteB"]))
    count = np.asarray(x.sum(axis=0)).ravel()[j]-np.asarray(x[rep].sum(axis=0)).ravel()[j]
    genes = np.diff(x.indptr)[j]-np.asarray((x[rep]>0).sum(axis=0)).ravel()[j]
    ok = (count==d.nCount_RNA.to_numpy()) & (genes==d.nFeature_RNA.to_numpy())
    epi = d.lineage.eq("Epithelium").to_numpy()
    at = d.celltype.eq("AT2").to_numpy()
    basal = d.celltype.eq("Krt5").to_numpy()
    assert at.sum()==unit.AT2 and basal.sum()==unit.basal and np.all(epi[at|basal])
    rec = dict(subject=unit.subject,day=unit.day,condition=unit.condition,sex="|".join(d.sex.unique().astype(str)),
               cells=len(d),epi=epi.sum(),basal=basal.sum(),at2=at.sum(),basal_pct=100*basal.sum()/epi.sum(),
               match_after_reporters=ok.sum(),n_reporters=len(rep),AT2_depth=np.median(count[at]),usable=bool(ok.all()))
    def measure(g):
        return np.asarray(x[ids[g][0],j].toarray()).ravel() if len(ids[g])==1 else np.full(len(j),np.nan)
    a,b = measure("Krt5"),measure("Trp63")
    rec["dual_pct"] = 100*((a>0)&(b>0)&epi).sum()/epi.sum()
    rec["dual_basal"] = ((a>0)&(b>0)&basal).sum()
    rec["airway_pct"] = 100*d.celltype.isin(["Secretory","Ciliated"]).sum()/epi.sum()
    rec["basal_alv_pct"] = 100*basal.sum()/d.celltype.isin(["AT2","AT1","Alveolar_transitional","AT1_AT2","Krt5"]).sum()
    for label,markers in panels.items():
        z = np.column_stack([measure(g)[at] for g in markers])
        sc = np.log1p(z*1e4/count[at,None])
        rec[label] = sc.mean() if ok.all() else np.nan
        rec[label+"_bulk"] = np.log1p(z.sum(axis=0)*1e4/count[at].sum()).mean() if ok.all() else np.nan
        for i,g in enumerate(markers):
            details.append(dict(subject=unit.subject,day=unit.day,gene=g,features=len(ids[g]),panel=label,
                                count=(z[:,i]>0).sum(),n=len(z),score=sc[:,i].mean() if ok.all() else np.nan))
    rows.append(rec)
    print(unit.subject,ok.sum(),len(d),flush=True)
res = pd.DataFrame(rows)
save(res,out/"samples.tsv")
save(pd.DataFrame(details),out/"genes.tsv")
for day,gr in res[res.usable].groupby("day"):
    for x in ["basal_pct","dual_pct","basal_alv_pct","airway_pct"]:
        for y in ["IFN","IFN_bulk"]:
            def corr(w):
                if len(w)<3 or w[x].nunique()<2 or w[y].nunique()<2:
                    return np.nan
                return spearmanr(w[x],w[y]).statistic
            loo = pd.Series([corr(gr.drop(i)) for i in gr.index],dtype=float)
            by_day.append(dict(day=day,n=len(gr),exposure=x,endpoint=y,
               rho=corr(gr) if len(gr)>=4 else np.nan,loo_min=loo.min(),loo_max=loo.max()))
save(pd.DataFrame(by_day,columns=["day","n","exposure","endpoint","rho","loo_min","loo_max"]),out/"day.tsv")
