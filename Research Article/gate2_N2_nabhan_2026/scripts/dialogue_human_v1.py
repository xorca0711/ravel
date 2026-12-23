"""Descriptive same-cell comparisons with fixed author labels and disjoint gene sets."""
from pathlib import Path as P
import sys
import numpy as np
import pandas as pd
from scipy.stats import rankdata
from dialogue_keys_v2 import HUM, matrix, save

out = P(sys.argv[1])
src = P("analysis/research/runs/nb3_keys_v2")
rng = np.random.default_rng(122960)
IFN = "ISG15 IFIT1 IFITM3 IRF7 ZBP1".split()
TR = "KRT8 SPRR1A CLU".split()
HY = "NDRG1 NDRG2 ALDOA HILPDA".split()
AT = "SFTPB SFTPC SFTPD ABCA3".split()
extra = "CLDN4 MKI67 TOP2A PTPRC COL1A1".split()
allg = IFN+TR+HY+AT+extra
assert len(set(allg))==len(allg)
m = pd.read_csv(src/"libraries.tsv",sep="\t").query("species=='human'")
anno = pd.read_csv(src/"keys.tsv.gz",sep="\t").query("species=='human'")
assert len(m)==16 and len(anno)==76070 and anno.exact.all()
rows, detections, perms, qa = [], [], [], []


def residual(v,dep):
    if not np.isfinite(v).all() or np.ptp(v)==0:
        return None
    X = np.column_stack([np.ones(len(v)),np.log1p(dep)])
    r = v-X@np.linalg.lstsq(X,v,rcond=None)[0]
    if np.ptp(r)<1e-12:
        return None
    rank = rankdata(r)
    return (rank-rank.mean())/np.linalg.norm(rank-rank.mean())


def estimate(df,dep,name,one=IFN,two=TR,shuffle=False):
    values = np.log1p(df.to_numpy()*1e4/dep[:,None])
    def panel(genes):
        return values[:,[allg.index(g) for g in genes]].mean(axis=1)
    if len(df)<4:
        return np.nan
    u,v = residual(panel(one),dep),residual(panel(two),dep)
    rr = np.nan if u is None or v is None else float(u@v)
    rec = dict(subject=unit.subject,condition=unit.condition,comparison=name,n=len(df),rho=rr,
               null_mean=np.nan,excess=np.nan,low=np.nan,high=np.nan)
    if shuffle and np.isfinite(rr):
        bins = np.array_split(np.argsort(dep,kind="stable"),min(10,max(1,len(df)//10)))
        # Permute residual ranks only inside depth strata of this library.
        null = np.zeros(499)
        for b in bins:
            sh = rng.permuted(np.broadcast_to(u[b],(499,len(b))).copy(),axis=1)
            null += sh@v[b]
        rec.update(null_mean=null.mean(),excess=rr-null.mean(),low=np.quantile(null,.025),high=np.quantile(null,.975))
        perms.append(dict(subject=unit.subject,comparison=name,strata=len(bins),rho=rr,
                          centered=rr-null.mean(),shuffles=len(null)))
    rows.append(rec)
    return rr


for unit in m.itertuples():
    d = anno[anno.gsm==unit.gsm].reset_index(drop=True)
    name, key, raw, mat = matrix(HUM/unit.file)
    col = d.column.to_numpy(int)
    assert (raw[col]==d.original.to_numpy()).all()
    depth = np.asarray(mat.sum(axis=0)).ravel()[col].astype(np.int64)
    assert (depth==d.umi).all() and (np.diff(mat.indptr)[col]==d.genes).all()
    hits = {g:np.flatnonzero(name==g) for g in allg}
    counts = pd.DataFrame({g:mat[idx[0],col].toarray().ravel() if len(idx)==1 else np.nan for g,idx in hits.items()})
    at = d.label.eq("AT2 Cells").to_numpy()
    wider = d.label.isin(["AT2 Cells","AT1 Cells"]).to_numpy()
    x = counts[at].reset_index(drop=True)
    dep = depth[at]
    for g in allg:
        detections.append(dict(subject=unit.subject,gene=g,features=len(hits[g]),n=len(x),
                               positive=int((x[g]>0).sum()) if len(hits[g])==1 else np.nan))
    missing = [g for g in allg if len(hits[g])!=1]
    if missing:
        print("Unresolved symbols",missing,flush=True)
    def subset(mask,label):
        mask = np.asarray(mask)
        estimate(x[mask],dep[mask],label)
    if not set(missing).isdisjoint(IFN+TR):
        continue
    estimate(x,dep,"primary",shuffle=True)
    estimate(x,dep,"hypoxia_transition",HY,TR,True)
    estimate(x,dep,"ifn_hypoxia",IFN,HY)
    estimate(x,dep,"ifn_at2",IFN,AT)
    estimate(x,dep,"ifn_cldn4",IFN,["CLDN4"])
    estimate(counts[wider],depth[wider],"include_AT1")
    for g in IFN+TR:
        estimate(x,dep,"omit_"+g,[i for i in IFN if i!=g],[i for i in TR if i!=g])
        estimate(x,dep,"only_"+g,[g] if g in IFN else IFN,TR if g in IFN else [g])
    subset((x.MKI67+x.TOP2A)==0,"no_cycle")
    subset(((x.PTPRC+x.COL1A1)==0)&(dep<=np.quantile(dep,.99))&(dep>=np.quantile(dep,.1)),"trim_QC")
    ok = dep>=1000
    if ok.sum()>=4 and not missing:
        c = x[ok].to_numpy(dtype=np.int64)
        left = dep[ok].copy()
        size = np.full(len(c),1000,dtype=np.int64)
        for j in range(c.shape[1]):
            take = rng.hypergeometric(c[:,j],left-c[:,j],size)
            left -= c[:,j]
            size -= take
            c[:,j] = take
        estimate(pd.DataFrame(c,columns=allg),np.full(len(c),1000),"equal_UMI")
    a = (x[IFN]>0).sum(axis=1)>=2
    b = (x[TR]>0).sum(axis=1)>=2
    mac = counts[d.label=="Macrophages"]
    qa.append(dict(subject=unit.subject,cells=len(x),depth_median=np.median(dep),at_least_two_ifn=a.sum(),
                   at_least_two_transition=b.sum(),both=(a&b).sum(),expected_random=a.mean()*b.sum(),
                   macrophages=len(mac),mac_SFTPC=(mac.SFTPC>0).mean(),at2_SFTPC=(x.SFTPC>0).mean(),
                   at2_offlineage=((x.PTPRC+x.COL1A1)>0).mean()))
    print(unit.subject,len(x),flush=True)

r = pd.DataFrame(rows)
save(r,out/"subjects.tsv")
save(pd.DataFrame(qa),out/"quality.tsv")
save(pd.DataFrame(detections),out/"detection.tsv")
save(pd.DataFrame(perms),out/"permutation.tsv")
summ, omissions = [], []
for k,y in r.groupby("comparison"):
    for field in (["rho","excess"] if k in ["primary","hypoxia_transition"] else ["rho"]):
        z = y.set_index("subject")[field].dropna()
        if len(z)<2:
            continue
        boot = np.median(rng.choice(z.values,(5000,len(z))),axis=1)
        for i in z.index:
            omissions.append(dict(comparison=k,field=field,omitted=i,median=z.drop(i).median()))
        summ.append(dict(comparison=k,field=field,n=len(z),median=z.median(),positive=(z>0).sum(),
                         low=np.quantile(boot,.025),high=np.quantile(boot,.975)))
save(pd.DataFrame(summ),out/"summary.tsv")
save(pd.DataFrame(omissions),out/"drop_subject.tsv")
