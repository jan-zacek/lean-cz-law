"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani90.lean, porovnává je ../overit.py."""
import random, sys
from fractions import Fraction as Z
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text
T=Text(TU.parents[1]); C='příloha č. 2 čl. 5 bod 5'; POSLANCU=200                    # čl. 16 odst. 1 Ústavy, zákon číslo sám neuvádí
for s in ('vydělí stanoveným počtem členů výboru (komise), který zvětší o 1; takto získané číslo je číslem volebním','rovnající se celému číslu z podílu','odečte přebývající místo poslaneckému klubu, který vykázal nejmenší zbytek při dělení',
          'které vykazují největší zbytky po dělení','přidělí místo ve výboru (komisi) klubu s větším počtem členů','zvětší se počet členů výboru (komise) o 1 a postupuje se znovu'): T.obsahuje(s,C)
T.obsahuje('za přítomnosti alespoň jedné třetiny všech poslanců','§ 70 odst. 1'); T.obsahuje('nadpoloviční většiny přítomných poslanců','§ 70 odst. 2'); T.obsahuje('třípětinové většiny všech poslanců','§ 70 odst. 3'); T.obsahuje('nadpoloviční většiny všech poslanců','§ 70 odst. 4')
lhuta=T.cislo(r'je (\d+) dnů od rozhodnutí o jeho přikázání','§ 91 odst. 1'); zkratit=T.cislo(r'zkrátit až o (\d+) dnů','§ 91 odst. 2'); prodlouzit=T.cislo(r'prodloužit až o (\d+) dnů','§ 91 odst. 3')
T.obsahuje('Lhůtu, kterou Sněmovna zkrátila podle odstavce 2, nelze prodloužit','§ 91 odst. 3')
VSTUPU={'V':3,'H':3,'Z':3,'P':4}
POPIS={'V':('příloha č. 2 čl. 5 bod 5','počet míst a členové klubů → rozdělení'),'H':('§ 70 odst. 1 až 4','přítomní a hlasy pro → zda je Sněmovna schopná se usnášet a která většina je splněná'),'Z':('§ 91 odst. 2','zkrácení a námitka → zda to jde'),'P':('§ 91 odst. 3','prodloužení, souhlas navrhovatele, předchozí zkrácení → zda to jde')}
def deleni(mist,kluby):
    """Doslova podle písmen a) až c), se zlomky. Vrátí (míst v prvním dělení, výsledek nebo None)."""
    cislo=Z(POSLANCU,mist+1); m=[int(k/cislo) for k in kluby]; zb=[k-x*cislo for k,x in zip(kluby,m)]; prvni=sum(m)
    if prvni>mist:
        i=[j for j,x in enumerate(zb) if x==min(zb)]
        if prvni!=mist+1 or len(i)!=1: return prvni,None
        m[i[0]]-=1; return prvni,m
    zbyva=mist-prvni
    if zbyva>len(kluby): return prvni,None
    poradi=sorted(range(len(kluby)),key=lambda j:(zb[j],kluby[j]),reverse=True); vzal=poradi[:zbyva]; dal=poradi[zbyva:]
    if vzal and dal and (zb[vzal[-1]],kluby[vzal[-1]])==(zb[dal[0]],kluby[dal[0]]): return prvni,None          # shoda na hranici
    for j in vzal: m[j]+=1
    return prvni,m
def ustav(mist,kluby):
    for n in range(mist,mist+12):
        v=deleni(n,kluby)[1]
        if v is not None: return f'{n} míst: '+' '.join(map(str,v))
    return 'nelze'
def pripady():
    r=random.Random(20261231); yield 19,[100,60,40]; yield 19,[50,50]; yield 9,[100,100]
    for n in range(5,41):
        for _ in range(30):
            k=r.randrange(2,9); d=sorted(r.sample(range(1,200),k-1)); yield n,[b-a for a,b in zip([0]+d,d+[200])]
        for _ in range(4):
            k=r.randrange(2,7); yield n,[r.randrange(10,200//k+1) for _ in range(k)]                               # někteří poslanci nejsou v klubu
    for n in range(4,40):                                                                                             # dělení beze zbytku
        if 200%(n+1)==0:
            q=200//(n+1)
            for _ in range(10):
                d=sorted(r.sample(range(1,n+1),min(4,n))); yield n,[(b-a)*q for a,b in zip([0]+d,d+[n+1])]
def radky():
    for n,k in pripady():
        prvni,v=deleni(n,k); yield f"V;{n};{' '.join(map(str,k))};{prvni};{'nelze' if v is None else ' '.join(map(str,v))};{ustav(n,k)}"
    for p in range(60,201):
        for h in sorted({x for x in (p//2,p//2+1,100,101,119,120,p) if x<=p}):
            u=Z(p)>=Z(POSLANCU,3); yield f'H;{p};{h};{int(u)};{int(u and h>Z(p,2))};{int(h>Z(POSLANCU,2))};{int(h>=Z(3*POSLANCU,5))}'
    for o in range(0,lhuta+3):
        for n in (0,1): yield f'Z;{o};{n};{int(o<=lhuta and not (o>zkratit and n))}'
    for o in range(0,60):
        for s in (0,1):
            for z in (0,1): yield f'P;{o};{s};{z};{int(not z and not (o>prodlouzit and not s))}'
def cisla():
    P=list(pripady()); navic=[(n,k) for n,k in P if deleni(n,k)[0]>n]
    return dict(rozdeleni=len(P),prebyva_misto=len(navic),z_toho_urci_nejmensi_zbytek=sum(deleni(n,k)[1] is not None for n,k in navic))
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
