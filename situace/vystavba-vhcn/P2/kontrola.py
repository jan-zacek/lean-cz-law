"""P2: 87 scénářů s očekávaným výsledkem a úplná mřížka kombinací. python -X utf8 kontrola.py <výstupní složka>"""
import csv,json,sys
from model import *
from itertools import product
from collections import Counter
import inspect
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
def save(n,h,rows):
 with (out/n).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(h);w.writerows(rows)
def require(cond,case):
 if not cond: raise AssertionError(case)
def run_audit():
 result=run(BASE/'scenare.json')
 require(all(x[-1]=='OK' for x in result),'regrese')
 require(set(x[2] for x in result)==set(rules),'neotestovaná funkce')
 require(len(set(x[0] for x in result))==len(result),'ID')
 save('vysledky.csv',['ID','Situace','Pravidlo','Zdroj','Vstupy','Očekávání','Výsledek','Stav'],result)
 save('pravidla.csv',['Funkce','Parametry','Pramen','Testů'],[(n,str(inspect.signature(f)),next(x[3] for x in result if x[2]==n),sum(x[2]==n for x in result)) for n,f in rules.items()])
 rows=[]
 tri=(True,False,None)
 for mm,pr,own,exc,choice,permit,fast in product((80000,100000,100001,240000,None),*([tri]*6)):
  d=drobna(mm,pr,own,exc)
  ev=evidence(mm,choice)
  gate=soubeh(d,permit,fast,False)
  if d=='DROBNA_37':
   require(gate.startswith('VYRADIT'),'drobná stavba')
  if gate=='POROVNAT_A_S':
   require(permit is True and fast is True and d not in ('DROBNA_37','OVERIT'),'předčasná fikce')
  if mm is None:require(ev=='OVERIT_DELKU','neznámá délka')
  if ev=='VYJIMKA':require(choice is True and mm<=100000,'nedoložená výjimka')
  if exc is True:require(d!='DROBNA_37','výluka')
  rows.append([mm,pr,own,exc,choice,permit,fast,d,ev,gate])
 save('kombinace.csv',['mm','přípojka','vlastní či souhlas','výluka','volba','povolení ověřeno','rychlá větev','bod 37','evidence','filtr'],rows)
 rc=Counter()
 for args in product(tri,repeat=6):
  v=rychle('2027-01-04',*args)
  require((v=='2027-02-03')==(args==(True,True,False,True,True,True)),'§ 212')
  rc[v]+=1
 for d,v in [('2027-03-25','2027-03-30'),('2026-12-23','2026-12-28'),('2027-12-23','2027-12-27')]:
  require(wd(D(d),1)==D(v),'svátky')
 # Kontrola úplných sekvencí v rámci předem zvolené větve.
 for mode in ('nominal','pracovni'):
  require(vady('2027-01-04','2027-02-01','NE')=='OD_POCATKU','zpětný účinek')
  a=vhcn('2027-01-04',0,'',False,mode)
  s=rychle('2027-01-04',True,True,False,True,True,True,mode=mode)
  require((fikce(a,'2027-02-04','NE'),fikce(s,'2027-02-04','NE'))==('BEZI','KANDIDAT'),'rozdílné lhůty')
  require(osvedceni('A',a)=='2027-03-12' and osvedceni('S',s)=='2027-02-18','osvědčení')
  require(prezkum('A',a,'2027-03-10','NE','2027-03-15',mode)=='BEZ_PODNETU_NELZE','A')
  require(prezkum('S',s,'2027-02-10','NE','2027-03-15',mode)=='MOZNO_EX_OFFICIO','S')
 (out/'vysledek.json').write_text(json.dumps(dict(scenaru=len(result),kombinaci_stavby=len(rows),kombinaci_rizeni=sum(rc.values())),indent=1)+'\n',encoding='utf8',newline='\n')
 print(len(result),len(rows),sum(rc.values()),rc)

run_audit()
