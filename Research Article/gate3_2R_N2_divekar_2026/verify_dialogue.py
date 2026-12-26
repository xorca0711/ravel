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

# Arithmetic checks on the host-gene analysis, independently using the table of individual pairs.
p=r/'dv26_host_v1'
links=list(rows(p/'pairs.tsv'))
assert len({x['gene'] for x in links})==len(links)
for a in rows(p/'host.tsv'):
 k=a['group']
 v=[x for x in links if a['set']=='all' or (a['set']=='close' and float(x['distance'])<=1) or (a['set']=='both_up' and x['both_up']=='True') or (a['set']=='outside_panel' and x['label']=='False')]
 assert abs(S.mean(float(x['host_'+k+'_d2'])-float(x['ctrl_host_'+k+'_d2']) for x in v)-float(a['difference']))<1e-7
print('verified eight contrasts across',len(links),'unique focal genes')
for x in rows(p/'element.tsv'):
 for target,numerator,denominator in [('drug_effect','drug','control'),('ko_effect','ko_drug','drug')]:
  sums=[float(x[k+'1'])+float(x[k+'2']) for k in (numerator,denominator)]
  assert abs(math.log2((sums[0]+2)/(sums[1]+2))-float(x[target]))<1e-6
print('verified both ATAC contrasts across all focal copies')
p=r/'dv26_cells_v1'
quality={x['sample']:int(x['retained']) for x in rows(p/'qc.tsv')}
cell=list(rows(p/'source.tsv'))
for sample,n in quality.items():
 for target in ('WTAP','FLG','KRT1','S100A9','SERPINB3'):
  sums=[]
  for cutoff in ('2','3'):
   a=[x for x in cell if x['gene']==target and x['sample']==sample and x['cutoff']==cutoff]
   assert sum(int(x['n']) for x in a)==n
   sums.append(sum(int(x['count']) for x in a))
  assert sums[0]==sums[1]
for x in rows(p/'summary.tsv'):
 a=[k for k in cell if int(k['n'])>=20 and all(x[f]==k[f] for f in ('cutoff','compartment','gene'))]
 assert len(a)==int(x['samples'])
 z=S.median(1e6*int(k['count'])/int(k['library']) for k in a)
 assert math.isclose(z,float(x['median_cpm']),rel_tol=1e-7)
print('verified patient totals and stratum medians for two marker rules')

# Independently extract a retained interval from one complete line at both stages.
p=r/'dv26_pbat_v1'
interval=next(t for t in rows(p/'methylation.tsv') if t['clean']=='True' and t['family']=='LTR5_Hs' and int(t['HNES1_n1'])>=3)
c=interval['chrom'][3:]
lo=int(interval['lo']);hi=int(interval['hi'])
import re,struct
# Only CpGs supplied by the actual PBAT table are considered. Canonicalize either DNA strand.
with (d/'hg38.2bit').open('rb') as fp:
 index={}
 n=struct.unpack('<4I',fp.read(16))[2]
 for _ in range(n):
  chrom=fp.read(fp.read(1)[0]).decode();index[chrom]=int.from_bytes(fp.read(4),'little')
 fp.seek(index['chr'+c]+4)
 for _ in range(2):
  fp.seek(int.from_bytes(fp.read(4),'little')*8,1)
 fp.seek(4+lo//4,1)
 bits=fp.read(2+(hi-lo)//4)
 sequence=''.join('TCAG'[(v>>i)&3] for v in bits for i in (6,4,2,0))[lo%4:lo%4+hi-lo]
sites={lo+u.start()+1 for u in re.finditer('CG',sequence)}
a={0:C.defaultdict(list),10:C.defaultdict(list)}
for sm in rows(p/'samples.tsv'):
 if sm['line']!='HNES1': continue
 count=C.defaultdict(lambda:[0,0])
 file,=d.glob(sm['sample']+'*.cov.gz')
 with gzip.open(file,'rb') as h:
  key=c.encode()+b'\t'
  for line in h:
   if not line.startswith(key):continue
   _,site,_,_,meth,unmeth=line.split()
   pos=int(site)
   if pos not in sites:pos-=1
   if pos in sites:
    count[pos][0]+=int(meth)
    count[pos][1]+=int(meth)+int(unmeth)
 for k,(m,t0) in count.items():a[int(sm['day'])][k].append(m/t0)
valid=[k for k in sites if min(len(z[k]) for z in a.values())>=2]
assert len(valid)==int(interval['HNES1_n1'])
for stage in (0,10):
 expected=S.mean(S.mean(a[stage][k]) for k in valid)
 assert abs(expected-float(interval[f'HNES1_{stage}_m1']))<1e-7
print('verified raw HNES1 both stages',interval['chrom'],lo,len(valid))
p=r/'dv26_joint_v1'
q=list(rows(p/'joint.tsv'))
for a in rows(p/'stages.tsv'):
 line=a['line'];dep=a['depth']
 items=[k for k in q if k['family']==a['family'] and int(k[line+'_n'+dep])>=int(a['minsites'])]
 assert len(items)==int(a['n'])
 g=[100*(float(u[line+'_10_m'+dep])-float(u[line+'_0_m'+dep])) for u in items]
 def access(u,z):
  return math.log2(1+S.mean(float(u[line+'_'+z+'_R'+str(i)]) for i in (1,2)))
 diff=[access(x,'10')-access(x,'0') for x in items]
 assert abs(S.mean(diff)-float(a['access']))<1e-6 and abs(S.mean(g)-float(a['change']))<1e-6
 assert sum(int(a[h]) for h in ('gain_lower','gain_other','other_lower','other_other'))==len(items)
print('verified common-site stage means and quadrant totals')
