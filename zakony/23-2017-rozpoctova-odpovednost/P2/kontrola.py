"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani23.lean, porovnává je ../overit.py."""
import random, sys
from datetime import date, timedelta
from fractions import Fraction as Z
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text
T=Text(TU.parents[1])
T.obsahuje('výše dluhu sektoru veřejných institucí po odečtení','§ 13 odst. 1'); T.obsahuje('hrubého domácího produktu','§ 13 odst. 1 písm. b)')
brzda=T.cislo(r'Činí-li výše zadlužení nejméně (\d+) %','§ 14'); T.obsahuje('od prvního dne druhého kalendářního měsíce následujícího po dni vyhlášení','§ 14')
T.obsahuje('se neuplatní v případě nouzového stavu, stavu ohrožení státu nebo válečného stavu','§ 15 odst. 1')
dluh=T.cislo(r'více než (\d+) % nominálního hrubého domácího produktu','§ 16')
VSTUPU={'B':5,'D':3}
POPIS={'B':('§ 13 až 16','dluh, odečty, HDP a krizový stav → brzda, opatření a povinnost podle § 16'),'D':('§ 14','měsíc vyhlášení → začátek opatření')}
def radky():
    r=random.Random(20261231)
    def pripad(d,o,h,k):
        z=Z(d-o,h); return f'B;{d};{o};{h};{k};{int(z>=Z(brzda,100))};{int(z>=Z(brzda,100) and not k)};{int(Z(d,h)>Z(dluh,100))}'
    for _ in range(400):
        h=r.randrange(5_000_000,12_000_000); o=r.randrange(0,h//12); m=-(-brzda*h//100)
        for d in {m+o-1,m+o,m+o+1,dluh*h//100,dluh*h//100+1,r.randrange(h//3,h)}: yield pripad(d,min(o,d),h,r.randrange(2))
    for rok in range(2026,2032):
        for m in range(1,13):
            d=date(rok,m,28)                                          # první den dalšího měsíce, a potom ještě jednoho
            for _ in range(2):
                d=(d.replace(day=28)+timedelta(days=4)).replace(day=1)
            yield f'D;{rok};{m};{d.year};{d.month}'
def cisla(): return dict(brzda_procent=brzda,dluh_procent=dluh)
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
