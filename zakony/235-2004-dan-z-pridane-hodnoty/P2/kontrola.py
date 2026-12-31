"""P2: nezávislý výpočet z textu zákona. Částky, sazby a lhůty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani235.lean, porovnává je ../overit.py."""
import calendar, random, sys
from datetime import date, timedelta
from fractions import Fraction as Z
from math import ceil, floor
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text
T=Text(TU.parents[1],'2027-01-01')
obrat1=T.cislo(r'překročil částku ([\d ]+) Kč','§ 6 odst. 1'); obrat2=T.cislo(r'překročil v příslušném kalendářním roce částku ([\d ]+) Kč','§ 6 odst. 2 písm. b)')
SAZBY={T.cislo(r'základní sazba daně ve výši (\d+) %','§ 47 odst. 1'):Z(*T.cislo(r'koeficientu (\d,\d+) v případě základní','§ 37')),T.cislo(r'snížená sazba daně ve výši (\d+) %','§ 47 odst. 1'):Z(*T.cislo(r'nebo (\d,\d+) v případě snížené','§ 37'))}
drobna=T.cislo(r'nepřesahující ([\d ]+) Kč','§ 46 odst. 1 písm. i) bod 1'); po_splatnosti=T.cislo(r'alespoň (\d+) měsíce po splatnosti','§ 46 odst. 1 písm. i) bod 2'); souhrn=T.cislo(r'nebude přesahovat ([\d ]+) Kč','§ 46 odst. 1 písm. i) bod 3')
T.obsahuje('alespoň dvakrát písemně vyzval','§ 46 odst. 1 písm. i)')
T.obsahuje('do posledního dne třetího kalendářního měsíce bezprostředně následujícího po kalendářním měsíci, v němž se stala splatnou','§ 74b odst. 3')
T.obsahuje('nejpozději poslední den zdaňovacího období, v němž uplynula lhůta 3 kalendářních měsíců','§ 74b odst. 3')
T.obsahuje('zaokrouhlený na celé procento nahoru','§ 75 odst. 3'); T.obsahuje('se zaokrouhlí na celé procento nahoru','§ 76 odst. 3'); odchylka=T.cislo(r'o více než (\d+) procentních bodů','§ 75 odst. 5')
T.obsahuje('ve jmenovateli podílu vypočteného podle odstavce 3 kladné číslo a hodnota v jeho čitateli nula nebo záporné číslo, je koeficient 0 %','§ 76 odst. 5')
T.obsahuje('ve jmenovateli tohoto podílu nula nebo záporné číslo a hodnota v jeho čitateli nula nebo kladné číslo, je koeficient 100 %','§ 76 odst. 5')
plny=T.cislo(r'roven nebo vyšší než (\d+) %','§ 76 odst. 5')
kratka=T.cislo(r'Lhůta pro úpravu odpočtu daně činí (\d+) let','§ 78 odst. 3'); dlouha=T.cislo(r'prodlužuje na (\d+) let','§ 78 odst. 3')
T.obsahuje('jedné pětiny, popřípadě jedné desetiny','§ 78a odst. 1'); odchylka2=T.cislo(r'je větší než (\d+) procentních bodů','§ 78a odst. 3')
T.obsahuje('Do počtu roků se započítává také rok, ve kterém je úprava odpočtu daně prováděna','§ 78d odst. 2')
POKUTY=[T.cislo(r'([\d ]+) Kč',f'§ 101h odst. 1 písm. {p})') for p in 'abcd']; T.obsahuje('podle odstavce 1 písm. b) až d) je poloviční','§ 101h odst. 2')
T.obsahuje('Povinnost uhradit pokutu nevzniká','§ 101j'); T.obsahuje('§ 101h odst. 1 písm. a) nebo poprvé k prodlení podle § 101h odst. 1 písm. b)','§ 101j')
mesicu=T.cislo(r'(\d+) měsíců ode dne smrti','§ 101b odst. 4 písm. a)'); T.obsahuje('25 dnů po skončení zdaňovacího období','§ 101b odst. 4 písm. b)'); mez=T.cislo(r'uplynulo méně než (\d+) dnů','§ 101b odst. 4 písm. b)')
VSTUPU={'R':3,'D':3,'U':3,'N':5,'B':3,'P':3,'O':3,'K':3,'J':6,'H':4,'Z':4}
POPIS={'R':('§ 6 odst. 1 a 2','obrat a zda osoba chce být plátcem hned → od kdy je plátcem'),'D':('§ 37 písm. a), § 47 odst. 1','sazba a základ → daň'),'U':('§ 37 písm. b), § 47 odst. 1','sazba a úplata s daní → daň'),
       'N':('§ 46 odst. 1 písm. i)','částka, měsíce po splatnosti, roční souhrn a počet výzev → zda lze opravit základ daně'),'B':('§ 74b odst. 3','měsíc splatnosti a zdaňovací období → měsíc, do jehož konce zaplatit'),
       'P':('§ 75 odst. 3, § 76 odst. 3','část a celek → procento zaokrouhlené nahoru'),'O':('§ 75 odst. 5','odhad a skutečnost → zda se odpočet opraví'),'K':('§ 76 odst. 3 a 5','plnění s nárokem a osvobozená → koeficient'),
       'J':('§ 78 odst. 3, § 78a, § 78d odst. 2','druh majetku, daň, změna využití a rok → roční a jednorázová úprava'),'H':('§ 101h odst. 1 a 2, § 101j','důvod, snížení a vyloučení → pokuta'),'Z':('§ 101b odst. 4','den úmrtí → rozdíl obou lhůt ve dnech a zda platí podmínka')}
def procento(a,b): return ceil(Z(100*a,b))
def koef(s,o):
    c,j=s,s+o
    if j>0 and c<=0: return 0
    if j<=0 and c>=0: return 100
    if j==0: return 'neurčeno'                                          # nulou dělit nejde a odstavec 5 o záporném čitateli s nulou ve jmenovateli mlčí
    k=procento(c,j); return 100 if k>=plny else k
def o_mesice(d,n):                                                       # stejné číslo dne, v kratším měsíci poslední den
    r,m=divmod(d.year*12+d.month-1+n,12); return date(r,m+1,min(d.day,calendar.monthrange(r,m+1)[1]))
def lhuty_umrti(d):
    konec=next(x for x in (date(d.year+(q==12),q%12+1,1) for q in (3,6,9,12)) if x>d)-timedelta(1)      # poslední den čtvrtletí
    return o_mesice(d,mesicu),konec+timedelta(25)
def cele(x):
    if x.denominator!=1: raise SystemExit(f'nečekaný zlomek {x}')
    return x.numerator
def radky():
    r=random.Random(20261231); okoli=lambda x: {max(0,x-1),x,x+1}
    for o in sorted({0,1}|okoli(obrat1)|okoli(obrat2)|{r.randrange(0,6_000_000) for _ in range(150)}):
        for h in (0,1): yield f'R;{o};{h};{0 if o<=obrat1 else 2 if h else 3 if o>obrat2 else 1}'
    for s,k in SAZBY.items():
        for x in sorted({0,1,100,121,112,99_999_999}|{r.randrange(0,10_000_000) for _ in range(200)}): yield f'D;{s};{x};{cele(Z(s,100)*x*100)}'; yield f'U;{s};{x};{floor(x-x/k)}'
    for c in sorted({0,1}|okoli(drobna)|{r.randrange(0,40_000) for _ in range(12)}):
        for m in (0,po_splatnosti-1,po_splatnosti,po_splatnosti+1):
            for q in sorted(okoli(souhrn)|{c}):
                for v in (1,2,3): yield f'N;{c};{m};{q};{v};{int(c<=drobna and m>=po_splatnosti and q<=souhrn and v>=2)}'
    for m in range(24324,24324+36):                                      # od ledna 2027
        k=o_mesice(date(m//12,m%12+1,1),3); q=next(x for x in (3,6,9,12) if x>=k.month); yield f'B;{m};0;{k.year*12+k.month-1}'; yield f'B;{m};1;{k.year*12+q-1}'
    for _ in range(400): c=r.randrange(1,5_000_000); u=r.choice((r.randrange(0,c+1),c*r.randrange(0,101)//100)); yield f'P;{u};{c};{procento(u,c)}'
    for o in range(0,101,5):
        for s in range(0,101): yield f'O;{o};{s};{int(abs(o-s)>odchylka)}'
    P=[(0,0),(0,5),(5,0),(-5,0),(0,-5),(-100,99),(-100,100),(-100,101),(94,6),(9400,600),(9401,599),(95,5),(9500,500),(1,99999)]
    P+=[(x,-x+t) for x in (r.randrange(-900_000,900_000) for _ in range(120)) for t in (-1,0,1)]+[(r.randrange(-300_000,3_000_000),r.randrange(-300_000,3_000_000)) for _ in range(500)]
    for s,o in P: yield f'K;{s};{o};{koef(s,o)}'
    for n,let in ((0,kratka),(1,dlouha)):
        for _ in range(250):
            d,p=r.randrange(0,5_000_000),r.choice((0,100,r.randrange(0,101))); q=r.choice((0,100,min(100,p+odchylka2),max(0,p-odchylka2),min(100,p+odchylka2+1),max(0,p-odchylka2-1),r.randrange(0,101))); rok=r.randrange(1,let+1)
            u=Z(d*(q-p),100*let) if abs(q-p)>odchylka2 else Z(0); yield f'J;{n};{d};{p};{q};{rok};{cele(1000*u)};{cele(1000*u*sum(1 for x in range(rok,let+1)))}'
    for i,v in enumerate(POKUTY,1):
        for p in (0,1):
            for z in (0,1): yield f'H;{i};{p};{z};{0 if z and i<3 else cele(Z(v,2)) if p and i>1 else v}'
    d=date(2027,1,1)
    while d<date(2029,1,1): a,b=lhuty_umrti(d); yield f'Z;{d.year};{d.month};{d.day};{(b-a).days};{int((b-a).days<mez)}'; d+=timedelta(1)
    for y in (2023,2099,2100):
        for m in range(1,13):
            for q in (1,24,25,28,calendar.monthrange(y,m)[1]): a,b=lhuty_umrti(date(y,m,q)); yield f'Z;{y};{m};{q};{(b-a).days};{int((b-a).days<mez)}'
def cz(d): return f'{d.day}. {d.month}. {d.year}'
def cisla():
    """Příklady, které cituje README. Hlídá je overit.py."""
    a,b=lhuty_umrti(date(2027,3,20)); c,e=lhuty_umrti(date(2027,1,10)); rok=[date(2027,1,1)+timedelta(i) for i in range(365)]; R=[(y-x).days for x,y in map(lhuty_umrti,rok)]
    d=date(2027,2,1); n=T.cislo(r'do (\d+) pracovních dnů ode dne uskutečnění','§ 94 odst. 2')
    while n: d+=timedelta(1); n-=d.weekday()<5                           # v únoru svátek není
    return dict(umrti_20_3=[cz(a),cz(b)],umrti_10_1=[cz(c),cz(e)],nejvetsi_rozdil=max(R),dnu_b_delsi=sum(x>0 for x in R),dnu_b_kratsi=sum(x<0 for x in R),dnu_stejne=sum(x==0 for x in R),rozdil_20_3=(a-b).days,lhuta_94=cz(d))
if __name__=='__main__': print(cisla(),sum(1 for _ in radky()))
