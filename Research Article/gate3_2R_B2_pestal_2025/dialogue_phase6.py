"""Origin contrasts stratified by injury and stage. SC labels are omission blocks only."""
from dialogue_extension import *

GROUPS={'B21':'T2_B','B60':'T3_B','F4':'T2_F','F60':'T3_F'}
EXCLUDE='Klf2 Klf4 Itgax Itgam Siglecf Cd24a Ptprc'.split()


def main():
    titles=geo(134397)
    keys=[]
    for acc,t in titles.items():
        m=re.fullmatch(r'(SC\d+)_(T[23]_[BF])_AM([RD])_R\d+',t)
        if m:
            block,label,side=m.groups()
            keys.append(dict(accession=acc,sample=t,block=block,arm=side,
                             group=next(g for g,k in GROUPS.items() if k==label)))
    key=pd.DataFrame(keys).set_index("sample")
    assert key.index.is_unique and len(key)==38 and (key.groupby(['group','block']).arm.nunique()==2).all()
    cnt=pd.read_table(EXT/'GSE134397_RNAseq_rawcounts_table.txt.gz',skiprows=1,
                      encoding='latin1',index_col=0)[key.index].astype(float)
    key['total']=cnt.sum()
    a=indexed(cpm(cnt))
    z=np.log2(a+1)
    key['Klf2_CPM']=a.loc['Klf2']
    save(key,'libraries',True)
    frame=lung()[['Klf4_loss','S5_author_lfc']].join(pd.DataFrame(index=a.index),how='inner')
    ok=pd.Series(True,index=a.index)
    checks=[]
    columns={}
    means={}
    for g in GROUPS:
        sub=key[key.group==g]
        donor=sub.index[sub.arm=='D'].tolist()
        resident=sub.index[sub.arm=='R'].tolist()
        columns[g]=donor,resident
        means[g]=[z[v].mean(axis=1) for v in columns[g]]
        v=delta(z,donor,resident)
        frame[g]=v
        frame[g+'_mean_CPM']=a[sub.index].mean(axis=1)
        ok &= a[sub.index].mean(axis=1)>=1
        ratios=np.log2(np.exp2(z[donor]).prod(axis=1)/np.exp2(z[resident]).prod(axis=1))/len(donor)
        checks.append((g+' geometric mean contrast',len(v),abs(ratios-v).max()))
        for b in sub.block.unique():
            drop=set(sub.index[sub.block==b])
            frame[g+'_'+b]=delta(z,[c for c in donor if c not in drop],[c for c in resident if c not in drop])
    eligible=frame.index.intersection(ok[ok].index).difference(EXCLUDE)
    frame['common']=frame.index.isin(eligible) & frame.Klf4_loss.notna() & frame[list(GROUPS)].notna().all(axis=1)
    assert frame.common.any()
    # Common shifts in both origins can reflect a time-varying injury response.
    for early,late in [('B21','B60'),('F4','F60')]:
        l,r=[means[early][j]-means[late][j] for j in [0,1]]
        frame[early+'_shared_time']=((l*r>0)&(l.abs()>=1)&(r.abs()>=1)).reindex(frame.index)
    frame.index.name='gene'
    rows=[]
    for g in GROUPS:
        om=[c for c in frame if c.startswith(g+'_SC')]
        stable=(np.sign(frame[om]).eq(np.sign(frame[g]),axis=0)).all(axis=1)
        frame[g+'_stable']=stable
        for name,keep in [('common',frame.common),('remove_time',frame.common & ~(
                frame.B21_shared_time|frame.F4_shared_time)),('stable_1',frame.common & stable & (frame[g].abs()>=1)),
                ('stable_0.5',frame.common & stable & (frame[g].abs()>=.5))]:
            d=frame.loc[keep]
            loo=[corr(d[k],d.Klf4_loss) for k in om]
            rho=corr(d[g],d.Klf4_loss)
            if len(d)>3 and np.isfinite(rho):
                checks.append((g+' '+name+' matched ranks',len(d),abs(rho-d[g].rank().corr(d.Klf4_loss.rank()))))
            rows.append(dict(group=g,subset=name,n=len(d),rho=rho,min_omit=min(loo),max_omit=max(loo),
                author_rho=corr(d[g],-d.S5_author_lfc),mo_n=(d[g]>0).sum(),tr_n=(d[g]<0).sum(),
                mo_median=d.loc[d[g]>0,'Klf4_loss'].median(),tr_median=d.loc[d[g]<0,'Klf4_loss'].median(),
                concordant=(d[g]*d.Klf4_loss>0).sum()))
    summary=pd.DataFrame(rows)
    save(summary,'comparison')
    save(frame[['Klf4_loss','S5_author_lfc','common','B21_shared_time','F4_shared_time']+
               [c for c in frame if c[:1] in 'BF' and '_SC' not in c]],'genes',True)
    save(frame.loc[frame.index.intersection(AM),:], 'markers',True)
    verify(checks)
    f=plate('06   /   ORIGIN','Does earlier recruitment resemble the Klf4 loss response?',
            'Donor-derived and resident AMs were sorted after a first injury. The Klf4 contrast comes from separate Pestal libraries.',6.7)
    labs=['Bleomycin   d21','Bleomycin   d60','Influenza   d4','Influenza   d60']
    ax=f.add_axes([.162,.235,.313,.48])
    bx=f.add_axes([.62,.235,.325,.48])
    for i,g in enumerate(GROUPS):
        for j,side in enumerate(['R','D']):
            v=key.loc[(key.group==g)&(key.arm==side),'Klf2_CPM']
            ax.scatter(np.log2(1+v),i+(j-.5)*.23+np.linspace(-.042,.042,len(v)),
                       s=26,c=[BLUE,ORANGE][j],marker=['o','D'][j],label=['Resident','Donor'][j] if not i else None)
        for j,sub in enumerate(['common','remove_time']):
            r=summary[(summary.group==g)&(summary.subset==sub)].iloc[0]
            y=i+(j-.5)*.24
            bx.plot([r.min_omit,r.max_omit],[y,y],lw=2,c=[TEAL,GREY][j])
            bx.scatter(r.rho,y,s=42,c=[TEAL,GREY][j],marker=['o','s'][j],
                       label=['Shared genes','Time filter'][j] if not i else None)
    for a in (ax,bx):
        a.set_ylim(3.5,-.5)
        a.set_yticks(range(4),labs if a==ax else ['']*4)
        a.legend(frameon=False,ncol=2,loc='lower center',bbox_to_anchor=(.5,1),fontsize=9)
        a.axhline(1.5,color='#b0cad6',lw=.8)
        a.grid(axis='x',color='#e6ecf0')
    bx.axvline(0,color=INK,lw=.7)
    bx.set_xlim(-.2,.2) if bx.get_xlim()[0]>-.2 and bx.get_xlim()[1]<.2 else None
    ax.set_xlabel('Klf2  /  log₂(CPM + 1) per library')
    bx.set_xlabel('Origin vs Klf4 loss  /  Spearman ρ')
    finish(f,'origin','Ranges omit one SC label at a time. The filter excludes concordant large temporal shifts across both origins.\nEarly donor and resident gates also differ by Siglec-F. Later collections share a high gate.')
if __name__=='__main__':main()
