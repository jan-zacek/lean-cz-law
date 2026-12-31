"""P2: nezávislý výpočet z textu zákona. Dny a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani500.lean, porovnává je ../overit.py."""
import importlib.util, random, sys
from calendar import monthrange
from datetime import date, timedelta
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text
def nacti(jmeno,p): s=importlib.util.spec_from_file_location(jmeno,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
S=nacti('svatky',TU.parents[2]/'245-2000-statni-svatky/P2/kontrola.py')                       # svátky čte výpočet z textu zákona o svátcích
T=Text(TU.parents[1]); K='§ 40 odst. 1'
T.obsahuje('nezapočítává se do běhu lhůty den, kdy došlo ke skutečnosti určující počátek lhůty',K+' písm. a)'); T.obsahuje('není-li v měsíci takový den, končí lhůta posledním dnem měsíce',K+' písm. b)'); T.obsahuje('je posledním dnem lhůty nejbližší příští pracovní den',K+' písm. c)')
rozh=T.cislo(r'nejpozději do (\d+) dnů od zahájení řízení','§ 71 odst. 3'); navic=T.cislo(r'až (\d+) dnů, jestliže','§ 71 odst. 3 písm. a)')
odv=T.cislo(r'činí (\d+) dnů ode dne oznámení rozhodnutí','§ 83 odst. 1'); opr=T.cislo(r'do (\d+) dnů ode dne oznámení opravného usnesení','§ 83 odst. 2'); strop=T.cislo(r'nejpozději však do (\d+) dnů ode dne oznámení rozhodnutí','§ 83 odst. 2')
opom=T.cislo(r'do (\d+) dnů ode dne, kdy se o vydání rozhodnutí','§ 84 odst. 1'); oprok=T.cislo(r'nejpozději však do (\d+) roku','§ 84 odst. 1')
spis=T.cislo(r'odvolacímu správnímu orgánu do (\d+) dnů ode dne doručení odvolání','§ 88 odst. 1'); spis2=T.cislo(r'opožděného odvolání předá spis odvolacímu správnímu orgánu do (\d+) dnů','§ 88 odst. 1')
prm=T.cislo(r'nejdéle do (\d+) měsíců','§ 96 odst. 1'); prr=T.cislo(r'nejpozději však do (\d+) roku','§ 96 odst. 1')
VSTUPU={'M':3,'R':3,'O':2,'V':3,'N':3,'S':2,'P':3}
POPIS={'M':('§ 40 odst. 1 písm. b) a c)','den a počet měsíců → konec lhůty před posunem a po něm'),'R':('§ 71 odst. 3','zahájení a přidané dny → poslední den pro rozhodnutí'),'O':('§ 83','oznámení → konec odvolací lhůty, i při vadném poučení'),'V':('§ 83 odst. 2','oznámení a oprava → konec odvolací lhůty'),
       'N':('§ 84 odst. 1','kdy se dozvěděl a kdy bylo oznámeno poslednímu → konec lhůty'),'S':('§ 88 odst. 1','doručení odvolání → předání spisu'),'P':('§ 96 odst. 1','zjištění důvodu a právní moc → konec lhůty pro přezkum')}
f=lambda d: f'{d.year}-{d.month}-{d.day}'
def prac(d): return d+timedelta(S.posun(d))
def mes(d,n):
    r,m=divmod(d.year*12+d.month-1+n,12); return date(r,m+1,min(d.day,monthrange(r,m+1)[1]))
def radky():
    r=random.Random(20261231); D=lambda n: timedelta(n); d0=date(2026,1,1)
    for i in range(0,4*365+1):
        d=d0+D(i); yield f'O;{f(d)};{f(prac(d+D(odv)))};{f(prac(d+D(strop)))}'; yield f'S;{f(d)};{f(prac(d+D(spis)))};{f(prac(d+D(spis2)))}'
        n=r.randrange(1,25); yield f'M;{f(d)};{n};{f(mes(d,n))};{f(prac(mes(d,n)))}'
        p=r.choice([0,1,15,navic-1,navic,navic+5]); yield f'R;{f(d)};{p};{f(prac(d+D(rozh+min(p,navic))))}'
        c=d+D(r.choice([0,1,strop-opr-1,strop-opr,strop-opr+1,r.randrange(0,150)])); yield f'V;{f(d)};{f(c)};{f(min(prac(c+D(opr)),prac(d+D(strop))))}'
        c=d+D(r.randrange(0,420)); yield f'N;{f(c)};{f(d)};{f(min(prac(c+D(opom)),prac(mes(d,12*oprok))))}'; yield f'P;{f(c)};{f(d)};{f(min(prac(mes(c,prm)),prac(mes(d,12*prr))))}'
def cisla(): return dict(odvolani_dnu=odv,strop_dnu=strop,rozhodnuti_dnu=rozh)
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
