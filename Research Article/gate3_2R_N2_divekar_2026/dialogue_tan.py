"""Exploratory comparison of WTAP across published AD data sources and analysis units."""
from pathlib import Path
import sys
import gzip
import csv
import numpy as np
import pandas as pd
from dialogue_ad_sources import clinical, PANEL, emit, D, soft

R = Path('analysis/research/runs')


def rank(a,b):
    if a.nunique()<2 or b.nunique()<2 or len(a)<3:
        return np.nan
    return a.rank().corr(b.rank())


def bulk(out):
    meta,raw=clinical()
    normalized=pd.read_csv(D/'GSE193309_count_matrix_normalized.csv.gz',index_col=0)
    assert normalized.index.equals(raw.index) and set(normalized)==set(raw)
    normalized=normalized.loc[:,raw.columns]
    assert (normalized.to_numpy()>=0).all() and np.isfinite(normalized.to_numpy()).all()
    # Check that the supplied normalized matrix represents per-library scaling.
    x,y=raw.loc[PANEL],normalized.loc[PANEL]
    scale=normalized.sum()/raw.sum()
    np.testing.assert_allclose(x.mul(scale,axis=1),y,rtol=1e-5,atol=1e-6)
    contrasts,links,donors=[],[],[]
    base=meta.set_index('title')
    for label,mat in [('TMM',normalized.loc[PANEL]),('CPM',raw.loc[PANEL]/raw.sum()*1e6)]:
        v=base.join(np.log2(1+mat).T,how='left',validate='one_to_one')
        assert not v[PANEL].isna().any().any()
        valid=v[v.valid]
        keys=['donor','visit','day']
        sites=valid.groupby(keys+['site'])[PANEL].mean().unstack('site').dropna()
        pooled=v.groupby(['donor','site'])[PANEL].mean().unstack('site').dropna()
        regions=valid.groupby(keys+['anatomic_region','site'])[PANEL].mean().unstack('site').dropna()
        shared=regions.groupby(level=keys).mean()
        first=sites.sort_index(level='day').groupby(level='donor').head(1)
        for subset,t in [('all_biopsies',v),('valid_biopsies',valid)]:
            u=t[t.site=='LS']
            w=t[t.site=='NL']
            for gene in PANEL:
                contrasts.append([label,subset,gene,len(u),len(w),np.nan,u[gene].median()-w[gene].median(),
                                  np.nan,np.nan,np.nan,np.nan])
            for scope,h in [('both',t),('LS',u),('NL',w)]:
                for gene in ['S100A9','SERPINB3','FLG','KRT1']:
                    links.append([label,subset,scope,gene,len(h),rank(h.WTAP,h[gene])])
        for subset,q in [('donor_sites',pooled),('matched_visits',sites),('first_pair',first),('region_pairs',shared)]:
            gap=q.xs('LS',axis=1,level=1)-q.xs('NL',axis=1,level=1)
            avg=gap.groupby(level='donor').mean()
            for gene in PANEL:
                d=avg[gene]
                leave=[d.drop(i).median() for i in d.index]
                contrasts.append([label,subset,gene,len(q),len(q),len(d),d.median(),(d>0).sum(),(d<0).sum(),min(leave),max(leave)])
                donors.extend([label,subset,gene,key,val] for key,val in d.items())
                if gene!='WTAP':
                    links.append([label,subset,'LS-NL',gene,len(d),rank(avg.WTAP,d)])
        if label=='CPM':
            ref=pd.read_csv(R/'dv26_advisits_v1/visits.tsv',sep='\t',dtype={'visit':str})
            ref=ref[ref.method=='CPM'].pivot(index=['donor','visit'],columns='gene',values='gap')
            gap=sites.xs('LS',axis=1,level=1)-sites.xs('NL',axis=1,level=1)
            assert gap.droplevel('day').index.equals(ref.index)
            np.testing.assert_allclose(gap.to_numpy(),ref[PANEL].to_numpy(),atol=1e-7)
    emit(pd.DataFrame(contrasts,columns='scale scope gene LS NL donors delta higher lower loo_min loo_max'.split()),out/'bulk.tsv')
    emit(pd.DataFrame(donors,columns='scale scope gene donor delta'.split()),out/'donors.tsv')
    emit(pd.DataFrame(links,columns='scale scope sample gene n spearman_WTAP'.split()),out/'association.tsv')


def atlas(out):
    lib=pd.read_csv(R/'dv26_adcells_v1/counts.tsv',sep='\t')
    k=lib[lib.keratinocyte]
    rows=[]
    for pop,v in [('all',lib),('KC',k)]+[(s,g) for s,g in k.groupby('state')]:
        for unit,fields in [('cells',['site']),('library',['gsm','site']),('donor',['donor','site'])]:
            if pop not in ['all','KC'] and unit!='donor':
                continue
            a=v.groupby(fields)[['cells','umis',*PANEL,*['det_'+j for j in PANEL]]].sum().reset_index()
            if unit=='donor':
                a=a[a.cells>=20]
                a=a[a.groupby('donor').site.transform('size')==2]
            for gene in PANEL:
                for metric,y in [('detected_pp',100*a['det_'+gene]/a.cells),
                                 ('captured_per_cell',a[gene]/a.cells),
                                 ('logCPM',np.log2(1+1e6*a[gene]/a.umis))]:
                    b=a.assign(y=y)
                    ls=b.loc[b.site=='LS','y']
                    nl=b.loc[b.site=='NL','y']
                    if unit=='donor':
                        p=b.pivot(index='donor',columns='site',values='y').reindex(columns=['LS','NL'])
                        delta=p.LS-p.NL
                        med=delta.median()
                        higher=int((delta>0).sum())
                    else:
                        med=higher=np.nan
                    rows.append([pop,unit,gene,metric,len(ls),len(nl),ls.mean(),nl.mean(),
                                 ls.mean()-nl.mean(),med,higher])
    emit(pd.DataFrame(rows,columns=('population weighting gene metric n_LS n_NL LS NL mean_gap '
                                    'median_paired higher').split()),out/'atlas.tsv')

def he(out):
    markers=['KRT1','KRT5','KRT15']
    rows=[]
    src=[x for x in soft(147424) if x[1].endswith(('_LS','_NL'))]
    assert len(src)==9
    for gsm,title,details,files in src:
        assert len(files)==1 and files[0].startswith(gsm+'_')
        site=title.split('_')[-1]
        assert details['tissue type'].lower()=={'LS':'lesional','NL':'non-lesional'}[site]
        x={}
        with gzip.open(D/'tan147424'/files[0],'rt') as stream:
            header=next(csv.reader([next(stream)]))[1:]
            assert len(header)==len(set(header))
            for line in stream:
                label,_,remainder=line.partition(',')
                name=label.strip('"')
                if name not in PANEL+markers:
                    continue
                assert name not in x
                v=np.fromstring(remainder.strip(),sep=',')
                assert len(v)==len(header) and np.isfinite(v).all() and min(v)>=0
                x[name]=v
        assert set(markers)<=set(x)
        nmarker=sum((x[g]>0).astype(int) for g in markers)
        for m in (0,1,2):
            sel=nmarker>=m
            for gene in PANEL:
                if m and gene=='KRT1':
                    continue
                pos=mean=np.nan
                if gene in x and sel.any():
                    pos=100*(x[gene][sel]>0).mean()
                    mean=x[gene][sel].mean()
                rows.append([gsm,title,site,m,gene,len(header),sel.sum(),gene in x,pos,mean])
    z=pd.DataFrame(rows,columns='gsm sample site marker_min gene cells selected available detected_pp log_mean'.split())
    emit(z,out/'he_samples.tsv')
    stats=[]
    for (m,gene),v in z.groupby(['marker_min','gene']):
        for key in ['detected_pp','log_mean']:
            f=v.dropna(subset=[key])
            for unit in ['cells','library']:
                def avg(s):
                    if not len(s):
                        return np.nan
                    return np.average(s[key],weights=s.selected if unit=='cells' else None)
                ls,nl=[f[f.site==site] for site in ['LS','NL']]
                delta=avg(ls)-avg(nl)
                omit=[avg(ls.drop(i,errors='ignore'))-avg(nl.drop(i,errors='ignore')) for i in f.index]
                stats.append([m,gene,key,unit,len(ls),len(nl),ls.selected.sum(),nl.selected.sum(),
                              avg(ls),avg(nl),delta,min(omit,default=np.nan),max(omit,default=np.nan)])
    emit(pd.DataFrame(stats,columns=('marker_min gene metric weighting LS_samples NL_samples LS_cells '
         'NL_cells LS NL gap omit_min omit_max').split()),out/'he_contrasts.tsv')


if __name__=='__main__':
    dest=Path(sys.argv[1])
    bulk(dest)
    atlas(dest)
    he(dest)
