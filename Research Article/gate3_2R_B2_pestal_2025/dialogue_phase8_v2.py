"""E18 and adult Cebpb RNA effects, adult ChIP and ATAC around annotated gene starts."""
from dialogue_extension import *
from bisect import bisect_left,bisect_right
from collections import defaultdict
from math import log2

SHARED=['Car4','Perp','Cpne5']
OTHER=['Fcgr2b','Klf2','Pparg']


def rna(check):
    a=pd.read_csv(RAW/'GSE173970_RNAseq_samples_gene_counts.csv.gz',index_col=0).set_index('gene_name')
    ids=[f'preAM_Cebpb{g}_{i+1}' for g,n in [('WT',3),('KO',4)] for i in range(n)]
    x=unique_symbols(cpm(a[ids]))
    for j,n in enumerate(ids):assert '['+n+']' in geo(173970)['GSM'+str(5283688+j)]
    adult=pd.read_table(RUN/'pestal_dialogue_verify_v2/joined.tsv',index_col='gene')
    assert len(adult)==11121
    y=adult[['Klf4_loss','low','high','panel']].copy()
    y['adult_WT']=adult.filter(regex='^CebpbWT_').mean(axis=1)
    y['pre_WT']=x[ids[:3]].mean(axis=1)
    y['pre_KO']=x[ids[3:]].mean(axis=1)
    y['pre_support']=x.ge(1).sum(axis=1)
    y['E18']=delta(np.log2(x+1),ids[3:],ids[:3])
    y['detected']=y.pre_support.ge(2)
    ratio=(x[ids[3:]]+1).prod(axis=1)**.25/(x[ids[:3]]+1).prod(axis=1)**(1/3)
    check.append(('precursor ratios',int(y.E18.count()),(y.E18-np.log2(ratio)).abs().max()))
    return y


def atac():
    from openpyxl import load_workbook
    def rows(name):
        book=load_workbook(EXT/('GSE173970_'+name+'.xlsx'),read_only=True,data_only=True)
        yield from book.active.values
        book.close()
    xl=rows('counts_matrix')
    head=next(xl)
    expected=[f'AL_DD_{246+i}_S{i+1}' for i in range(6)]
    assert list(head[1:7])==expected
    for j,n in enumerate(expected):assert n in geo(173970)['GSM'+str(5283716+j)]
    # Keep peak identifiers, summing only the selected 6 count columns across distinct peaks.
    peaks=pd.DataFrame([r[:7] for r in xl],columns=head[:7]).set_index('PrimaryID')
    assert peaks.index.is_unique
    ann=rows('peak_annotation')
    h=next(ann)
    assert list(h[:4])==['PrimaryID','chr','start','end']
    coords=pd.DataFrame([r[:4] for r in ann],columns=h[:4]).drop_duplicates().set_index('PrimaryID')
    pat=r'chr(?:[1-9]|1[0-9]|X|Y)\.\d+\.\d+'
    primary=peaks.index[peaks.index.str.fullmatch(pat)]
    coords=coords.loc[coords.index.str.fullmatch(pat,na=False)]
    assert len(peaks)==83508 and len(primary)==83385
    assert coords.index.is_unique and set(primary)==set(coords.index)
    assert (coords.chr+'.'+coords.start.astype(int).astype(str)+'.'+coords.end.astype(int).astype(str)==coords.index).all()
    # ChIPseeker uses one-based inclusive coordinates.
    coords['start']=coords.start.astype(int)-1
    coords['end']=coords.end.astype(int)
    return coords,cpm(peaks.astype(float)).loc[primary]


def track(n):
    q=pd.read_csv(next(EXT.glob(f'GSM{n}*narrowPeak.gz')),sep=r'\s+',header=None,index_col=False,usecols=[0,1,2],
                  names=['chr','start','end'],dtype={'chr':str})
    q['chr']='chr'+q.chr.str.removeprefix('chr')
    return q


def windows(a,peaks,values,check):
    genes=symbols().reindex(a.index).dropna()
    genes=genes[genes.chrom.str.fullmatch(r'chr(?:[1-9]|1[0-9]|X|Y)')]
    areas=defaultdict(dict)
    for label,tab in [('atac',peaks),('ip1',track(6138980)),('ip2',track(6138982))]:
        for chrom,d in tab.groupby('chr'):
            v=d.sort_values('start')
            areas[chrom][label]=(v.start.to_numpy(),v.end.to_numpy(),v.index.to_numpy(),
                                  int((v.end-v.start).max()),np.sort(v.end.to_numpy()))
    linked=[]
    ct=[]
    checked=0
    for g,t in genes.iterrows():
        l,r=int(t.tss)-2000,int(t.tss)+2001
        row=dict(gene=g,chrom=t.chrom,left=l,right=r)
        for k in ['ip1','ip2','atac']:
            if k not in areas[t.chrom]:
                row[k]=np.nan
                continue
            starts,ends,ids,w,rs=areas[t.chrom][k]
            j=np.arange(bisect_right(starts,l-w),bisect_left(starts,r))
            hits=ids[j[ends[j]>l]]
            row[k]=len(hits)
            assert len(hits)==bisect_left(starts,r)-bisect_right(rs,l)
            checked+=1
            if k=='atac':
                linked.extend((g,i) for i in hits)
        ct.append(row)
    check.append(('TSS window counts',checked,0.))
    ct=pd.DataFrame(ct).set_index('gene')
    links=pd.DataFrame(linked,columns=['gene','peak'])
    assert links.peak.isin(peaks.index).all()
    save(links,'peak_links')
    activity=links.join(values,on='peak').drop(columns='peak').groupby('gene').sum()
    v=np.log2(activity+1)
    ct['ATAC']=v.iloc[:,3:].mean(axis=1)-v.iloc[:,:3].mean(axis=1)
    ct['ATAC_WT']=activity.iloc[:,:3].mean(axis=1)
    ct['ATAC_KO']=activity.iloc[:,3:].mean(axis=1)
    ct['replicated_window']=((ct.ip1>0)&(ct.ip2>0)).where(ct.ip1.notna()&ct.ip2.notna())
    return a.join(ct)


def context(y):
    pool=y[(~y.panel)&y.replicated_window.notna()&y.adult_WT.notna()]
    rows=[]
    for g in SHARED+OTHER:
        if g not in y.index:continue
        x=y.loc[g]
        distances=abs(np.log2(pool.adult_WT+1)-np.log2(x.adult_WT+1))
        a=pool.loc[distances.sort_values().iloc[:100].index]
        rows.append(dict(gene=g,n=len(a),WT_CPM=x.adult_WT,WT_controls=a.adult_WT.median(),
                         max_log_gap=distances.loc[a.index].max(),two_IPs=x.replicated_window,
                         fraction_two_IPs=a.replicated_window.astype(float).mean(),accessible_n=a.ATAC.count(),
                         control_ATAC=a.ATAC.median(),ATAC=x.ATAC))
    save(pd.DataFrame(rows),'context')


def plot(y):
    z=y.reindex(AM)
    f=plate('08   /   DEVELOPMENT','When do the adult expression differences appear?',
            'Each column compares knockout with its own control. E18 refers to prenatal pre-AMs. The two adult Cebpb strata share WT libraries.',6.65)
    ax=f.add_axes([.155,.21,.757,.57])
    disp=z[['E18','low','high','Klf4_loss']].copy()
    disp.loc[~z.detected,'E18']=np.nan
    heat(ax,disp,['Cebpb loss   /   E18','Adult CD11b-low','Adult CD11b-high','Adult Klf4 loss'],AM,4)
    ax.axvline(2.5,c='white',lw=5)
    for j in [2.5,5.5]:ax.axhline(j,c='white',lw=4)
    finish(f,'development','Cebpb uses log₂(CPM + 1) and Klf4 uses log₂(TPM + 1). Color saturates at ±4. Dashes mark missing or low-signal E18 genes.\nThe prenatal samples do not measure the consequence of Klf4 loss.')
    f=plate('08   /   ADULT CHROMATIN','Adult C/EBPβ binding and local accessibility',
            'The same ±2 kb window around each gene start is used for both WT ChIP samples and the adult ATAC contrast.',6.5)
    ax=f.add_axes([.147,.213,.29,.504])
    bx=f.add_axes([.565,.213,.372,.504])
    for i,g in enumerate(AM):
        row=z.loc[g]
        for j,k in enumerate(['ip1','ip2']):
            if pd.isna(row[k]):ax.text(j,i,'—',ha='center',va='center')
            else:ax.scatter(j,i,facecolors=TEAL if row[k]>0 else 'white',s=86,edgecolors=TEAL)
        if np.isfinite(row.ATAC):
            bx.barh(i,row.ATAC,color=TEAL if row.ATAC>0 else ORANGE,height=.49)
            bx.text(1.025,i,f'{row.ATAC:+.2f}',transform=bx.get_yaxis_transform(),va='center',size=9)
        else:bx.text(.03,i,'No mapped ATAC peak',transform=bx.get_yaxis_transform(),va='center',color=GREY,fontsize=9)
    for panel in (ax,bx):
        panel.set_ylim(len(AM)-.5,-.5)
        panel.set_yticks(range(len(AM)),AM if panel==ax else ['']*len(AM),fontstyle='italic')
        panel.grid(axis='y',color='#e6ecf0')
    ax.set_xlim(-.6,1.6)
    ax.set_xticks([0,1],['WT ChIP 1','WT ChIP 2'])
    ax.set_title('C/EBPβ peak present?',fontsize=11)
    bx.axvline(0,color=INK,lw=.8)
    bx.set_xlabel('Cebpb KO − WT  /  log₂(CPM + 1)')
    bx.set_title('ATAC signal near the gene start',fontsize=11)
    finish(f,'chromatin','Filled circles indicate at least one called C/EBPβ peak, open circles indicate none. Bars aggregate overlapping ATAC peaks.\nThese tracks do not measure KLF4 occupancy. Multiple genes can share a window or peak.')


def main():
    import shutil
    shutil.copyfile(EXT/'failed8_v1/receipt.json',OUT/'failed_receipt.json')
    checks=[]
    x=rna(checks)
    ann,activity=atac()
    y=windows(x,ann,activity,checks)
    save(y,'features',True)
    save(y[y.panel],'stage',True)
    context(y)
    verify(checks)
    plot(y)
if __name__=='__main__':main()
