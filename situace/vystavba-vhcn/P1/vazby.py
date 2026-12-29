"""P1: druhý průchod, dohledá cíle výčtů, rozsahů a názvů. python -X utf8 vazby.py <složka s výstupem graf.py>"""
from pathlib import Path
import csv,collections,re,sys
out=Path(sys.argv[1])
def read(n):return list(csv.reader((out/(n+'.csv')).open(encoding='utf-8-sig',newline=''),delimiter=';'))[1:]
N={r[0]:r[1:] for r in read('uzly')}; E=read('hrany')
dates=collections.defaultdict(set)
for a,d,*_ in N.values(): dates[a].add(d)
active=[e for e in E if N[e[0]][1]==max(i for i in dates[N[e[0]][0]] if i<='2026-12-17') and not N[e[0]][1].startswith('0')]

def save(n,h,data):
 with (out/(n+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(h.split());w.writerows(data)
idx=collections.defaultdict(list)
order=collections.defaultdict(list)
def add(a,d,x,k):idx[a,d,x].append(k)
for k,(a,d,z,p,o,ty,par,t) in N.items():
 if ty in ('Cast','Hlava'):add(a,d,t.upper(),k)
 if ty=='Hlavicka_priloha':
  m=re.match(r'Příloha (?:č\. )?(\d+)\b',t)
  if m:add(a,d,'pr'+m[1],k)
 if z!='Norma' or not p:continue
 if ty=='Paragraf':add(a,d,p,k);order[a,d].append(p)
 if ty=='Odstavec_Dc' and o:add(a,d,p+'/'+o,k)
 if ty=='Pismeno_Lb':
  m=re.match(r'([a-z]+)\)',t)
  if m:add(a,d,p+'/'+o+'/'+m[1],k)
names={'o posuzování vlivů na životní prostředí':'100/2001','o státní památkové péči':'20/1987','občanského zákoníku':'89/2012','zákona o vyvlastnění':'184/2006','zákona o ochraně přírody a krajiny':'114/1992','o státní službě':'234/2014','živnostenský zákon':'455/1991','o uznávání odborné kvalifikace':'18/2004','o vojenském zpravodajství':'289/2005','o jednotném environmentálním stanovisku':'148/2023','o právu na informace o životním prostředí':'123/1998','občanského soudního řádu':'99/1963','vodní zákon':'254/2001','krizový zákon':'240/2000','daňového řádu':'280/2009','obecní zřízení':'128/2000','obchodního zákoníku':'513/1991','trestní řád':'141/1961','o rozhodčím řízení a o výkonu rozhodčích nálezů':'216/1994'}
ordinal='první druh druh třet čtvrt pát šest sedm osm devát desát jedenáct dvanáct třináct'.split()
ordmap={s+'é':s.upper()+'Á' for s in ordinal[1:] if s not in ('třet',)}
ordmap.update({'první':'PRVNÍ','třetí':'TŘETÍ'})
aliases=collections.defaultdict(set)
for e in active:
 m=re.search(r'(\d+/\d{4}) Sb\., (.+)',e[3])
 if m:aliases[m[2].lower().rstrip('.')].add(m[1])
for label,vals in aliases.items():
 if len(vals)==1 and len(label)>8 and label.startswith('o '):names.setdefault(label,next(iter(vals)))
source=collections.defaultdict(list)
for e in active:source[e[0]].append(e)
def ctx(e):
 k=e[0];seq=source[k];i=seq.index(e)
 return seq[:i],seq[i+1:]
def parse(e):
 k,id,kind,label,dest,sec,sub,ver,st,old=e[:10]
 a,d,z,p,o,ty,par,t=N[k];l=label.strip().rstrip('.');lo=l.lower()
 prev,nxt=ctx(e)
 if st not in ('neurčeno','složený odkaz'):return st,old,''
 if kind=='ext_odkaz':
  if a=='218/2026' and lo in ('o státní památkové péči','o posuzování vlivů na životní prostředí'):return 'určen předpis mimo archiv',names[lo],'§ 12 odst. 2 a poznámky 5 a 6'
  if a=='218/2026' and lo=='části šesté hlavy viii':
   h=idx['283/2021','2026-12-01','HLAVA VIII']
   if len(h)==1 and N[N[h[0]][6]][-1]=='ČÁST ŠESTÁ':return 'dohledáno',h[0],'část a hlava'
  if a=='218/2026' and lo=='část první' and dest=='194/2017':return 'historický cíl','194/2017@2026-01-01#8993847','§ 20 bod 1 • rušená část'
  if a=='218/2026' and lo.startswith('část ') and dest in ('403/2020','284/2021','374/2021','202/2023'):return 'rušená část mimo archiv',dest,'§ 20 body 2–5'
  if a=='219/2026' and lo=='položka 114 přílohy':return 'určen předpis mimo archiv','634/2004','položka 114'
  m=re.search(r'(\d+/\d{4}) sb(?:\.|$)',lo)
  if m:return 'určen předpis mimo archiv',m[1],'číslo Sb.'
  if re.fullmatch(r'\d+/\d+(?:/(?:EU|ES|EHS))?',l) and re.search(r'Evropsk|směrnic|nařízení|\(EU\)|\(ES\)',t,re.I):return 'číslo EU bez validace',l,'číslo v evropské citaci'
  if lo in names:return 'kandidát dle názvu',names[lo],'název'
  if nxt and l.startswith('§') and nxt[0][3].lower() in names and re.search(re.escape(label)+r'\s+(?:zákona\s+)?'+re.escape(nxt[0][3]),t):return 'kandidát dle názvu',names[nxt[0][3].lower()],'sousední název'
  return st,old,''
 if k.endswith('#6246333') and l=='§ 88 odst. 2 až 7':return 'část rozsahu chybí','|'.join(idx[a,d,'88/'+str(i)][0] for i in range(2,7)),'chybí odst. 7'
 if k.endswith('#9519901') and l=='§ 116 odst. 1 až 3':return 'kolize číslování','|'.join(b for i in range(1,4) for b in idx[a,d,'116/'+str(i)]),'dva odst. 3'
 if kind!='int_odkaz' or z not in ('Norma','Prilohy'):return st,old,''
 def check(keys,method):
  if keys and all(len(idx[a,d,q])==1 for q in keys):
   return 'dohledáno','|'.join(idx[a,d,q][0] for q in keys),method
  return st,old,''
 m=re.fullmatch(r'příloh(?:y|a|u|ou|e|ze)|přílo(?:ze|hy|ha|hu|hou) (?:č\. )?(\d+)',lo)
 if m and m[1]:return check(['pr'+m[1]],'příloha')
 m=re.fullmatch(r'části (\w+)',lo)
 if m and m[1] in ordmap:return check(['ČÁST '+ordmap[m[1]]],'část')
 m=re.fullmatch(r'§\s*(\d+[a-z]*) až (\d+[a-z]*)',lo)
 if m:
  seq=order[a,d]
  if all(q in seq for q in m.groups()):return check(seq[seq.index(m[1]):seq.index(m[2])+1],'interval paragrafů v pořadí textu')
 m=re.fullmatch(r'(?:§\s*(\d+[a-z]*) )?odst(?:\.|av\w+) (\d+) (až|a) (\d+)',lo)
 if m:
  x,y=int(m[2]),int(m[4]);nums=range(x,y+1) if m[3]=='až' else [x,y]
  return check([(m[1] or p)+'/'+str(b) for b in nums],'odstavce')
 if re.fullmatch(r'\d+[a-z]*|[a-z]+\)',lo) and prev:
  j=len(prev)-1
  while j>=0 and re.fullmatch(r'\d+[a-z]*|[a-z]+\)',prev[j][3]):j-=1
  if j<0 or prev[j][2]!='int_odkaz':return st,old,''
  chain=prev[j:]+[e]
  if not re.search(r'(?:\s*(?:,|a|nebo|anebo|či)\s*)'.join(re.escape(q[3]) for q in chain),t):return st,old,''
  base=prev[j][3].lower()
  q=re.match(r'§\s*(\d+[a-z]*)',base);s=re.search(r'odst(?:\.|av\w+) (\d+)',base)
  if lo.endswith(')') and 'písm' in base:return check([(q[1] if q else p)+'/'+(s[1] if s else ('' if q else o))+'/'+lo[:-1]],'písmeno výčtu')
  if 'písm' in base or 'bod' in base:return st,old,''
  if s:return check([(q[1] if q else p)+'/'+lo],'odstavec výčtu')
  if q:return check([lo],'paragraf výčtu')
 m=re.fullmatch(r'písm(?:\.|en\w*) ([a-z]+)\)',lo)
 if m and not re.search(r'(?:§\s*\d+[a-z]*|odst\.\s*\d+)\s+'+re.escape(label),t):return check([p+'/'+o+'/'+m[1]],'písmeno')
 return st,old,''
res=[[*e[:10],*parse(e)] for e in active]
save('vazby','zdroj id typ popis predpis paragraf odstavec verze stary_stav stary_cil stav cil pravidlo',res)
save('zmeneno','zdroj id typ popis predpis paragraf odstavec verze stary_stav stary_cil stav cil pravidlo',[r for r in res if r[8]!=r[10]])
counts=collections.Counter(r[10] for r in res)
print(counts,collections.Counter(r[12] for r in res if r[12]))
print([(a,collections.Counter(r[10] for r in res if N[r[0]][0]==a)) for a in ['218/2026','219/2026']])

dups=[]
for (a,d,x),keys in idx.items():
 if x.count('/')==1 and d==max(q for q in dates[a] if q<='2026-12-17') and len(keys)>1:
  for k in keys:dups.append([a,d,x,k,N[k][-1]])
save('duplicity','predpis verze paragraf_odstavec id obsah',dups)
outside=collections.Counter(r[4] for r in res if r[10]=='mimo archiv')
save('externi','predpis pocet zdroje url',[(a,n,','.join(sorted({N[r[0]][0] for r in res if r[4]==a and r[10]=='mimo archiv'})),'https://e-sbirka.gov.cz/sb/'+'/'.join(reversed(a.split('/')))) for a,n in outside.most_common()])
save('otevrene','zdroj id typ popis predpis paragraf odstavec verze stary_stav stary_cil stav cil pravidlo',[r for r in res if r[10] not in ('nalezeno','dohledáno','historický cíl','pevná verze','článek GIA')])
save('souhrn','stav pocet',counts.most_common())
tests=[]
def test(title,b):tests.append((title,'OK' if b else 'CHYBA'))
test('Počet vstupních kotev',len(res)==5016)
test('Původní skupina neurčeno',sum(r[8]=='neurčeno' for r in res)==1045)
test('Jedinečné předpisy mimo archiv v původní kategorii',len(outside)==574)
test('Cíle nových vazeb existují',all(x in N for r in res if r[10] in ('dohledáno','historický cíl') for x in r[11].split('|')))
test('218 a 219 bez zbytkové kategorie neurčeno',not any(r[10]=='neurčeno' and r[0].startswith(('218/','219/')) for r in res))
for i,p,o in [('215541837','6','4'),('215541849','8','5')]:
 test('Výčet v zákoně 218 § '+p+' odst. '+o,any(r[1]==i and N[r[11]][3:5]==[p,o] for r in res))
test('Část šestá hlava VIII',sum(r[12]=='část a hlava' for r in res)==2)
test('Časový signál v čl. II',any(r[1]=='215564735' and r[7]=='2027-01-01' for r in res))
test('Duplicity u tří předpisů',len(dups)==6 and {x[2] for x in dups}=={'129/5','116/3','2n/4'})
test('Rozsah § 88 končí před 7',counts['část rozsahu chybí']==1 and not idx['127/2005','2026-12-03','88/7'])
test('§ 116 odst. 3 je nejednoznačný',counts['kolize číslování']==1)
test('Chybějící paragrafy',counts['paragraf nenalezen']==6)
eff=N['215/2026@0000-00-00#1254573411'][-1]
def numbers(s):
 result=set()
 for group in s.split(', '):
  ends=list(map(int,group.split(' až ')));result.update(range(ends[0],ends[-1]+1))
 return result
early=numbers(eff.split('čl. I bodů ')[1].split(', čl. II')[0])
test('Předčasná účinnost zdroje § 264',560 in early and 260 not in early)
test('Předčasné zrušení § 244',527 in early and 596 not in early)
test('Rozdílná účinnost čl. LXIV', 'čl. LXIV bodů 19 a 25 a čl. LXXX' in eff)
for p,dec,jan in [('244',False,False),('111a',False,True),('30a',True,False)]:
 test('Dostupnost § '+p,[bool(idx['283/2021',d,p]) for d in ['2026-12-01','2027-01-01']]==[dec,jan])
test('Lednové znění § 301 bez odkazu na § 244',not any(v[3]=='301' and '§ 244' in v[-1] for k,v in N.items() if k.startswith('283/2021@2027')))
save('testy_revize','test stav',tests)
print('Testy',len(tests),[i for i in tests if i[1]!='OK'])
print('Pohyb',collections.Counter(r[10] for r in res if r[8]=='neurčeno'))
if any(s!='OK' for _,s in tests):raise SystemExit(1)
# Souhrn podle předpisů pro přehled P1
CHYBI={'paragraf nenalezen','odstavec nenalezen','část rozsahu chybí','poznámka nenalezena'}
MIMO={'mimo archiv','určen předpis mimo archiv','rušená část mimo archiv'}
S=collections.defaultdict(collections.Counter)
for r in read('vazby'):
 S[r[0].split('@')[0]].update(['odkazu',r[10]])
save('predpisy','predpis odkazu chybi neurceno mimo',[[k,v['odkazu'],sum(v[x] for x in CHYBI),v['neurčeno'],sum(v[x] for x in MIMO)] for k,v in sorted(S.items(),key=lambda q:(q[0][-4:],q[0]))])
