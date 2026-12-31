"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani250.lean, porovnává je ../overit.py."""
import random, sys
from datetime import date
from fractions import Fraction as Z
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text
T=Text(TU.parents[1],'2027-01-01')
bez_odvodu=T.cislo(r'nepřesáhne ([\d ]+) Kč','§ 22 odst. 7')
promile=Z(*T.cislo(r'penále ve výši (\d+,\d+) promile z částky odvodu za každý den prodlení, nejvýše však do výše tohoto odvodu','§ 22 odst. 8'))
bez_penale=T.cislo(r'Penále, které v jednotlivých případech nepřesáhne ([\d ]+) Kč, se neuloží','§ 22 odst. 8')
let_na_ulozeni=T.cislo(r'lze uložit do (\d+) let počítaných od 1\. ledna roku následujícího po roce','§ 22 odst. 13')
T.obsahuje('překročit jednu dvanáctinu výdajů rozpočtu schváleného pro předchozí rozpočtový rok','§ 13 odst. 4')
bez_smlouvy=T.cislo(r'do výše ([\d ]+) Kč se nezveřejňuje','§ 10d odst. 1')
fv=T.cislo(r'do výše jeho (\d+) %','§ 32 odst. 1'); fp=T.cislo(r'nejvýše však do výše (\d+) % objemu prostředků na platy','§ 32 odst. 1')
VSTUPU={'O':2,'P':3,'R':2,'M':3,'S':2,'F':3}
POPIS={'O':('§ 22 odst. 7','odvod v Kč → zda se uloží'),'P':('§ 22 odst. 8','odvod v Kč a dny prodlení → penále a zda se uloží'),'R':('§ 22 odst. 13','rok porušení → poslední rok pro uložení'),
       'M':('§ 13 odst. 4','loňský rozpočet a měsíční výdaje → zda jsou v mezi'),'S':('§ 10d odst. 1','výše dotace → zda se smlouva zveřejní'),'F':('§ 32 odst. 1','výsledek a objem platů → nejvyšší příděl do fondu odměn')}
def cele(x):
    if x.denominator!=1: raise SystemExit(f'nečekaný zlomek {x}')
    return x.numerator
def radky():
    r=random.Random(20261231); okoli=lambda x: {max(0,x-1),x,x+1}
    castky=sorted({0,1,999_999_999}|okoli(bez_odvodu)|okoli(bez_smlouvy)|okoli(bez_penale)|{r.randrange(1,50_000_000) for _ in range(300)})
    for o in castky: yield f'O;{o};{int(o>bez_odvodu)}'; yield f'S;{o};{int(o>bez_smlouvy)}'
    plno=int(1000/promile)                                              # den, kdy penále dosáhne odvodu
    for o in castky[::3]:
        den=int(bez_penale*1000/(promile*o)) if o else 0                # poslední den, kdy se penále ještě neuloží
        for d in sorted({0,1,365}|okoli(plno)|okoli(den)|{r.randrange(0,5000) for _ in range(3)}):
            p=min(promile/1000*o*d,Z(o)); yield f'P;{o};{d};{cele(p*10000)};{int(p>bez_penale)}'
    for rok in range(2000,2041): yield f'R;{rok};{date(rok+1,1,1).replace(year=rok+1+let_na_ulozeni).year-1}'   # lhůta končí koncem dne před výročím 1. ledna
    for _ in range(200):
        v=r.randrange(0,3_000_000_000)
        for m in {v//12,v//12+1,r.randrange(0,v//6+2)}: yield f'M;{v};{m};{int(Z(m)<=Z(v,12))}'
    for _ in range(300):
        v,p=r.randrange(0,5_000_000),r.randrange(0,20_000_000); yield f'F;{v};{p};{cele(10*min(Z(fv*v,100),Z(fp*p,100)))}'
def cisla(): return dict(dnu_do_stropu=int(1000/promile),bez_odvodu=bez_odvodu,bez_penale=bez_penale)
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
