"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani134.lean, porovnává je ../overit.py."""
import random, sys
from fractions import Fraction as Z
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/"nastroje"))
from text_zakona import Text
T=Text(TU.parents[1],'2027-01-01'); K='§ 255 odst. 1'
proc=T.cislo(r'kauci ve výši (\d+) % z nabídkové ceny',K); dol=T.cislo(r'nejméně však ve výši ([\d ]+) Kč',K); hor=T.cislo(r'nejvýše ve výši ([\d ]+) Kč',K)
bez=T.cislo(r'nemůže stanovit celkovou nabídkovou cenu, je povinen složit kauci ve výši ([\d ]+) Kč',K); zakaz=T.cislo(r'zákazu plnění smlouvy je navrhovatel povinen složit kauci ve výši ([\d ]+) Kč',K)
K2='§ 255 odst. 2'                                                      # u koncesí musí být čísla stejná
if (proc,dol,hor,bez,zakaz)!=(T.cislo(r'kauci ve výši (\d+) % z předpokládané hodnoty koncese',K2),T.cislo(r'nejméně však ve výši ([\d ]+) Kč',K2),T.cislo(r'nejvýše ve výši ([\d ]+) Kč',K2),T.cislo(r'předpokládanou hodnotu koncese, je navrhovatel povinen složit kauci ve výši ([\d ]+) Kč',K2),T.cislo(r'zákazu plnění koncesní smlouvy je navrhovatel povinen složit kauci ve výši ([\d ]+) Kč',K2)): raise SystemExit('Kauce u koncesí se liší od kauce u zakázek.')
zpet=T.cislo(r'připadne státu (\d+) % kauce','§ 255 odst. 4'); zmin=T.cislo(r'nejméně však ([\d ]+) Kč','§ 255 odst. 4')
j=T.cislo(r've výši do (\d+) % předpokládané hodnoty veřejné zakázky nebo','§ 41 odst. 2'); ja=T.cislo(r'nebo do (\d+) % předpokládané hodnoty','§ 41 odst. 2')
rozh=T.cislo(r'Zadavatel do (\d+) dnů od doručení námitek odešle rozhodnutí','§ 245 odst. 1'); nav=T.cislo(r'do (\d+) dnů ode dne, v němž stěžovatel obdržel rozhodnutí','§ 251 odst. 2'); mlci=T.cislo(r'nejpozději do (\d+) dnů ode dne odeslání námitek','§ 251 odst. 3')
VSTUPU={'K':3,'J':4,'L':2,'R':2}
POPIS={'K':('§ 255 odst. 1, 2 a 4','druh návrhu a cena → kauce a co propadne při zpětvzetí'),'J':('§ 41 odst. 2','aukce, předpokládaná hodnota a jistota → zda je v mezi'),
       'L':('§ 245 odst. 1 a § 251 odst. 3','dny doručování námitek → poslední dny lhůt a co zbývá při nečinnosti'),'R':('§ 251 odst. 2','den doručení rozhodnutí → poslední den pro návrh')}
def cele(x):
    if x.denominator!=1: raise SystemExit(f'nečekaný zlomek {x}')
    return x.numerator
def radky():
    r=random.Random(20261231)
    def k(druh,x,kc): return f'K;{druh};{x};{cele(kc*100)};{cele(max(kc*zpet/100,Z(zmin))*10000)}'
    zlom=[dol*100//proc,hor*100//proc,zmin*100*100//(zpet*proc)]
    for c in sorted({0,1}|{z+d for z in zlom for d in (-1,0,1)}|{r.randrange(0,2*10**9) for _ in range(300)}|{r.randrange(0,2*10**7) for _ in range(300)}): yield k('cena',c,min(max(Z(proc*c,100),Z(dol)),Z(hor)))
    yield k('bez ceny',0,Z(bez)); yield k('zákaz plnění',0,Z(zakaz))
    for _ in range(300):
        h=r.randrange(10**6,10**9); a=r.randrange(2); m=Z((ja if a else j)*h,100)
        for x in {int(m),int(m)+1}: yield f'J;{a};{h};{x};{int(x<=m)}'
    for d in range(0,31): yield f'L;{d};{d+rozh};{mlci};{max(0,mlci-(d+rozh))}'; yield f'R;{d};{d+nav}'
def cisla(): return dict(kauce_od=dol,kauce_do=hor,okno_dnu=mlci-rozh)
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
