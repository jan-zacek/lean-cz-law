"""P3: citlivost průchodů na prodloužení, prodlevu zveřejnění a kalendář. python -X utf8 pruchody.py <složka s výstupem proces.py>"""
from pathlib import Path
from collections import Counter,deque
from itertools import product
import csv,json,gzip
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'P2'))
from model import D,wd,work,cut,month,ONE,prezkum,osvedceni,eu,vady,rychle,vhcn,fikce
P=Path(sys.argv[1])
def check(x):
 if not x:raise RuntimeError('Výsledek se změnil')
def save(file,header,rows):
 with (P/file).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(header.split());w.writerows(rows)
with (P/'prubehy.csv').open(encoding='utf-8-sig',newline='') as f:old=list(csv.DictReader(f,delimiter=';'))
# Zachovej různé historie do stavu BEH a projdi všechna pokračování.
starts={};early=[]
for row in old:
 t=json.loads(row['udalosti']);r=row['vetev']
 if not any(a[-1]=='BEH' for a in t):
  early.append((r,t));continue
 k=next(i for i,e in enumerate(t) if e[-1]=='BEH')
 start=t[k][0] if t[k-1][-1]=='DORUCENO' else '2027-01-04'
 starts[r,json.dumps(t[:k+1])]=(r,t[:k+1],start)
check(len(starts)==12 and len(early)==7)
modes=('nominal','pracovni')
outcomes=Counter(); examples={};shortest={};counts=Counter()
def emit(r,events,mode,values,result):
 check(all(a[0]<=b[0] for a,b in zip(events,events[1:])))
 check(not ('FIKCE' in [x[-1] for x in events] and result=='ROZHODNUTO'))
 outcomes[result]+=1;counts[r,mode,result]+=1
 key=r+'_'+result
 record=dict(branch=r,mode=mode,params=list(map(str,values)),events=events,result=result)
 if key not in shortest or len(events)<len(shortest[key]['events']):shortest[key]=record
 writer.writerow([r,mode,result,*values,len(events)])
def event(t,label,stage):return [str(t),label,'citlivost',stage]
with gzip.open(P/'prubehy.csv.gz','wt',encoding='utf-8-sig',newline='') as f:
 writer=csv.writer(f,delimiter=';')
 writer.writerow('vetev rezim vysledek historie prodlouzeni mez vydani prodleva zverejneni podnet konec_podnetu konec_rozhodnuti kroku'.split())
 for j,(r,t) in enumerate(early):emit(r,t,'spolecne',[f'E{j}']+['']*8,t[-1][-1])
 for j,(r,t,start) in enumerate(starts.values()):
  for mode,ext in product(modes,(0,30,60)):
   end=vhcn(start,ext,'184_3',bool(ext),mode) if r=='A' else rychle(start,True,True,False,True,True,True,ext,'196_2b' if ext==60 else '196_2a',bool(ext),mode)
   m=D(end); base=t+[event(D(t[-1][0])+ONE,f'Prodloužení {ext} dní','LHUTA')]
   for offset in (-1,0):
    decision=m+offset*ONE
    check(fikce(end,end,str(decision))=='ROZHODNUTO')
    emit(r,base+[event(decision,'Rozhodnuto','ROZHODNUTO')],mode,[j,ext,end]+['']*6,'ROZHODNUTO' if offset==0 else 'ROZHODNUTO_DRIVE')
   check(fikce(end,end,'NE')=='KANDIDAT')
   for issue in (m+ONE,cut(D(osvedceni(r,end)),mode)):
    head=base+[event(m,'Bez rozhodnutí','FIKCE'),event(issue,'Vydání','OSVEDCENI')]
    for delay in range(81):
     z=issue+delay*ONE
     last=cut(z+15*ONE,mode);bound=cut(month(m,2) if r=='A' else month(z,3),mode)
     for b in (z+ONE,last,last+ONE,None):
      now=b or last
      signal=prezkum(r,end,str(z),str(b) if b else 'NE',str(now),mode)
      if b is None:res='BEZ_PODNETU_PO_MEZI' if now>bound else ('BEZ_PODNETU_NELZE' if r=='A' else 'MOZNO_EX_OFFICIO')
      elif b>last:res='POZDNI_PODNET'
      elif b>bound:res='VCASNY_PO_MEZI'
      elif b==bound:res='NULOVA_REZERVA'
      else:res='KLADNA_REZERVA'
      check((signal=='PO_MEZI_ROZHODNUTI')==(now>bound))
      check((signal=='VCASNY_PODNET')==(res in ('NULOVA_REZERVA','KLADNA_REZERVA')))
      check(r=='A' or res not in ('VCASNY_PO_MEZI','NULOVA_REZERVA'))
      emit(r,head+[event(z,'Zveřejnění','ZVEREJNENO'),event(now,'Podnět' if b else 'Bez podnětu',res)],mode,[j,ext,end,issue,delay,z,b or '',last,bound],res)
check(sum(outcomes.values())==7+12*2*3*(2+2*81*4))
save('souhrn.csv','vetev kalendar vysledek pocet',[(*k,v) for k,v in sorted(counts.items())])
(P/'historie.json').write_text(json.dumps(dict(list(enumerate(starts.values()))+[(f'E{j}',x) for j,x in enumerate(early)]),ensure_ascii=False,indent=1),encoding='utf8')
(P/'nejkratsi.json').write_text(json.dumps(shortest,ensure_ascii=False,indent=1),encoding='utf8')
# Samostatný průchod kalendářem: každý den roku 2027 jako den podání.
calendar=[];windows=[]
for i in range(365):
 d=D('2027-01-01')+i*ONE
 for mode in modes:
  m=cut(d+60*ONE,mode);issue=wd(m,5);bound=cut(month(m,2),mode)
  def gap(n):return cut(issue+(n+15)*ONE,mode)>bound
  n=next(n for n in range(81) if gap(n))
  check(not gap(n-1) and gap(n) and all(gap(q)==(q>=n) for q in range(81)))
  calendar.append([d,mode,m,issue,bound,n,cut(issue+(n+15)*ONE,mode)])
 for lag in (0,3,5,6,10):
  receipt=wd(d,lag);a=wd(receipt,15);b=wd(d,20)
  for delta in (-1,0,1):
   sent=wd(d,20+delta)
   for delivery in (0,3):
    got=sent+delivery*ONE
    answer=vady(str(d),str(got),str(sent),str(got))
    check(answer==('OD_POCATKU' if delta>0 else str(wd(got,20))))
    check(eu(str(receipt),str(a),False,True,False)=='LZE_POSOUDIT' and eu(str(receipt),str(a+ONE),False,True,False)=='MIMO_OKNO')
    windows.append([d,lag,receipt,a,b,'PRED' if a<b else 'SHODA' if a==b else 'PO',sent,got,answer])
save('kalendar.csv','podani varianta mez vydani konec_rozhodnuti prvni_presah_dni konec_podnetu',calendar)
save('soubehy.csv','podani posun_pracovni prijeti GIA15 vyzva20 poradi vyprava doruceni vysledek',windows)
summary=dict(runs=sum(outcomes.values()),outcomes=outcomes,shortest=len(shortest['A_VCASNY_PO_MEZI']['events']),calendar={m:Counter(x[5] for x in calendar if x[1]==m) for m in modes},changes=sum(a[5]!=b[5] for a,b in zip(calendar[::2],calendar[1::2])),windows=Counter(x[5] for x in windows))
check(summary['shortest']==9 and calendar[6][5]==40)
(P/'vysledek_pruchodu.json').write_text(json.dumps(summary,indent=2),encoding='utf8',newline='\n')
print(summary)
