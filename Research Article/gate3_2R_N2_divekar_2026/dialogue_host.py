"""Matched host-gene and chromatin context of expressed hEPSC LTRs."""
from pathlib import Path
import sys,gzip,collections
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from dialogue_tracks import D,CHROMS,emit,signal,fractions

out=Path(sys.argv[1])
p=Path('analysis/research/runs/dv26_repeat_v1')
def read(name):
    return pd.read_csv(p/(name+'.tsv'),sep='\t',keep_default_na=False)
genes=read('gene').set_index('gene')
sel=['KLF17','KLF4','TFCP2L1','DPPA3','DNMT3L','ALPG']
tss={}
with gzip.open(D/'gencode47.gz','rt') as f:
    for line in f:
        b=line.split('\t')
        c,sign,start,end,g=b[2],b[3],int(b[4]),int(b[5]),b[12]
        if g not in genes.index or c not in CHROMS: continue
        tss.setdefault(g,{}).setdefault((c,sign),[]).append(start if sign=='+' else end-1)
g=pd.DataFrame([(name,c,min(loc) if sign=='+' else max(loc)) for name,a in tss.items() if len(a)==1 for (c,sign),loc in a.items()],columns=['gene','chrom','tss'])
g=g.join(genes,on='gene').sort_values(['chrom','tss','gene']).reset_index(drop=True)
t=read('loci')
q=pd.concat([t[t.family=='LTR5_Hs'],read('background')],ignore_index=True)
q=q[q.chrom.isin(CHROMS)&(q.hi>q.lo)].copy()
q['focus']=q.family.eq('LTR5_Hs')
q['map']=fractions(q,'k100.umap.bed.gz')
q['black']=fractions(q,'hg38.blacklist.bed.gz')
q['mid']=(q.lo+q.hi)//2
q['adjacent']=False
# Distance is a proximity annotation, not an intact provirus call.
with gzip.open(D/'rmsk.gz','rt') as f:
    internal=collections.defaultdict(list)
    for line in f:
        if '\tHERVK-int\t' in line:
            a=line.split('\t')
            internal[a[5]].append((int(a[6]),int(a[7])))
for i,x in q[q.focus].iterrows():
    q.loc[i,'adjacent']=any(max(x.lo-h,l-x.hi)<=2000 for l,h in internal[x.chrom])
pairs=[]
for c,v in q.groupby('chrom'):
    b=g[g.chrom==c]
    if b.empty:continue
    sites=b.tss.values
    j=np.searchsorted(sites,v.mid).clip(0,len(b)-1)
    k=np.maximum(0,j-1)
    ind=np.where(abs(v.mid-sites[j])<abs(v.mid-sites[k]),j,k)
    pairs.append(pd.DataFrame({'gene':b.gene.values[ind],'dist':abs(sites[ind]-v.mid.values)},index=v.index))
q=q.join(pd.concat(pairs)).join(genes[['num1_0','num15_0','num1_d2','num15_d2']].add_prefix('host_'),on='gene')
q['active']=(q.num1_0>0)&(q.num15_0>0)
q['clean']=(q.black==0)&(q['map']>0)
q['eligible']=q.clean&q.active&(q.dist<=100000)
q['label']=q.gene.isin(sel)
q['xmean']=(q.num1_0+q.num15_0)/2
q['host_mean']=(q.host_num1_0+q.host_num15_0)/2
q['len']=q.hi-q.lo
# Avoid multiple votes for a host. Exclude any gene assigned to the focal family from controls.
focal=set(q.loc[q.focus&(q.dist<=100000),'gene'])
pool=q[q.eligible&(q.focus|~q.gene.isin(focal))].sort_values(['dist','chrom','lo']).drop_duplicates('gene').copy()
a=q[q.focus].copy()
audit=[]
def track(tab,label,name):
    path,=D.glob(name)
    tab[label],tot=signal(tab,path)
    audit.append([label,path.name,tot,len(tab)])
track(pool,'access','GSE275948_EPSC_P0.bw')
for tag,pattern in [('ATAC0','GSE275948_EPSC_P0.bw'),('ATAC2','GSE275948_EPSC_P2.bw')]:
    track(a,tag,pattern)
for j in range(6):
    track(a,['control','drug','ko_drug'][j//2]+str(1+j%2),'GSM'+str(8723039+j)+'*.bw')
for i in ('1','2'):
    a['drug_change'+i]=np.log2((a['drug'+i]+1)/(a['control'+i]+1))
    a['ko_change'+i]=np.log2((a['ko_drug'+i]+1)/(a['drug'+i]+1))
# KO and WT labels are separate clone series. Index-wise display is descriptive only.
a['atac_change']=np.log2((a.ATAC2+1)/(a.ATAC0+1))
a['RNA_both_up']=(a.num1_d2>0)&(a.num15_d2>0)
for z in ('control','drug','ko_drug'):
    a[z]=(a[z+'1']+a[z+'2'])/2
a['drug_effect']=np.log2((a.drug+1)/(a.control+1))
a['ko_effect']=np.log2((a.ko_drug+1)/(a.drug+1))
emit(a,'{}'.format(out/'element.tsv'))
summ=[]
for key,b in a.groupby(['clean','RNA_both_up','adjacent']):
    summ.append([*key,len(b)]+[b[col].median() for col in ['atac_change','drug_effect','ko_effect']])
emit(pd.DataFrame(summ,columns='clean both_up adjacent n access drug ko'.split()),out/'tracks.tsv')
# Preserve the published P2 contact signal at predeclared TSS windows only.
anchors=g[g.gene.isin(sel)].copy()
anchors['lo']=anchors.tss-2000
anchors['hi']=anchors.tss+2001
track(anchors,'P2_contact','GSE276022*LTR5_Hs*.bw')
emit(anchors,out/'anchors.tsv')
emit(pd.DataFrame(audit,columns='measurement file integral windows'.split()),out/'integrals.tsv')
pool=pool.sort_values(['chrom','lo']).reset_index(drop=True)
cols=['dist','host_mean','access','map','xmean','len']
v=pool[cols].copy()
for col in set(cols)-{'map'}:v[col]=np.log1p(v[col])
z=(v-v.mean())/v.std()
i=pool[pool.focus].index.to_numpy()
j=pool[~pool.focus].index.to_numpy()
assert len(i)>0 and len(j)>0 and np.isfinite(z.values).all()
# Nearest control with replacement. Preserve all pairs and sensitivity within a unit multivariate distance.
dst,idx=cKDTree(z.loc[j]).query(z.loc[i])
b=pool.loc[i].reset_index(drop=True)
c=pool.loc[j[idx]].reset_index(drop=True)
matches=pd.concat([b[['chrom','lo','gene','label','num1_d2','num15_d2','host_num1_d2','host_num15_d2']+cols],
                   c[['gene','chrom','host_num1_d2','host_num15_d2']+cols].add_prefix('ctrl_')],axis=1)
matches['distance']=dst
matches['both_up']=(matches.num1_d2>0)&(matches.num15_d2>0)
emit(matches,out/'pairs.tsv')
audit=[]
for mask,tag in [(np.ones(len(b),bool),'all'),(dst<=1,'close'),(matches.both_up,'both_up'),(~matches.label,'outside_panel')]:
    u=matches[mask]
    if u.empty:continue
    for k in ['num1','num15']:
        col='host_'+k+'_d2'
        delta=u[col]-u['ctrl_'+col]
        omit=[delta[(u.chrom!=ch)&(u.ctrl_chrom!=ch)].mean() for ch in sorted(set(u.chrom)|set(u.ctrl_chrom))]
        audit.append([tag,k,len(u),u.ctrl_gene.nunique(),u[col].mean(),u['ctrl_'+col].mean(),delta.mean(),delta.median(),min(omit),max(omit)])
emit(pd.DataFrame(audit,columns='set group n controls focus comparator difference median low high'.split()),out/'host.tsv')
balance=[]
for mask,tag in [(np.ones(len(b),bool),'all'),(dst<=1,'close')]:
    for col in cols:
        balance.append([tag,col,np.mean(z.loc[i[mask],col])-np.mean(z.loc[j,col]),np.mean(z.loc[i[mask],col])-np.mean(z.loc[j[idx[mask]],col])])
emit(pd.DataFrame(balance,columns='set feature before after'.split()),out/'balance.tsv')
flow=[('LTR5_Hs',len(a)),('clean',int(a.clean.sum())),('eligible',int(a.eligible.sum())),('unique_hosts',len(i)),('naive_panel_hosts',sum(b.label)),('other_active_hosts',len(j))]
for k in ['num1','num15']:
    col='host_'+k+'_d2'
    flow.append(('unmatched_mean_difference_'+k,b[col].mean()-pool.loc[j,col].mean()))
emit(pd.DataFrame(flow,columns=['step','value']),out/'selection.tsv')
