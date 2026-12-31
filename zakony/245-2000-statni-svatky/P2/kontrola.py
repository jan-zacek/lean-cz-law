"""P2: nezávislý výpočet z textu zákona. Dny a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani245.lean, porovnává je ../overit.py."""
import csv, re, sys
from datetime import date, timedelta
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text
T=Text(TU.parents[1]); M=['leden','únor','březen','duben','květen','červen','červenec','srpen','září','říjen','listopad','prosinec']
def dny(u): return {(M.index(m)+1,int(d)) for d,m in re.findall(r'(\d+)\. ('+'|'.join(sorted(M,key=len,reverse=True))+r')\b',T.u(u))}
STATNI,OSTATNI,VYZNAMNE=dny('§ 1'),dny('§ 2'),dny('§ 4 odst. 1')
for s in ('Velký pátek','Velikonoční pondělí'): T.obsahuje(s,'§ 2')
def velikonoce(r):
    """Církevní pravidlo krok za krokem: neděle po prvním úplňku, který nastane 21. března nebo později. Úplněk určuje epakta."""
    zlate=r%19+1; s=r//100+1; epakta=(11*zlate+20+(8*s+5)//25-5-(3*s//4-12))%30
    if epakta==24 or epakta==25 and zlate>11: epakta+=1
    n=44-epakta; n+=30 if n<21 else 0; uplnek=date(r,3,1)+timedelta(n-1)
    d=uplnek+timedelta(1)
    while d.weekday()!=6: d+=timedelta(1)
    return d
VSTUPU={'D':4,'V':2,'Y':3}
POPIS={'D':('§ 1 až 3','každý den let 2025 až 2050 → den v týdnu, svátek, pracovní den a posun na nejbližší pracovní den'),'V':('§ 2','rok 1900 až 2199 → datum Velikonoc'),'Y':('§ 4 odst. 1','měsíc a den → zda je to významný den')}
E_={r:velikonoce(r) for r in range(1900,2200)}
def svatek(d): return (d.month,d.day) in STATNI|OSTATNI or d in (E_[d.year]-timedelta(2),E_[d.year]+timedelta(1))
def pracovni(d): return d.weekday()<5 and not svatek(d)
def posun(d):
    n=0
    while not pracovni(d+timedelta(n)): n+=1
    return n
ROKY=range(2025,2051)
def radky():
    d=date(ROKY[0],1,1)
    while d.year<=ROKY[-1]:
        yield f'D;{d.year};{d.month};{d.day};{d.year}-{d.month}-{d.day};{d.weekday()};{int(svatek(d))};{int(pracovni(d))};{posun(d)}'; d+=timedelta(1)
    for r,v in E_.items(): yield f'V;{r};{v.month}-{v.day}'
    d=date(2028,1,1)
    while d.year==2028: yield f'Y;{d.month};{d.day};{int((d.month,d.day) in VYZNAMNE)}'; d+=timedelta(1)
def cisla():
    dni=[date(ROKY[0],1,1)+timedelta(i) for i in range((date(ROKY[-1]+1,1,1)-date(ROKY[0],1,1)).days)]
    prac={r:sum(pracovni(d) for d in dni if d.year==r) for r in ROKY}; nej=max(map(posun,dni))
    return dict(statnich=len(STATNI),ostatnich=len(OSTATNI)+2,svatku_v_roce=len(STATNI|OSTATNI)+2,vyznamnych=len(VYZNAMNE),nejdelsi_posun=nej,nejvic_pracovnich=max(prac.values()),nejmene_pracovnich=min(prac.values()),pracovnich_2027=prac[2027])
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
