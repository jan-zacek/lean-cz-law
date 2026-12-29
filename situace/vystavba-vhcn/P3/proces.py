"""P3: stavový graf řízení, 94 stavů a všech 175 průchodů. python -X utf8 proces.py <výstupní složka>
Větev A je zákon č. 218/2026 Sb., větev S zrychlené řízení podle stavebního zákona, větev D drobná stavba bez povolení."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'P2'))
from model import D,wd,month,ONE,okna,vady,eu,vhcn,rychle,osvedceni,prezkum,drobna,evidence
from collections import deque,Counter
import csv,json
P=Path(sys.argv[1]);P.mkdir(parents=True,exist_ok=True)
day=D('2027-01-04')
def date(n):return day+n*ONE
def write(name,head,rows):
 with (P/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split());w.writerows(rows)
# State = ordered stage, immutable input values. All dates in ISO.
def step(s):
 stage,*v=s
 def edge(t,desc,ref,node,*args):return str(t),desc,ref,(node,*args)
 if stage=='START':
  for case in ('A','S','D'):
   yield edge(day-ONE,'Zařazení do větve '+case,'§ 171 SZ, příloha 1, § 212 SZ, § 10 VHCN','TRASA',case)
 elif stage=='TRASA':
  r,=v
  if r=='D':
   if drobna(240000,False,True,False)=='DROBNA_37':
    yield edge(day,'Drobná síť 240 m, souhlasy doloženy. Evidence '+evidence(240000,False),'§ 8 a 12 VHCN','BEZ_POVOLENI',r)
  else:
   for missing in (False,True):
    yield edge(day,'Podáno a přijato, minimum GIA '+('chybí' if missing else 'doloženo'),'GIA 7/4–5','PODANO',r,missing)
 elif stage=='PODANO':
  r,missing=v
  limit=wd(day,15)
  if eu(str(day),str(limit),not missing,True,False)=='LZE_POSOUDIT':
   yield edge(limit,'Úřad využil možnost zamítnutí','GIA 7/4','ZAMITNUTO',r)
  yield edge(limit,'Konec 15. pracovního dne bez zamítnutí','GIA 7/4','KONTROLA',r)
 elif stage=='KONTROLA':
  r,=v
  limit=wd(day,20)
  if r=='A':
   if vady(str(day),str(limit),'NE')=='OD_POCATKU':
    yield edge(limit,'Bez výzvy do konce dne, bezvadnost od podání','§ 9/2 VHCN','BEH',r,str(day),str(limit))
   yield edge(limit,'Výzva vypravena v poslední den','§ 9/1 VHCN','VYZVA',r,str(limit))
  else:
   yield edge(limit,'Úplná žádost, řízení pokračuje','§ 196/1 SZ','BEH',r,str(day),str(limit))
   yield edge(limit,'Pro vady doloženo přerušení a výzva','§ 196/4 SZ','VYZVA',r,str(limit))
 elif stage=='VYZVA':
  r,x=v
  for delay in (0,3):
   delivery=D(x)+delay*ONE
   yield edge(delivery,'Výzva doručena','§ 9/1 VHCN' if r=='A' else 'modelová událost SZ','DORUCENO',r,x,str(delivery))
 elif stage=='DORUCENO':
  r,x,y=v
  if r=='A':
   end=D(vady(str(day),y,x,y))
   yield edge(end,'Náprava nedoložena, předat k posouzení','§ 9/1 VHCN','OVERIT',r)
  else:end=D(y)+10*ONE
  yield edge(end,'Vady odstraněny, potvrzen nový počátek','§ 10 VHCN – předpoklad' if r=='A' else '§ 196/4 SZ','BEH',r,str(end),str(end))
 elif stage=='BEH':
  r,start,last=v
  for ext in ([0,60] if r=='A' else [0,30]):
   end=vhcn(start,ext,'184_3',bool(ext)) if r=='A' else rychle(start,True,True,False,True,True,True,ext,'196_2a',bool(ext))
   yield edge(D(last)+ONE,('Doloženo prodloužení o '+str(ext)+' dní' if ext else 'Bez prodloužení')+', mez '+end,'§ 10 VHCN' if r=='A' else '§ 196 SZ','LHUTA',r,end)
 elif stage=='LHUTA':
  r,end=v
  ref='§ 11/1 VHCN' if r=='A' else '§ 212a/1 SZ'
  yield edge(end,'Rozhodnutí vydáno v poslední den',ref,'ROZHODNUTO',r)
  yield edge(end,'Konec dne bez rozhodnutí, modelová fikce',ref,'FIKCE',r,end)
 elif stage=='FIKCE':
  r,end=v
  issue=osvedceni(r,end)
  yield edge(issue,'Osvědčení vydáno v poslední modelový den','§ 11/2 VHCN' if r=='A' else '§ 212a/2 SZ','OSVEDCENI',r,end,issue)
 elif stage=='OSVEDCENI':
  r,end,i=v
  for delay in (0,45):
   yield edge(D(i)+delay*ONE,'Zveřejnění '+('se simulovaným zpožděním 45 dní' if delay else 'v den vydání'),'stresový test' if delay else 'modelová událost','ZVEREJNENO',r,end,str(D(i)+delay*ONE))
 elif stage=='ZVEREJNENO':
  r,end,z=v
  for n in (1,15,None):
   b=str(D(z)+(n or 15)*ONE)
   x=prezkum(r,end,z,b if n else 'NE',b)
   if n and x=='PO_MEZI_ROZHODNUTI':x='PODNET_PO_MEZI_ROZHODNUTI'
   yield edge(b,('Podnět v den '+str(n) if n else 'Bez podnětu po 15 dnech')+' · '+x,'§ 11/3–5 VHCN' if r=='A' else '§ 212a/3–5 SZ',x,r)
terminal={'BEZ_POVOLENI','ZAMITNUTO','OVERIT','ROZHODNUTO','VCASNY_PODNET','BEZ_PODNETU_NELZE','MOZNO_EX_OFFICIO','PODNET_PO_MEZI_ROZHODNUTI','PO_MEZI_ROZHODNUTI'}
stages=terminal|set('START TRASA PODANO KONTROLA VYZVA DORUCENO BEH LHUTA FIKCE OSVEDCENI ZVEREJNENO'.split())
start=('START',)
paths={start:[]};q=deque([start]);edges=[];dead=[];ids={start:0}
while q:
 s=q.popleft();out=list(step(s))
 if not out and s[0] not in terminal:dead.append(s)
 for t,label,ref,b in out:
  if b not in paths:
   paths[b]=paths[s]+[[t,label,ref,b[0]]];ids[b]=len(ids);q.append(b)
  edges.append([ids[s],s[0],t,label,ref,ids[b],b[0]])
write('prechody','od_ID stav datum udalost pramen do_ID novy_stav',edges)
write('stavy','ID stav parametry kroku',[[ids[s],s[0],json.dumps(s[1:]),len(paths[s])] for s in paths])
unseen=stages-{s[0] for s in paths}
# Replay every path, including traces which merge into the same node.
def replay(node,events):
 if node[0] in terminal:
  yield node,events;return
 for t,label,ref,b in step(node):
  if events and events[-1][0]>t:raise ValueError('chronologie')
  yield from replay(b,events+[[t,label,ref,b[0]]])
runs=list(replay(start,[]))
def check(v,name):
 if not v:raise RuntimeError(name)
check(not dead and not unseen,'dosažitelnost')
for node,tr in runs:
 names=[x[3] for x in tr]
 check(len(tr)>=len(paths[node]),'minimalita')
 check(not ('FIKCE' in names and any(n in names for n in ('ZAMITNUTO','ROZHODNUTO','BEZ_POVOLENI','OVERIT'))),'zákaz souběhu')
 check(node[0]!='PODNET_PO_MEZI_ROZHODNUTI' or node[1]=='A','časový rozdíl')
 check(node[0]!='MOZNO_EX_OFFICIO' or node[1]=='S','režim přezkumu')
check(okna(str(day),str(day))=='2027-01-25 / 2027-02-01 / 2027-02-01','GIA')
check(vady(str(day),'2027-02-04','2027-02-01','2027-02-04')=='2027-03-04','náprava')
check(vhcn(str(day),60,'184_3',True)=='2027-05-04','prodloužení')
check(rychle('2027-02-11',True,True,False,True,True,True)=='2027-03-13','restart')
write('prubehy','cislo vetev vysledek udalosti',[[j,node[1],node[0],json.dumps(tr,ensure_ascii=False)] for j,(node,tr) in enumerate(runs,1)])
witness=paths['PODNET_PO_MEZI_ROZHODNUTI','A']
write('stopa','datum udalost pramen stav',witness)
sweep=[]
for n in range(0,81):
 z=D('2027-03-12')+n*ONE
 a=month(D('2027-03-05'),2);b=z+15*ONE
 sweep.append([n,str(z),str(b),str(a),str(month(z,3)),(a-b).days])
write('publikace','zpozdeni zverejneni posledni_podnet mez_A mez_S_pri_stejnem_zverejneni rezerva_A',sweep)
check(next(x[0] for x in sweep if x[-1]<0)==40,'první kolize')
check(any(x[0]==50 and x[-1]==-11 for x in sweep),'zpoždění')
stats=dict(states=len(paths),edges=len(edges),runs=len(runs),dead=len(dead),unseen=len(unseen),steps=len(witness),outcomes=Counter(n[0] for n,t in runs))
(P/'vysledek_procesu.json').write_text(json.dumps(stats,indent=2),encoding='utf8',newline='\n')
print(stats)
check(sweep[45][1:4]==['2027-04-26','2027-05-11','2027-05-05'],'kontrola dnů')
check(sweep[39][-1]==0 and sweep[40][-1]==-1,'hranice 39/40')
check(witness[-1][0]=='2027-05-11','stopa')
