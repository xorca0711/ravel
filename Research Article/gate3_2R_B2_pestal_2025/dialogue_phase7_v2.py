"""Independent Gata6-loss, simultaneous signal and stromal maintenance contrasts."""
from dialogue_extension import *
from statistics import mean
from math import log2
import csv

KEYS=['Rosas','Okabe','RA','OM','RA_OM','interaction','withdrawal','ATRA','stroma','BMS','separation']


def array(n,checks,labels):
    platform=1261 if n==47049 else 6887
    with gzip.open(EXT/f'{platform}.annot.gz','rt',encoding='latin1') as fp:
        header=next(l for l in fp if l.startswith('ID\t'))
        assert header.split('\t')[2]=='Gene symbol'
        pairs=[]
        for l in fp:
            z=l.rstrip('\n').split('\t')
            if len(z)>2 and z[2] in CAVITY:pairs.append((z[0],z[2]))
    names=pd.Series({a:b for a,b in pairs})
    assert len(names)>0
    with gzip.open(EXT/f'{n}.matrix.gz','rt',encoding='latin1') as fp:
        next(s for s in fp if s.startswith('!series_matrix_table_begin'))
        a=pd.read_table(fp,index_col=0,comment='!',low_memory=False)
    titles=geo(n)
    assert set(a.columns)==set(titles)
    a=a[sorted(titles)]
    for k in a:labels.append([n,k,titles[k]])
    idx=names.index.intersection(a.index)
    assert len(idx)>0
    x=a.loc[idx].apply(pd.to_numeric,errors='coerce')
    # Missing values affect a whole probe. Never invent a floor for negative signals.
    x=x.loc[(x>=0).all(axis=1)]
    y=np.log2(x+1)
    det=pd.DataFrame(np.nan,index=x.index,columns=x.columns)
    if platform==6887:
        file=next(EXT.glob(f'GSE{n}_non-normalized*'))
        raw=pd.read_table(file,index_col=0).dropna(axis=1,how='all')
        assert list(raw.columns[::2])==[f'SAMPLE {i+1}' for i in range(x.shape[1])]
        desc={m.splitlines()[0]:re.search(r'!Sample_description = (.*)',m)[1] for m in
              (META/f'GSE{n}.txt').read_text(encoding='utf8').split('^SAMPLE = ')[1:]}
        assert list(raw.columns[::2])==[desc[g] for g in x.columns]
        raw=raw[raw.index.notna()]
        assert raw.index.is_unique and x.index.isin(raw.index).all()
        det=raw.iloc[:,1::2].reindex(x.index)
        det.columns=x.columns
    out=pd.DataFrame(dict(gene=names.loc[x.index],platform=platform,series=n))
    out.index.name='probe'
    out['detected']=det.lt(.05).sum(axis=1) if platform==6887 else np.nan
    out['libraries']=x.shape[1]
    out['min_signal']=x.min(axis=1)
    out['max_signal']=x.max(axis=1)
    def compare(key,test,ctrl):
        out[key]=delta(y,list(x.columns[test]),list(x.columns[ctrl]))
        check=[mean(log2(v+1) for v in r[test])-mean(log2(v+1) for v in r[ctrl]) for r in x.to_numpy()]
        checks.append((key+' probe log ratios',len(out),abs(out[key]-check).max()))
    if n==47049:
        assert 'knockout' in titles[x.columns[0]].lower()
        compare('Rosas',slice(0,3),slice(3,6))
    elif n==56684:
        assert 'KO' in titles[x.columns[2]]
        compare('Okabe',slice(2,4),slice(0,2))
    else:
        assert [titles[t].split('_')[1] for t in x.columns[::2]]==['untreated','ATRA','OMsup','ATRA+OMsup']
        compare('RA',slice(2,4),slice(0,2))
        compare('OM',slice(4,6),slice(0,2))
        compare('RA_OM',slice(6,8),slice(0,2))
        out['interaction']=out.RA_OM-out.RA-out.OM
    return out.reset_index()


def main():
    import shutil
    shutil.copyfile(EXT/'failed7_v1/receipt.json',OUT/'failed_receipt.json')
    checks=[]
    labels=[]
    probes=pd.concat([array(i,checks,labels) for i in (47049,56684,56683)],ignore_index=True)
    save(probes,'probes')
    arr=probes.groupby('gene')[KEYS[:6]].median().reindex(CAVITY)
    cols={}
    groups={}
    for acc,label in geo(130815).items():
        if not label.startswith('LCM_'):continue
        x=pd.read_table(next(EXT.glob(acc+'_*.tsv.gz')),comment='#',index_col='ID_REF')
        assert x.index.is_unique
        labels.append([130815,acc,label])
        groups.setdefault(label.lower().rsplit('_',1)[0][4:],[]).append(acc)
        cols[acc]=x[['count','VALUE']]
    assert len(groups)==6 and all(len(v)==3 for v in groups.values())
    save(pd.DataFrame(labels,columns=['series','library','title']),'samples')
    counts=pd.DataFrame({k:x['count'] for k,x in cols.items()})
    vals=pd.DataFrame({k:x['VALUE'] for k,x in cols.items()})
    raw=indexed(cpm(counts)).reindex(CAVITY)
    alt=indexed(vals).reindex(CAVITY)
    a=np.log2(raw+1)
    b=np.log2(alt+1)
    audit=pd.DataFrame(index=a.index)
    for group,ids in groups.items():
        audit[group+'_mean_CPM']=raw[ids].mean(axis=1)
        audit[group+'_positive']=raw[ids].gt(0).sum(axis=1)
    for key,t,c in [('withdrawal','in_vitro','in_vivo'),('ATRA','atra','in_vitro'),
                    ('stroma','pdpn_cc','in_vitro'),('BMS','bms','pdpn_cc'),('separation','pdpn_tw','pdpn_cc')]:
        v=delta(a,groups[t],groups[c])
        arr[key]=v
        audit[key]=v
        audit[key+'_nRPKM']=delta(b,groups[t],groups[c])
        ratio=(raw[groups[t]]+1).prod(axis=1)/(raw[groups[c]]+1).prod(axis=1)
        checks.append((key+' CPM check',v.count(),abs(np.log2(ratio)/3-v).max()))
    audit.index.name='gene'
    save(audit,'stromal',True)
    # Probe support is distinct from an effect or significance filter.
    for key,n in [('Rosas',47049),('Okabe',56684),('RA',56683)]:
        sub=probes[probes.series==n]
        arr[key+'_probes']=sub.groupby('gene').size()
        for k in (['RA','OM','RA_OM','interaction'] if n==56683 else [key]):
            g=sub.groupby('gene')[k]
            arr[k+'_discordant']=(g.min()<0)&(g.max()>0)
        if key!='Rosas':
            hit=sub[sub.detected>=2].groupby('gene')
            arr[key+'_supported']=hit.size().reindex(arr.index,fill_value=0)
            arr[key+'_det_median']=hit[key].median()
    arr.index.name='gene'
    save(arr,'contrasts',True)
    verify(checks)
    f=plate('07   /   CAVITY','Which responses persist across loss and niche perturbations?',
            'Within-study log₂ differences. A dot marks mixed probe signs, a dagger flags limited Illumina detection and a dash marks missing data.',7.45)
    ax=f.add_axes([.113,.24,.84,.57])
    field=['Rosas','Okabe','RA','OM','RA_OM','interaction','withdrawal','ATRA','stroma','BMS','separation']
    heat(ax,arr[field],['KO\nRosas','KO\nOkabe','RA','Omentum','Both','Interaction','Culture','ATRA','Stroma','BMS493','Transwell'],CAVITY,3)
    for j,k in enumerate(field[:6]):
        for i,g in enumerate(CAVITY):
            if pd.isna(arr.loc[g,k]):continue
            text=ax.texts[i*len(field)+j]
            sup='Okabe' if j==1 else 'RA'
            if j>0 and arr.loc[g,sup+'_supported']==0:text.set_text(text.get_text()+'†')
            elif arr.loc[g,k+'_discordant']:text.set_text(text.get_text()+'·')
    for x in (1.5,5.5):ax.axvline(x,color='white',lw=4)
    for x in (2.5,5.5,6.5):ax.axhline(x,color='white',lw=2)
    finish(f,'cavity','Left, Gata6 loss vs control. Middle, BMDM treatments vs vehicle and the difference of RA responses. Right, established LCM cultures.\nCulture vs fresh, ATRA and stroma vs culture, BMS493 and transwell vs direct coculture. Colors saturate at ±3.')
if __name__=='__main__':main()
