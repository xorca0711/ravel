"""Compare previously matched windows conditional on independent resting accessibility."""
from dialogue_extension import *
from dialogue_phase3 import blocks, translate, intervals, overlaps
from bisect import bisect_left, bisect_right


def place(data):
    f=blocks('extensions/mm10ToMm9.over.chain.gz')
    b=blocks('extensions/mm9ToMm10.over.chain.gz')
    def convert(c,x):
        y=translate(f,c,x,x+200)
        if y is not None and translate(b,c,y,y+200)==x:return y
        return -1
    for k in ('','_control'):
        data['mm9'+k]=[convert(c,x) for c,x in zip(data.chrom,data['start'+k])]
    data['mapped']=(data.mm9>=0)&(data.mm9_control>=0)


def profile(data):
    peaks=pd.read_table(EXT/'GSE116107_ATACSeqIL4cMacs_union_peaks_max100.txt.gz')
    cols=[f'Res-{j}_R{i}' for i in [1,2] for j in [1,2]]
    assert [geo(116107)[f'GSM{n}'] for n in range(3209034,3209038)]==cols
    vals=cpm(peaks[cols])
    peaks['run1']=vals[cols[:2]].mean(axis=1)
    peaks['run2']=vals[cols[2:]].mean(axis=1)
    # Use the nearest intersecting peak center, breaking ties by coordinate.
    for k in ('','_control'):
        data['peak'+k]=''
        for r in ('run1','run2'):data[r+k]=np.nan
        for c,g in data[data.mapped].groupby('chrom'):
            q=peaks[peaks.chr==c].sort_values(['start','end','PeakID'])
            starts=q.start.to_numpy()
            ends=q.end.to_numpy()
            if not len(q):continue
            width=max(ends-starts)
            for i,l in g['mm9'+k].items():
                ids=np.arange(bisect_right(starts,l-width),bisect_left(starts,l+200))
                ids=ids[ends[ids]>l]
                if len(ids)==0:continue
                j=ids[np.argmin(abs(starts[ids]+ends[ids]-2*l-200))]
                data.at[i,'peak'+k]=q.PeakID.iloc[j]
                for r in ('run1','run2'):data.at[i,r+k]=q[r].iloc[j]
    data['both_peak']=data.run1.notna()&data.run1_control.notna()
    for r in ['run1','run2']:
        data[r+'_gap']=np.log2(1+data[r])-np.log2(1+data[r+'_control'])
        data[r+'_support']=data[[r,r+'_control']].ge(1).all(axis=1)
    data['support']=data.run1_support & data.run2_support
    data['balanced']=data.support & (data.run1_gap.abs()<=1) & (data.run2_gap.abs()<=1)


def summarize(d):
    rows=[]
    filters={'Original':d.id.notna(),'Reciprocal':d.mapped,'Both in union':d.both_peak,
             'Run 1':d.run1_support,'Run 2':d.run2_support,'Both runs':d.support,'Balanced':d.balanced}
    for name,mask in filters.items():
        for stratum,cut in [('All',d.id.notna()),('Proximal',d.dist<2000),('Distal',d.dist>=2000)]:
            z=d[mask&cut]
            diff=z.pu1.astype(int)-z.pu1_control.astype(int)
            loo=[diff[z.chrom!=c].mean()*100 for c in z.chrom.unique()]
            rows.append(dict(subset=name,stratum=stratum,n=len(z),hits=z.pu1.sum(),
                controls=z.pu1_control.sum(),rate=z.pu1.mean(),ctrl_rate=z.pu1_control.mean(),
                difference=100*diff.mean(),min_omit=min(loo,default=np.nan),max_omit=max(loo,default=np.nan),
                n_chrom=z.chrom.nunique(),run1_gap=z.run1_gap.median(),run2_gap=z.run2_gap.median()))
    return pd.DataFrame(rows)


def bhlhe():
    audit=pd.read_table(RUN/'pestal_dialogue_phase3_v1/peaks.tsv').set_index('id')
    a=pd.read_table(RUN/'pestal_dialogue_detail_v1/loci.tsv')
    bed=intervals('extensions/GSM3581128_lpm_naive_light_peaks.bed.gz')
    rows=[]
    for k in a.itertuples():
        v=audit.loc[k.peak_id]
        if v.status!='reciprocal':continue
        left=int(v.mm10_l)
        right=left+int(v.mm39_r-v.mm39_l)
        hit=bed.get(v.chrom,np.empty((0,2)))
        matches=hit[(hit[:,1]>left)&(hit[:,0]<right)]
        rows.append(dict(gene=k.gene,id=k.peak_id,chrom=v.chrom,start=left,end=right,
                         PU1=k.full_hit,BHLHE40=len(matches),intersections='|'.join(f'{l}-{r}' for l,r in matches)))
    save(pd.DataFrame(rows),'locus_context')


def main():
    d=pd.read_table(RUN/'pestal_dialogue_phase3_v1/pairs.tsv')
    assert len(d)==5018 and d.id.is_unique
    place(d)
    profile(d)
    s=summarize(d)
    save(d,'paired_accessibility')
    save(s,'retention')
    bhlhe()
    rows=[]
    for x in s.itertuples():
        if x.n:rows.append(abs(100*(x.hits-x.controls)/x.n-x.difference))
    assert d.balanced.sum()>0
    # Check union presence by counting interval starts and ends independently.
    q=pd.read_table(EXT/'GSE116107_ATACSeqIL4cMacs_union_peaks_max100.txt.gz')
    missed=0
    for c,g in d[d.mapped].groupby('chrom'):
        v=q[q.chr==c]
        l=np.sort(v.start)
        r=np.sort(v.end)
        for k in ('','_control'):
            at=g['mm9'+k]
            present=np.searchsorted(l,at+200)-np.searchsorted(r,at,side='right')>0
            missed+=sum(present!=g['run1'+k].notna())
    verify([('union overlap endpoints',2*d.mapped.sum(),missed),('discordant pairs vs fractions',len(rows),max(rows))])
    f=plate('05   /   CHROMATIN','Does PU.1 overlap persist within accessible regions?',
            'Each row retains a subset of the original pairs. Differences compare KLF2 windows with their own nonpeak controls.',6.5)
    stages=['Original','Reciprocal','Both in union','Both runs','Balanced']
    for j,(label,col) in enumerate([('Proximal',BLUE),('Distal',TEAL)]):
        z=s[s.stratum==label].set_index('subset').loc[stages]
        ax=f.add_axes([.166+.425*j,.215,.32,.478])
        ax.axvline(0,lw=.9,color=GREY)
        for y,x in enumerate(z.itertuples()):
            if x.n:
                ax.plot([x.min_omit,x.max_omit],[y,y],lw=2,color=col)
                ax.scatter(x.difference,y,s=42,c=col)
            ax.text(1.02,y,f'{x.n:,}',transform=ax.get_yaxis_transform(),va='center',fontsize=9)
        ax.set_title(['Under 2 kb from TSS','At least 2 kb from TSS'][j],fontsize=12)
        ax.set_xlabel('PU.1 difference (percentage points)')
        ax.set_yticks(range(5),stages if j==0 else ['']*5)
        v=s[s.subset.isin(stages)]
        ax.set(xlim=(min(-2,v.min_omit.min()-1),max(3,v.max_omit.max()+1)),ylim=(4.5,-.5))
        ax.grid(axis='x',color='#eef2f5')
    finish(f,'accessibility','Labels give retained pair counts. Lines show the range after omitting each chromosome, not confidence intervals.\nBalanced pairs have resting ATAC support in both runs and differ by at most one log₂(CPM + 1) unit per run.')
if __name__=='__main__':main()
