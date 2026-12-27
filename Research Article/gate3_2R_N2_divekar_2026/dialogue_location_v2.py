"""Compare registered spot centers with H&E traces before attributing a stromal gradient."""
import io
import json
import sys
import tarfile
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.path import Path as Polygon
from dialogue_ad_sources import D, SETS, PANEL, sections, emit
from dialogue_ad_space import residual_rho
from dialogue_skin_traces import TRACES


def coordinates():
    with tarfile.open(D/'GSE197023_RAW.tar','r|') as t:
        for member in t:
            name = member.name.split('_',1)[1].split('.')[0]
            if name not in TRACES:
                continue
            with tarfile.open(fileobj=t.extractfile(member),mode='r|gz') as archive:
                files = {Path(obj.name).name:archive.extractfile(obj).read() for obj in archive
                         if obj.name.endswith(('tissue_positions_list.csv','scalefactors_json.json'))}
            z = json.loads(files['scalefactors_json.json'])
            df = pd.read_csv(io.BytesIO(files['tissue_positions_list.csv']),header=None)
            assert not df.duplicated([2,3]).any()
            yield name,(df[df[1]==1].set_index([2,3])[[5,4]]*z['tissue_lowres_scalef'],
                        z['spot_diameter_fullres']*z['tissue_lowres_scalef'])


def distance(pts,line):
    a = np.asarray(line[:-1])
    v = np.diff(line, axis=0)
    offset = pts[:,None,:] - a
    u = ((offset*v).sum(axis=2)/(v*v).sum(axis=1)).clip(0,1)
    return np.linalg.norm(offset-u[:,:,None]*v,axis=2).min(axis=1)


def location(pts, traces, pitch):
    outer, inner = np.full((2,len(pts)),np.inf)
    for edge,base in traces:
        skin = distance(pts,edge)/pitch
        near = distance(pts,base)/pitch
        inside = Polygon(edge+base[::-1]).contains_points(pts) | (skin<near)
        take = np.minimum(skin,near)<np.minimum(outer,np.abs(inner))
        outer[take] = skin[take]
        inner[take] = np.where(inside,near,-near)[take]
    return outer,inner


def smooth(x,edges,idx):
    return np.array([x[sorted(edges[i])].mean() for i in idx])


def main(out):
    ref = pd.read_csv('analysis/research/runs/dv26_adspace_v1/sections.tsv',sep='\t',dtype={'donor':str})
    geo = dict(coordinates())
    assert set(geo) == set(TRACES)
    regions,assoc,points = [],[],[]
    for _,name,depth,vals,nbr,pos in sections():
        if name not in geo:
            assert name == 'AD_4_LS'
            continue
        _,d,s = name.split('_')
        df,diameter = geo[name]
        assert len(pos)==len(df)
        xy = df.reindex(pd.MultiIndex.from_arrays(pos.T)).to_numpy()
        assert np.isfinite(xy).all()
        spacing = np.array([np.linalg.norm(xy[i]-xy[j]) for i,v in enumerate(nbr) for j in v])
        pitch = np.median(spacing)
        # Released image-scale diameter is a display field. Use observed grid pitch only.
        assert np.isfinite(xy).all() and np.isfinite(pitch) and pitch>0
        assert .647 < diameter/pitch < .650 and np.max(np.abs(spacing/pitch-1))<.03
        print(name, 'lowres px: pitch, display diameter, ratio', pitch, diameter, diameter/pitch)
        top,junction = location(xy,TRACES[name],pitch)
        valid = depth>=500
        first = [{j for j in v if valid[j]} for v in nbr]
        second = [set().union(*(first[j] for j in v))-v-{i} for i,v in enumerate(first)]
        deg = np.array(list(map(len,first)))
        eligible = valid & (deg>=2)
        counts = {k:vals[g].sum(axis=1).to_numpy() for k,g in SETS.items()}
        own = {k:v/depth*1e6 for k,v in counts.items()}
        counts.update({g:vals[g].to_numpy() for g in PANEL})
        rich = eligible & (own['epi']>0) & (own['epi']>=np.quantile(own['epi'][eligible],2/3))
        same = rich & (np.array(list(map(len,second)))>=2)
        points.append(pd.DataFrame(dict(donor=d,site=s,x=xy[:,0],y=xy[:,1],pitch=pitch,
                         surface=top,interface=junction,passed=valid,central=rich,matched=same)))
        masks = {'0-1':top<1, '1-2':(top>=1)&(top<2),'2-4':(top>=2)&(top<4),
                 '0-0.75':top<.75,'0-1.25':top<1.25,
                 'superficial':(junction>=0)&(junction<1),'deep':(junction<0)&(junction>=-1)}
        for region,flag in masks.items():
            use = flag & valid
            for gene,v in counts.items():
                y = np.log2(1+v[use].sum()/depth[use].sum()*1e6) if use.sum()>=5 else np.nan
                regions.append([d,s,region,gene,use.sum(),(v[use]>0).sum(),y])
        for design,subset in [('original',rich),('both',same)]:
            idx = np.flatnonzero(subset)
            if len(idx)<15:
                continue
            adjust = [depth[idx],deg[idx],*(v[idx] for v in own.values())]
            spatial = adjust+[top[idx],junction[idx]]
            near = smooth(own['stroma'],first,idx)
            for gene in PANEL:
                y = counts[gene][idx]/depth[idx]*1e6
                base = residual_rho(y,near,adjust)
                loc = residual_rho(y,near,spatial)
                if design=='original':
                    prev = ref[(ref.donor==d)&(ref.site==s)&(ref.rule=='main')&
                               (ref.neighbor=='stroma')&(ref.gene==gene)]
                    assert len(prev)==1 and prev.selected.item()==len(idx)
                    assert np.isclose(prev.adjusted.item(),base,equal_nan=True,atol=1e-8)
                    estimates = {'8B':base,'position':loc,'shift':loc-base}
                else:
                    far = smooth(own['stroma'],second,idx)
                    outer = residual_rho(y,far,spatial)
                    estimates = {'near':loc,'far':outer,'near_minus_far':loc-outer,
                                 'near_given_far':residual_rho(y,near,spatial+[far])}
                for metric,r in estimates.items():
                    assoc.append([d,s,metric,gene,len(idx),(y>0).sum(),r])
    cols = 'donor site metric gene spots detected value'.split()
    t = pd.DataFrame(regions+assoc,columns=cols)
    assert not t.duplicated(cols[:4]).any()
    assert len(t[t.metric=='8B']) == 12*len(PANEL)
    pairs = t.set_index(['metric','gene','donor','site']).value.unstack().reset_index()
    pairs['gap'] = pairs.LS-pairs.NL
    summary = []
    for (metric,gene),frame in pairs.groupby(['metric','gene']):
        a = frame.dropna()
        x = a.gap
        omit = [x.drop(i).median() for i in x.index] if len(a)>1 else [np.nan]
        summary.append([metric,gene,len(a),a.LS.median(),a.NL.median(),x.median(),
                        (x>0).sum(),(x<0).sum(),min(omit),max(omit)])
    emit(t,out/'sections.tsv')
    emit(pairs,out/'pairs.tsv')
    emit(pd.concat(points),out/'geometry.tsv')
    emit(pd.DataFrame(summary,columns='metric gene pairs LS NL gap higher lower omit_min omit_max'.split()),
         out/'summary.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
