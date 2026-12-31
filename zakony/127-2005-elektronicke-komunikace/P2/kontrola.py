"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani127.lean, porovnává je ../overit.py."""
import random, sys
from fractions import Fraction as Z
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/"nastroje"))
from text_zakona import Text
T=Text(TU.parents[1]); V='§ 118 odst. 26 písm. '
T.obsahuje('podle toho, která z těchto hodnot je vyšší',V+'b)'); T.obsahuje('podle toho, která z těchto hodnot je vyšší',V+'c)')
MEZ={x:(T.cislo(r'^(?:\w\) )?([\d ]+) Kč',V+x+')'),T.cislo(r'do výše (\d+) % z čistého obratu',V+x+')') if x!='a' else 0) for x in 'abc'}
mesicu=T.cislo(r'nesmí tato doba .* přesáhnout (\d+) měsíců','§ 63b odst. 1')
T.obsahuje('pouze, pokud závazek ze smlouvy skončí do 3 měsíců ode dne jejího uzavření','§ 63b odst. 8'); T.obsahuje('vyšší než jedna dvacetina součtu','§ 63b odst. 8')
T.obsahuje('podle toho, která z těchto 2 částek je nižší','§ 63b odst. 7')
nmin=T.cislo(r'nesmí být nižší než ([\d ]+) Kč za den','§ 34 odst. 11'); nmax=T.cislo(r'vyšší než ([\d ]+) Kč za den','§ 34 odst. 11')
VSTUPU={'P':4,'T':2,'U':4,'Z':3,'N':2}
POPIS={'P':('§ 118 odst. 26','skupina přestupku, obrat a pokuta → zda je v mezi'),'T':('§ 63b odst. 1','sjednané měsíce → zda platí doba určitá'),'U':('§ 63b odst. 8','konec do 3 měsíců, zbývající platby a úhrada → zda je v mezi'),
       'Z':('§ 63b odst. 7','hodnota zařízení a zbývající cena → nejvyšší úhrada'),'N':('§ 34 odst. 11','náhrada za den → zda ji zákon dovoluje')}
def radky():
    r=random.Random(20261231)
    for x,(pevna,pr) in MEZ.items():
        zlom=pevna*100//pr if pr else 10**8
        for o in [0,zlom-20,zlom,zlom+20]+[r.randrange(0,3*zlom) for _ in range(150)]:
            m=max(Z(pevna),Z(pr*o,100))
            for p in {int(m),int(m)+1,r.randrange(0,2*pevna)}: yield f'P;{x};{o};{p};{int(p<=m)}'
    for m in range(0,61): yield f'T;{m};{int(m<=mesicu)}'
    for _ in range(300):
        z=r.randrange(0,60_000); m=Z(z,20)
        for u in {0,int(m),int(m)+1}:
            yield f'U;1;{z};{u};{int(u<=m)}'; yield f'U;0;{z};{u};{int(u==0)}'
        h=r.randrange(0,40_000); yield f'Z;{h};{z};{h if h<z else z}'
    for n in {0,nmin-1,nmin,nmin+1,nmax-1,nmax,nmax+1}: yield f'N;{n};{int(nmin<=n<=nmax)}'
def cisla(): return dict(zlom_b=MEZ['b'][0]*100//MEZ['b'][1],zlom_c=MEZ['c'][0]*100//MEZ['c'][1],mesicu=mesicu)
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
