import csv, gzip, collections as C, math, statistics as S
from pathlib import Path as P
r=P('analysis/research/runs')
d=P('raw_data/dv26')
def rows(p):
 with p.open(encoding='utf8') as f: yield from csv.DictReader(f,delimiter='\t')
p=r/'dv26_screen_v1'
s=r/'n2_divekar_2026_supplement_v2'
l=C.defaultdict(list)
for x in rows(s/'screen.tsv'):
 g=x['gene']
 if not g.startswith('Lib') and len(g)<11 and x['crisproff_log2fc'] and x['crispri_log2fc']:
  l[g].append((x['table'],float(x['crisproff_log2fc'])>float(x['crispri_log2fc'])))
m=C.Counter(x['gene'] for x in rows(s/'apex.tsv') if x['table'] in ('S3','S4'))
pairs={g:all(b for _,b in t) for g,t in l.items() if [a for a,_ in t]==['S1','S2']}
for x in rows(p/'groups.tsv'):
 y=[b for g,b in pairs.items() if m[g]==int(x['early'])]
 assert (len(y),sum(y))==(int(x['n']),int(x['both']))
print('verified screen totals',len(pairs))
q=list(rows(p/'adjustment.tsv'))
print('standardized',*[round(sum(float(y['weighted'+i]) for y in q),5) for i in '12'])
p=r/'dv26_acute_v1'
with gzip.open(d/'GSE243634_counts.csv.gz','rt') as f:
 h=csv.reader(f,delimiter='\t');names=next(h)[1:]
 raw={t[0]:list(map(float,t[1:])) for t in h}
v=[[] for _ in names]
for a in raw.values():
 if min(a)>0:
  den=S.geometric_mean(a)
  for b,j in zip(v,a):b.append(j/den)
sz=list(map(S.median,v));k=S.geometric_mean(sz)
t=C.defaultdict(list)
for row in rows(p/'counts.tsv'):
 j=names.index(row['sample'])
 val=math.log2(1+raw[row['id']][j]*k/sz[j])
 assert abs(val-float(row['logexpr']))<1e-7
 t[row['donor'],row['gene'],row['arm']].append(val)
for x in rows(p/'acute.tsv'):
 a=x['donor'],x['gene']
 assert abs(S.mean(t[a+(x['arm'],)])-S.mean(t[a+('Ctrl',)])-float(x['change']))<1e-7
print('verified 80 expression values and 30 donor contrasts')

# Recompute selected contrasts using a different parsing and aggregation path.
p=r/'dv26_recovery_v1'
with gzip.open(d/'GSE130588_series_matrix.txt.gz','rt',errors='replace') as f:
 data=csv.reader(f,delimiter='\t');m={}
 for a in data:
  if not a:continue
  if a[0]=='!Sample_characteristics_ch1':m[a[1].split(':')[0]]=[k.split(': ')[-1] for k in a[1:]]
  if a[0]=='ID_REF':break
 want={a['probe']:a['gene'] for a in rows(p/'estimates.tsv') if a['probe']!='summary'}
 x={a[0]:list(map(float,a[1:])) for a in data if a and a[0] in want}
for b in rows(p/'between.tsv'):
 genes=[k for k in want if want[k]==b['gene']]
 probes=[k for k in genes if not k.endswith(('_x_at','_s_at','_a_at'))] or genes
 for arm,col in [('Dupilumab','treated'),('Placebo','control')]:
  vals=C.defaultdict(dict)
  for j,u in enumerate(m['subject id']):
   if m['treatment'][j]==arm:
    vals[u][m['time'][j],m['tissue'][j]]=S.median(x[k][j] for k in probes)
  keep=[v for v in vals.values() if all((w,t) in v for w in ('Week0','Week16') for t in ('LS','NL'))]
  means=lambda w,t:S.mean(v[w,t] for v in keep)
  assert abs(float(b[col])-(means('Week16','LS')-means('Week0','LS')-means('Week16','NL')+means('Week0','NL')))<1e-7
print('verified 10 patient-level arm changes from the source matrix')
p=r/'dv26_repeat_v1'
import gzip
sf={a['sample']:float(a['factor']) for a in rows(p/'samples.tsv')}
with gzip.open(d/'GSE274217_repLocus.csv.gz','rt') as f:
 it=csv.reader(f);h=next(it);z=C.defaultdict(dict)
 for a in it:
  name=a[0].split('|')[3].split(':')[0]
  if name not in ('LTR5_Hs','HERVK-int'):continue
  for k in ('num1','num15'):
   def y(t):
    names=[f'EPSC_{k}_P{t}_{i}' for i in [1,2]]
    return S.mean(float(a[h.index(j)])/sf[j] for j in names)
   z[name,k][a[0]]=y(2)-y(0)
for a in rows(p/'concentration.tsv'):
 f,k=a['family'],a['group']
 if (f,k) not in z or a['stage']!='2':continue
 t=z[f,k]; j=max(t,key=lambda i:abs(t[i]))
 top=sorted(t,key=t.get,reverse=True)[:math.ceil(len(t)*.1)]
 opp=z[f,'num1' if k=='num15' else 'num15']
 assert sum(opp[i]>0 for i in top)==int(a['other_up'])
 assert abs(sum(t.values())-t[j]-float(a['omitted']))<.01
 assert int(a['up'])==sum(v>0 for v in t.values())
print('verified repeat direction counts, top-set transfer and largest-locus omissions')
