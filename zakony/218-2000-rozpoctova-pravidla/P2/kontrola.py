"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani218.lean, porovnává je ../overit.py."""
import random, sys
from fractions import Fraction as Z
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text
T=Text(TU.parents[1],'2027-01-01')
bez_odvodu=T.cislo(r'nepřesahuje ([\d ]+) Kč','§ 44a odst. 6')
T.obsahuje('nemůže být vyšší než celková částka dotace, která byla vyplacena ke dni porušení','§ 44a odst. 9')
promile=Z(*T.cislo(r'penále ve výši (\d+,\d+) promile z částky odvodu za každý den prodlení, nejvýše však do výše tohoto odvodu','§ 44a odst. 10'))
bez_penale=T.cislo(r'nepřesáhne ([\d ]+) Kč, se nevyměří','§ 44a odst. 10')
T.obsahuje('jedna dvanáctina celkových výdajů státního rozpočtu stanovených posledním schváleným zákonem','§ 9 odst. 3'); T.obsahuje('Měsíční ukazatele stanovené pro výdaje se sčítají','§ 9 odst. 3')
rezerva=Z(*T.cislo(r'nejméně ve výši (\d+,\d+) % výdajů státního rozpočtu','§ 27 odst. 1'))
nad=T.cislo(r'překročit celkové výdaje stanovené zákonem o státním rozpočtu až o (\d+) %','§ 31 odst. 1'); T.obsahuje('použijí obdobně i pro období rozpočtového provizoria','§ 31 odst. 4')
VSTUPU={'O':3,'P':3,'Z':4,'R':3,'V':3}
POPIS={'O':('§ 44a odst. 6 a 9','vyplacená dotace a odvod v Kč → odvod po omezení a zda se uloží'),'P':('§ 44a odst. 10','odvod v Kč a dny prodlení → penále a zda se vyměří'),
       'Z':('§ 9 odst. 3','poslední rozpočet, měsíce a čerpání → zda je v mezi'),'R':('§ 27 odst. 1','výdaje a rezerva → zda rezerva stačí'),'V':('§ 31 odst. 1 a 4','poslední rozpočet a měsíce provizoria → překročení podle dvou výkladů')}
def cele(x):
    if x.denominator!=1: raise SystemExit(f'nečekaný zlomek {x}')
    return x.numerator
def radky():
    r=random.Random(20261231); okoli=lambda x: {max(0,x-1),x,x+1}
    castky=sorted({0,1,999_999_999}|okoli(bez_odvodu)|okoli(bez_penale)|{r.randrange(1,50_000_000) for _ in range(300)})
    for o in castky:
        for v in {o,o//2,2*o+1}: x=v if o>v else o; yield f'O;{v};{o};{x};{int(x>bez_odvodu)}'
    plno=int(1000/promile)
    for o in castky[::3]:
        den=int(bez_penale*1000/(promile*o)) if o else 0
        for d in sorted({0,1,365}|okoli(plno)|okoli(den)|{r.randrange(0,5000) for _ in range(3)}):
            p=min(promile/1000*o*d,Z(o)); yield f'P;{o};{d};{cele(p*10000)};{int(p>bez_penale)}'
    for _ in range(200):
        v=r.randrange(10**11,3*10**12); m=r.randrange(1,13); strop=sum([Z(v,12)]*m)
        for c in {int(strop),int(strop)+1,r.randrange(0,v)}: yield f'Z;{v};{m};{c};{int(c<=strop)}'
        mez=rezerva/100*v
        for c in {int(mez),int(mez)+1,r.randrange(0,v//100)}: yield f'R;{v};{c};{int(c>=mez)}'
    for _ in range(100):
        v=r.randrange(10**11,3*10**12); m=r.randrange(1,13); yield f'V;{v};{m};{cele(Z(nad*v,100)*120)};{cele(Z(nad,100)*sum([Z(v,12)]*m)*120)}'
def cisla(): return dict(dnu_do_stropu=int(1000/promile),bez_odvodu=bez_odvodu,bez_penale=bez_penale)
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
