"""P2: nezávislý výpočet z textu zákona. Meze ploch, výšek, odstupů a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani283.lean, porovnává je ../overit.py. Plochy v dm², délky v cm."""
import random, sys
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/"nastroje"))
from text_zakona import Text
T=Text(TU.parents[1],'2027-01-01'); D='příloha č. 1 odst. 1 písm. a) bod 1'; N='příloha č. 2 odst. 1 písm. n)'
def meze(u,sklep):
    T.obsahuje('s nejvýše jedním nadzemním podlažím a podkrovím',u)
    return dict(plocha=T.cislo(r'do (\d+) m2 zastavěné plochy',u)*100,vyska=T.cislo(r'do (\d+) m výšky',u)*100,odstup=T.cislo(r'od hranic pozemků nejméně (\d+) m',u)*100,
                vsak=T.cislo(r'bude nejméně (\d+) % z celkové plochy pozemku',u),sklep=sklep)
drobna=meze(D,T.cislo(r'podsklepená nejvýše do hloubky (\d+) m',D)*100); T.obsahuje('bez podsklepení',N); bydleni=meze(N,0)
T.obsahuje('stavby pro bydlení','příloha č. 1 odst. 2 písm. a)'); T.obsahuje('drobné stavby, které nesplní požadavek na odstupové vzdálenosti od hranic pozemku','příloha č. 2 odst. 2 písm. h)')
L={'1':T.cislo(r'(\d+) dnů ode dne zahájení řízení v případě jednoduché stavby','§ 196 odst. 1 písm. a)'),'0':T.cislo(r'(\d+) dnů ode dne zahájení řízení v ostatních','§ 196 odst. 1 písm. b)')}
P={'0':0,'a':T.cislo(r'až o (\d+) dnů ve zvlášť složitých','§ 196 odst. 2 písm. a)'),'b':T.cislo(r'až o (\d+) dnů v řízení s velkým počtem','§ 196 odst. 2 písm. b)')}
A='§ 198 odst. 1'; bezne=T.cislo(r'Povolení platí (\d+) roky',A); infra=T.cislo(r'technické infrastruktury (\d+) roky',A); strop=T.cislo(r'nejdéle však (\d+) let',A); hotovo=T.cislo(r'doba platnosti na (\d+) let',A)
T.obsahuje('povolení nepozbývá platnosti, bylo-li provádění stavby zahájeno','§ 198 odst. 3')
prodl={'0':T.cislo(r'vždy o další (\d+) roky','§ 198 odst. 4'),'1':T.cislo(r'vždy o dalších (\d+) let','§ 198 odst. 4')}
VSTUPU={'S':9,'L':3,'P':3,'K':2,'R':2}
POPIS={'S':('příloha č. 1 odst. 1 písm. a) bod 1, příloha č. 2 odst. 1 písm. n) a odst. 2 písm. h)','účel a rozměry stavby u domu → drobná, jednoduchá, nebo podle těchto položek neurčeno'),
       'L':('§ 196 odst. 1 a 2','druh stavby a důvod prodloužení → nejdelší lhůta pro rozhodnutí'),'P':('§ 198 odst. 1','druh stavby a doba určená úřadem → platnost povolení'),
       'K':('§ 198 odst. 1 a 3','doba na dokončení zahájené stavby'),'R':('§ 198 odst. 4','nejdelší jedno prodloužení platnosti')}
def druh(u,p,v,n,s,o,w,z):
    m=bydleni if u=='B' else drobna
    vady=[k for k,x in dict(plocha=p>m['plocha'],vyska=v>m['vyska'],podlazi=n>1,sklep=s>m['sklep'],odstup=o<m['odstup'],vsak=100*w<m['vsak']*z).items() if x]
    if u=='B': return 'neurčeno' if vady else 'jednoduchá'
    return 'drobná' if not vady else 'jednoduchá' if vady==['odstup'] else 'neurčeno'
def radky():
    r=random.Random(20261231); zaklad=[4000,400,1,0,300,30000,40000]
    kraje=[[5999,6000,6001,7999,8000,8001],[499,500,501],[0,1,2],[0,1,299,300,301],[0,199,200,201],[19999,20000,20001],[59999,60000,60001]]
    pripady=[zaklad]+[zaklad[:i]+[x]+zaklad[i+1:] for i,k in enumerate(kraje) for x in k]+[[r.choice(k) for k in kraje] for _ in range(700)]
    for _ in range(700): z=r.randrange(1000,200000); pripady.append([r.randrange(100,9000),r.randrange(200,600),r.choice([1,1,1,2]),r.choice([0,0,250,350]),r.randrange(50,600),r.randrange(0,z+1),z])
    for x in pripady:
        for u in 'DB': yield ';'.join(map(str,['S',u,*x,druh(u,*x)]))
    for j in L:
        for p in P: yield f'L;{j};{p};{L[j]+P[p]}'
    for i,z in (('0',bezne),('1',infra)):
        yield f'P;{i};-;{z}'
        for u in range(0,12): yield f'P;{i};{u};{z if u<=z else min(u,strop)}'   # úřad smí určit jen dobu delší, nejdéle strop
    yield f'K;0;{hotovo}'; yield 'K;1;bez omezení'
    for v in prodl: yield f'R;{v};{prodl[v]}'
def cisla(): return dict(drobna_m2=drobna['plocha']//100,bydleni_m2=bydleni['plocha']//100,lhuta_nejdelsi=max(L.values())+max(P.values()))
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
