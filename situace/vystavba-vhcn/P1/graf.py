"""P1: graf odkazů deseti předpisů k 17. 12. 2026 a 1. 1. 2027. python -X utf8 graf.py <výstupní složka>
Vstupem jsou úřední texty vyjmenované v korpus.txt, uložené v zakony/*/P0/zdroje. Otisky hlídá manifest. Závěrečné testy drží známé vlastnosti těchto dat."""
from pathlib import Path
import re,csv,json,sys,hashlib,collections
from html.parser import HTMLParser
zakony=Path(__file__).resolve().parents[3]/'zakony'
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
vstupy=[]
korpus=set((Path(__file__).resolve().parent/'korpus.txt').read_text(encoding='utf8').split())
for m in zakony.glob('*/P0/manifest.csv'):
 for r in csv.DictReader(m.read_text(encoding='utf-8-sig').splitlines(),delimiter=';'):
  if r['soubor'] in korpus:
   n,y=r['predpis'].split()[0].split('/');d='0000-00-00' if r['zneni']=='vyhlášené' else r['zneni']
   vstupy.append((y,n,d,m.parent/'zdroje'/r['soubor'],r['sha256']))
def save(name,heads,rows):
 with (out/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(heads.split());w.writerows(rows)
class Links(HTMLParser):
 def __init__(self):
  super().__init__();self.a=[];self.t='';self.active=None
 def handle_starttag(self,k,attrs):
  if k=='a':self.active=(dict(attrs),len(self.t))
 def handle_data(self,t):self.t+=t
 def handle_endtag(self,k):
  if k=='a' and self.active:
   a,i=self.active;self.a.append((a,i,len(self.t),self.t[i:].strip()));self.active=None
def match(p,t):
 m=re.match(p,t,re.I);return m[1] if m else ''
def law(t):
 m=re.search(r'\b(\d+/\d{4})\s*Sb\.',t)
 if m:return m[1]
 for k,v in [('stavebního zákona','283/2021'),('o elektronických komunikacích','127/2005'),('správního řádu','500/2004'),('o urychlení výstavby strategicky významné infrastruktury','416/2009'),('o zeměměřictví','200/1994')]:
  if t.lower().strip()==k:return v
 return ''
N={};idx=collections.defaultdict(list);parts=collections.defaultdict(list);dates=collections.defaultdict(list)
raw=[]; gaps=[]; zero='0000-00-00';now='2026-12-17';future='2027-01-01'
assert len(vstupy)==len(korpus),'chybí vstup z korpus.txt'
for y,n,d,f,otisk in sorted(vstupy):
 act=n+'/'+y
 assert hashlib.sha256(f.read_bytes()).hexdigest()==otisk,f
 dates[act].append(d);stack=[]
 for line in f.read_text(encoding='utf8').splitlines():
  x=json.loads(line);t=x['text'];typ=x['typ'];h=x['hloubka'];key=f"{act}@{d}#{x['fragmentId']}"
  while stack and stack[-1][0]>=h:stack.pop()
  parent=stack[-1][1] if stack else ''
  zone,p,o=stack[-1][2:] if stack else ('','','')
  if typ.startswith('Virtual_'):zone=typ[8:]
  if typ=='Block_Citace':zone='Citace';p=o=''
  if typ=='Paragraf' and zone in ('Norma','Novela'):
   p=match(r'^§\s*(\d+[a-z]*)$',t);o=''
   if p:idx[act,d,p,''].append(key)
  if typ=='Odstavec_Dc' and p:
   o=match(r'^\((\d+)\)',t)
   if o:idx[act,d,p,o].append(key)
  if typ=='Hlavicka_priloha' and t.startswith('Příloha č. 1 k zákonu'):idx[act,d,'příloha 1',''].append(key)
  if typ=='PPC':
   num=match(r'^(\d+[a-z]*)\)',t)
   if num:idx[act,d,'ppc',num].append(key)
  stack.append((h,key,zone,p,o))
  assert key not in N
  N[key]=(act,d,zone,p,o,typ,parent,t)
  if p and t:
   parts[act,d,p,''].append(t)
   if o:parts[act,d,p,o].append(t)
  parser=Links();parser.feed(x['xhtml'] or '');parser.close()
  for m in re.finditer(r'§\s*\d+[a-z]*',parser.t):
   if typ!='Paragraf' and not any(i<=m.start()<j for a,i,j,l in parser.a):gaps.append((key,m[0],parser.t[max(0,m.start()-30):m.end()+45]))
  for n,(a,i,j,label) in enumerate(parser.a):
   after=parser.t[j:];before=parser.t[:i]
   nxt=parser.a[n+1] if n+1<len(parser.a) else None
   adj=nxt[3] if nxt and re.fullmatch(r'\s*(?:zákona\s*)?',parser.t[j:nxt[1]]) else ''
   raw.append((key,a,label,before,after,adj))
save('uzly','id predpis verze oblast paragraf odstavec typ rodic text',((k,*v) for k,v in N.items()))
save('bez_kotvy','id zminka kontext',gaps)
gia=next(zakony.glob('eu-2024-1309-*/P0/zdroje/CELEX_02*txt')).read_text(encoding='utf8')
articles=re.findall(r'(?m)^Článek (\d+) *$',gia)[:19]
assert articles==list(map(str,range(1,20)))
edges=[];temporal=[]
def resolve(act,d,kind,p,o,ver,cut):
 if not act:return 'neurčeno',''
 if act not in dates:return 'mimo archiv',''
 if ver:
  if ver not in dates[act]:return 'chybí požadovaná verze',''
  v=ver
 elif kind=='int_odkaz':v=d
 elif d==zero:return 'vyhlášení bez datace cíle',''
 else:
  v=max((z for z in dates[act] if zero<z<=cut),default='')
  if not v:return 'bez řezu k datu',''
 if not p:return 'předpis',act+'@'+v
 ids=idx.get((act,v,p,o),[])
 if len(ids)>1:return 'více cílů',''
 if ids:return ('pevná verze' if ver else 'nalezeno'),ids[0]
 if p=='ppc':return 'poznámka nenalezena',''
 if o and idx.get((act,v,p,'')):return 'odstavec nenalezen',''
 return 'paragraf nenalezen',''
for key,a,l,b,r,adj in raw:
 act,d,zone,p,o,typ,_,t=N[key];kind=a.get('class','');v=a.get('data-version','')
 if re.fullmatch(r'\d{8}',v):v=v[:4]+'-'+v[4:6]+'-'+v[6:]
 dest=sec=sub='';state=''
 if kind=='linkeurule':
  dest=a.get('data-id_celex','')
  m=re.search(r'čl\.\s*(\d+)(?:\s+odst\.\s*\d+)?\s*$',b)
  if dest=='32024R1309' and m and m[1] in articles:sec='čl.'+m[1];state='článek GIA'
  else:state='CELEX'
 elif kind in ('int_odkaz','ext_odkaz'):
  internal=kind=='int_odkaz'
  dest=act if internal else law(l) or law(adj)
  sec=match(r'^§\s*(\d+[a-z]*)\b',l)
  sub=match(r'^(?:§\s*\d+[a-z]*\s+)?odst(?:\.|avc\w*|avec)\s*(\d+)\b',l)
  if l=='přílohy 1' and dest=='283/2021':sec='příloha 1'
  if internal and not sec and sub and zone=='Norma':
   prev=re.search(r'§\s*(\d+[a-z]*)\s+odst\.\s*\d+(?: věta poslední)?\s+(?:a|nebo|až)\s*$',b)
   sec=prev[1] if prev else p
  if internal and sec and re.match(r'\s+vět druhé a třetí zákona o jednotném environmentálním stanovisku',r):state='kontext jiného zákona';dest=''
  if internal and re.fullmatch(r'\d+[a-z]*\)',l):sec='ppc';sub=l[:-1]
  if internal and zone in ('Novela','Citace') and sec!='ppc':state='novelizační kontext'
  elif not sec and (internal or not law(l)):state='neurčeno'
  elif re.search(r'\d+\s*(?:až|,| a |nebo)\s*\d+',l):state='složený odkaz'
 else:state='jiná kotva'
 if v and d!=zero and kind=="ext_odkaz" and v>=d and re.match(r',?\s*ve znění účinném přede dnem nabytí účinnosti tohoto zákona',r):
  temporal.append((key,a.get('data-odkaz-id'),l,v,d,r[:86]))
 def check(cut):
  if state:return state,(dest+' '+sec).strip() if kind=='linkeurule' else ''
  return resolve(dest,d,kind,sec,sub,v,cut)
 s1,k1=check(now);s2,k2=check(future)
 if d>now:s1,k1='budoucí zdroj',''
 edges.append((key,a.get('data-odkaz-id',''),kind,l,dest,sec,sub,v,s1,k1,s2,k2))
head='zdroj id_odkazu typ popis predpis paragraf odstavec pevna_verze stav_1712 cil_1712 stav_0101 cil_0101'
save('hrany',head,edges)
changes=[]
for act,ds in dates.items():
 for d1,d2 in zip(sorted(ds),sorted(ds)[1:]):
  for p,o in sorted(set((p,o) for a,d,p,o in parts if a==act and d in (d1,d2))):
   a,b=['\n'.join(parts.get((act,d,p,o),[])) for d in (d1,d2)]
   if a!=b:changes.append((act,d1,d2,p,o,'přidáno' if not a else 'chybí v novějším' if not b else 'změna textu',a,b))
save('zmeny','predpis drive pozdeji paragraf odstavec vysledek puvodni nove',changes)
def active(k,date):
 a,d,*_=N[k];return d!=zero and d==max((j for j in dates[a] if j<=date),default='')
save('kontrola',head,[e for e in edges if any(active(e[0],cut) and ('nenalez' in e[i] or 'verze' in e[i] and 'chybí' in e[i] or e[i]=='bez řezu k datu') for cut,i in [(now,8),(future,10)])])
save('dopady',head,[e for e in edges if active(e[0],now) and active(e[0],future) and e[5] and e[9]!=e[11] and (e[8]!=e[10] or any(c[0]==e[4] and c[2]==future and c[3:5]==e[5:7] for c in changes))])
print(len(N),len(raw),len(gaps),len(changes))
print(collections.Counter(e[8] for e in edges if active(e[0],now)))
print(collections.Counter(e[2] for e in edges))

save('casove_signaly','zdroj odkaz popis data_verze zdroj_od kontext',temporal)
# Compare same source provision and same textual citation across dated snapshots.
def sig(e):
 a,d,z,p,o,ty,_,t=N[e[0]]
 return (a,p,o,t,e[3],e[4],e[5],e[6])
old={sig(e):e for e in edges if active(e[0],now) and e[5]}
delta=[]
for e in edges:
 if not active(e[0],future) or sig(e) not in old:continue
 prev=old[sig(e)]
 if prev[8]!=e[10]:
  delta.append((prev[0],e[0],e[3],prev[8],e[10],prev[9],e[11]))
save('zmena_dostupnosti','drive_id pozdeji_id odkaz prosinec leden cil_12 cil_01',delta)
tests=[]
def test(title,result):
 tests.append((title,'OK' if result else 'CHYBA'))
test('Počet fragmentů',len(N)==28112)
test('Počet kotev e-Sbírky',len(edges)==13942)
test('Referenční integrita rodičů',all(not v[6] or v[6] in N for v in N.values()))
test('Platné cíle fragmentů',all(e[i] in N for e in edges for i in [9,11] if '#' in e[i]))
test('Historický § 2a',any(e[9].startswith('194/2017@2026-01-01#') and e[5]=='2a' and N[e[0]][3:5]==('19','5') for e in edges))
test('Časový signál čl. II bod 6',any(x[1]=='215564735' for x in temporal))
test('Nový § 212a',not idx.get(('283/2021','2026-12-01','212a','')) and all(idx.get(('283/2021',future,'212a',str(i))) for i in range(1,8)))
test('Dvě změny v § 184',all(any(c[0]=='283/2021' and c[2]==future and c[3:5]==('184',i) for c in changes) for i in ('3','4')))
test('Vznik cíle § 111a',any(x[2]=='§ 111a' and x[3:5]==('paragraf nenalezen','nalezeno') for x in delta))
test('Ztráta cíle § 30a',any(x[2]=='§ 30a' and x[3:5]==('nalezeno','paragraf nenalezen') for x in delta))
test('Chybějící § 42',any(e[0].endswith('#6249253') and e[8]=='paragraf nenalezen' for e in edges))
test('Kontrolní případ složené citace § 60',any(e[0].endswith('#6111213') and e[5:7]==('60','2') and e[8]=='nalezeno' for e in edges))
save('testy','test stav',tests)
print(temporal,delta[:8], [x for x in tests if x[1]!='OK'])
print(collections.Counter(e[8] for e in edges if e[0].startswith('218/2026@2026')))
if any(t[1]!='OK' for t in tests):raise SystemExit(1)
