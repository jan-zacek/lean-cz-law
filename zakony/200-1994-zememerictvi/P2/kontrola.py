"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani200.lean, porovnává je ../overit.py."""
import random, sys
from fractions import Fraction as Z
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text
T=Text(TU.parents[1],'2027-01-01'); SLOVA={'tří':3,'pěti':5}
osoba=T.cislo(r'až do výše ([\d ]+) Kč','§ 17a odst. 4'); firma=T.cislo(r'podnikající fyzickou osobou, lze uložit pokutu do ([\d ]+) Kč','§ 17a odst. 4')
pevna=T.cislo(r'až do výše ([\d ]+) Kč','§ 17a odst. 5'); procent=T.cislo(r'do výše (\d+) % z čistého obratu','§ 17a odst. 5'); T.obsahuje('podle toho, která z těchto hodnot je vyšší','§ 17a odst. 5')
odborna=T.cislo(r'pokutu do ([\d ]+) Kč','§ 17b odst. 3')
def leta(u): return T.cislo(r'činí (\d+) (?:roky|let)',u),T.cislo(r'nejpozději (\d+) let od jeho spáchání',u)
def slovo(u,vzor):
    import re; return SLOVA[re.search(vzor,T.u(u))[1]]
PROM={'17a/1-2':leta('§ 17a odst. 6'),'17a/3':leta('§ 17a odst. 6'),'17b':leta('§ 17b odst. 5')}
CEKA={'zkouška':T.cislo(r'až po uplynutí (\d+) let','§ 16g odst. 3'),'disciplinární':slovo('§ 16i odst. 4',r'po uplynutí (\w+) let'),'opakovaný':slovo('§ 16i odst. 5',r'po uplynutí (\w+) let')}
VSTUPU={'P':5,'L':2,'C':2}
POPIS={'P':('§ 17a odst. 4 a 5 a § 17b odst. 3','skupina přestupku, podnikatel, obrat a pokuta → zda je v mezi'),'L':('§ 17a odst. 6 a § 17b odst. 5','skupina přestupku → promlčení v letech'),'C':('§ 16g odst. 3 a § 16i odst. 4 a 5','důvod → za kolik let lze znovu žádat')}
def radky():
    r=random.Random(20261231)
    for f in (0,1):
        for m in (osoba,firma):
            for p in (m-1,m,m+1): yield f'P;17a/1-2;{f};0;{p};{int(p<=(firma if f else osoba))}'
        for p in (odborna-1,odborna,odborna+1): yield f'P;17b;{f};0;{p};{int(p<=odborna)}'
    for _ in range(500):
        o=r.randrange(0,2_000_000_000); mez=max(Z(pevna),Z(procent*o,100))
        for p in {int(mez),int(mez)+1,r.randrange(0,100_000_000)}: yield f'P;17a/3;1;{o};{p};{int(p<=mez)}'
    for s,(a,b) in PROM.items(): yield f'L;{s};{a};{b}'
    for d,x in CEKA.items(): yield f'C;{d};{x}'
def cisla(): return dict(rozhodny_obrat=pevna*100//procent)
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
