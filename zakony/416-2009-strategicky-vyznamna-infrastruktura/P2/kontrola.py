"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani416.lean, porovnává je ../overit.py."""
import random, sys
from fractions import Fraction as Z
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/"nastroje"))
from text_zakona import Text
T=Text(TU.parents[1],'2027-01-01'); O='§ 3b odst. 1 písm. '; P='§ 3b odst. 4 písm. '
def zl(x): return Z(*x) if isinstance(x,tuple) else Z(x)
KOEF={'pozemek':zl(T.cislo(r'koeficientem ([\d,]*\d) v případě pozemku s výjimkou stavebního pozemku',O+'a)')),'stavební':zl(T.cislo(r'koeficientem ([\d,]*\d) v případě stavebního pozemku',O+'b)'))}
ROKY={'pozemek':T.cislo(r'^(?:\w\) )?(\d+) let ode dne',P+'a)'),'stavební':T.cislo(r'^(?:\w\) )?(\d+) roku ode dne',P+'b)')}
T.obsahuje('v případě pozemků s výjimkou stavebních pozemků',P+'a)'); T.obsahuje('v případě stavebních pozemků a staveb',P+'b)')
bremeno=T.cislo(r'sjednává se výše úplaty ve výši ([\d ]+) Kč','§ 3b odst. 5')
smlouva=T.cislo(r'nebyla ve lhůtě (\d+) dnů ode dne doručení návrhu uzavřena','§ 3 odst. 6'); jednat=T.cislo(r'nejméně (\d+) dnů před podáním žádosti o vyvlastnění pokusil','§ 3 odst. 6')
VSTUPU={'C':3,'B':1,'Z':3}
POPIS={'C':('§ 3b odst. 1 a 4','druh věci a cena podle posudku → kupní cena a platnost posudku'),'B':('§ 3b odst. 5','úplata za věcné břemeno'),'Z':('§ 3 odst. 6','den doručení návrhu a den jednání → první den pro žádost')}
def radky():
    r=random.Random(20261231)
    for _ in range(300):
        p=r.randrange(1,50_000_000)
        for v in KOEF: x=p*KOEF[v]*2; assert x.denominator==1; yield f'C;{v};{p};{x.numerator};{ROKY[v]}'
    yield f'B;{bremeno}'
    for d in range(0,20):
        for jd in range(0,90,3):
            z=d                                                         # den po dni: lhůta uplynula celá a od jednání uběhl dost dlouhý čas
            while not (z>d+smlouva and z-jd>=jednat): z+=1
            yield f'Z;{d};{jd};{z}'
def cisla(): return dict(koeficient_pozemek=str(KOEF['pozemek']),koeficient_stavebni=str(KOEF['stavební']))
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
