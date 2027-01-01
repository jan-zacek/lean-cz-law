"""Nezávislý výpočet z textu zákona č. 542/2020 Sb. a nařízení (EU) 2023/1542. Jádro v Leanu nečte, čísla bere z archivu P0.
python -X utf8 P2/kontrola.py vypíše případy, které overit.py porovná s modelem. Popis řádků je v POPIS."""
import csv, json, random, re, sys
from datetime import date
from fractions import Fraction as Z
from math import ceil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from text_zakona import Text, holy
T=Text(ROOT,'2025-07-01')
F=json.loads((ROOT/'P0/zdroje/542_2020_zneni_2025-07-01.fragmenty.json').read_text('utf8')); F=F if isinstance(F,list) else F['seznam']
EU=lambda s,c: re.sub(r'\s+',' ',(ROOT.parent/s/f'P0/zdroje/CELEX_{c}_CS.txt').read_text('utf8'))
def jen1(vzor,text):
    m=list(dict.fromkeys(re.findall(vzor,text)))
    if len(m)!=1: raise SystemExit(f'vzor „{vzor}“ má {len(m)} různých výskytů')
    return m[0]
cele=lambda x: int(re.sub(r'\D','',x))
def tabulka(misto):
    t=[[[holy(b) for b in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',r,re.S)] for r in re.findall(r'<tr.*?</tr>',f['xhtml'],re.S)] for f in F if misto in f['eli'] and '<table' in (f.get('xhtml') or '')]
    if len(t)!=1: raise SystemExit('tabulka '+misto)
    return t[0]
# příloha č. 2, 3, 5, 7
t2=tabulka('/priloha_2/'); radky2={r[-3]:(cele(r[-2]),cele(r[-1])) for r in t2[2:]}
if t2[0][1:]!=['2021','2022 a násl.']: raise SystemExit('příloha č. 2: jiné sloupce')
CIL={'e':radky2['Odpadní elektrozařízení (všechny skupiny)'],'b':radky2['Odpadní přenosné baterie nebo akumulátory'],'p':radky2['Odpadní pneumatiky (všechny skupiny)']}
if {radky2[f'Odpadní elektrozařízení skupiny {i}'] for i in (1,2,3)}!={CIL['e']}: raise SystemExit('příloha č. 2: skupiny se liší')
ELEKTRO={int(r[0][0]):(r[1] if r[1]=='-' else str(cele(r[1])),cele(r[2])) for r in tabulka('/priloha_3/') if re.fullmatch(r'\d\.',r[0])}
t7=tabulka('/priloha_7/'); ROKY7=[int(x[:4]) for x in t7[0][1:]]; PNEU={r[0]:dict(zip(ROKY7,map(cele,r[1:]))) for r in t7[1:]}
UC={k:T.cislo(r'recyklace (\d+) % průměrné',f'příloha č. 5 bod {b}') for k,b in (('o',1),('n',2),('j',3))}; UC['l']=UC['j']
for b,s in ((1,'Olověné'),(2,'Niklkadmiové'),(3,'Ostatní')): T.obsahuje(s,f'příloha č. 5 bod {b}')
# nařízení o bateriích
B=EU('eu-2023-1542-baterie','02023R1542-20261111'); UE={}
for rok in (2025,2030):
    x=jen1(rf'musí být do 31\. prosince {rok} dosaženo alespoň těchto cílů recyklační účinnosti: (.*?)(?= 2\. V rámci| Část C)',B); UE[rok]={k:int(re.search(rf'recyklace (\d+) % průměrné hmotnosti {s}',x)[1]) for k,s in (('o','olověných'),('n','nikl-kadmiových'),('l','lithiových'),('j','jiných odpadních')) if re.search(rf'recyklace (\d+) % průměrné hmotnosti {s}',x)}
SBER={int(r):int(p) for p,r in re.findall(r'[abc]\) (\d\d) % do 31\. prosince (\d{4})',jen1(r'(a\) 45 % do 31\. prosince 2023; b\) \d\d % do 31\. prosince \d{4}; c\) \d\d % do 31\. prosince \d{4})',B))}
jen1(r'Úroveň sběru \((?:CR)?4?\)? ?(?:\(CR4\) )?= 3\*C4/\(S1 \+ S2 \+ S3\)|CR4\) = 3\*C4/\(S1 \+ S2 \+ S3\)',B)
# výpočet úrovně zpětného odběru
T.obsahuje('vynásobená počtem let, během nichž v rámci tříletého období ukončeného předcházejícím kalendářním rokem','§ 60 písm. a)'); T.obsahuje('uvedl na trh v předchozích třech kalendářních letech','§ 60 písm. a)'); T.obsahuje('které výrobce v daném kalendářním roce uvedl na trh' if T.u('§ 60 písm. a)').count('které výrobce v daném') else 'která výrobce v daném kalendářním roce uvedl na trh','§ 60 písm. a)')
for u in ('§ 77 písm. i)','§ 93 písm. c)'): T.obsahuje('tříletého období ukončeného daným rokem',u); T.obsahuje('v daném kalendářním roce a v předchozích dvou kalendářních letech',u)
T.obsahuje('výhradně pro solární panely','§ 65 odst. 1 písm. c)')
def uroven(d,u,m):
    """Procenta. u = uvedeno na trh letos, loni, předloni a rok předtím."""
    o=u[1:4] if d=='e' else u[:3]
    if d=='e' and sum(o)==0: return Z(100*m,u[0]) if u[0] else None
    return Z(100*m*sum(x>0 for x in o),sum(o)) if sum(o) else None
def nejmene(d,rok,u):
    c=CIL[d][rok>2021]; o=u[1:4] if d=='e' else u[:3]
    if d=='e' and sum(o)==0: return ceil(Z(c*u[0],100))
    return ceil(Z(c*sum(o),100*sum(x>0 for x in o))) if sum(o) else 0
def nejmene_eu(c,u): return ceil(Z(c*(u[1]+u[2]+u[3]),300))
# kauce, kolektivní systém, rezerva, místa
kauce=T.cislo(r'nejméně (\d+) % ročních nákladů','§ 31 odst. 1'); T.obsahuje('bude i po čerpání peněžních prostředků dostačovat k pokrytí financování','§ 32 odst. 2'); T.obsahuje('všech výrobků s ukončenou životností, které výrobce uvedl na trh a které nebyly dosud zpětně odebrány','§ 32 odst. 2')
podil=T.cislo(r'nepřesahuje (\d+) %','§ 35 odst. 2 písm. c)'); eur=T.cislo(r'nebo ([\d ]+) EUR','§ 35 odst. 2 písm. e)'); kc={cele(x) for x in re.findall(r'alespoň ([\d ]+) Kč',T.u('§ 35 odst. 2 písm. e)'))}
if len(kc)!=1: raise SystemExit('§ 35: dva různé kapitály v Kč')
kc=kc.pop(); TUN={b:T.cislo(r'^\d\. ([\d ]+) tun',f'§ 35 odst. 2 písm. h) bod {b}') for b in range(1,6)}
rez=T.cislo(r'nejméně (\d+) % celkových nákladů','§ 48 odst. 3'); T.obsahuje('v předcházejícím účetním období byla minimální výše rezervy dosažena','§ 48 odst. 4 písm. a)'); T.obsahuje('dosažení minimální výše rezervy v následujícím účetním období','§ 48 odst. 4 písm. b)')
ob_e=T.cislo(r'více než ([\d ]+) obyvatel','§ 65 odst. 2 písm. a)'); ob_b=T.cislo(r'více než ([\d ]+) obyvatel','§ 85 odst. 2 písm. a)'); ks=T.cislo(r'nejméně ([\d ]+) kusů','§ 85 odst. 2 písm. d)'); kg=T.cislo(r'alespoň (\d+) kg','§ 85 odst. 2 písm. d)')
v1=T.cislo(r'nejméně (\d+) %','§ 109 odst. 3 písm. a)'); v2=T.cislo(r'nejméně (\d+) %','§ 109 odst. 3 písm. b)')
# solární panely
MES=dict(zip('ledna února března dubna května června července srpna září října listopadu prosince'.split(),range(1,13)))
def den(s): a,b,c=re.match(r'(\d+)\. (\w+) (\d{4})',s).groups(); return date(int(c),MES[b],int(a))
OD_PROV=den(jen1(r'uvedené na trh do dne (\d+\. \w+ \d{4}) zajistí',T.u('§ 72 odst. 1'))); OD_KAUCE=den(jen1(r'uvedených na trh ode dne (\d+\. \w+ \d{4})',T.u('§ 31 odst. 1')))
OD_EU=den(jen1(r'pokud tyto fotovoltaické panely byly uvedeny na trh od (\d+\. \w+ \d{4}), a',EU('eu-2012-19-elektroodpad','02012L0019-20240408')))
# emisní poplatek
EMISE={2:T.cislo(r'^a\) ([\d ]+) Kč v případě splnění mezních hodnot emisí EURO 2','§ 116 odst. 1 písm. a)'),1:T.cislo(r'^b\) ([\d ]+) Kč v případě splnění mezních hodnot emisí EURO 1','§ 116 odst. 1 písm. b)'),0:T.cislo(r'^c\) ([\d ]+) Kč v případě nesplnění mezních hodnot emisí EURO 1','§ 116 odst. 1 písm. c)')}
T.obsahuje('minimálně mezní hodnoty emisí EURO 3','§ 115 odst. 1 písm. a)'); T.obsahuje('pokud již u vozidla vznikla dříve poplatková povinnost','§ 114 odst. 3')
# přestupky: podstaty jsou písmena prvních odstavců, sazby poslední odstavec
M={m for m,_ in T.mista}; VSE=[(p,o,m[-1]) for p in range(121,126) for o in range(1,(2 if p<125 else 3)) for m in sorted(x for x in M if re.fullmatch(rf'par_{p}/odst_{o}/pism_[a-z]',x))]
def vyber(text,par=None):
    """Množina podstat z výčtu „odstavce 1 písm. a), d), j) až o) nebo § 125 odst. 2 písm. a)“. Odstavec bez písmen znamená celý, paragraf bez odstavce jediný odstavec s podstatami."""
    ven,odst,samo=set(),None,False
    def pridej(): ven.update(x for x in VSE if samo and x[0]==par and odst in (None,x[1]))
    for m in re.finditer(r'§ (\d+)(?: odst\. (\d))?|odstavce (\d)|\b([a-z])\) až ([a-z])\)|\b([a-z])\)',text):
        if m[1] or m[3]: pridej(); par,odst,samo=(int(m[1]),int(m[2]) if m[2] else None,True) if m[1] else (par,int(m[3]),True); continue
        samo=False; pis={chr(c) for c in range(ord(m[4]),ord(m[5])+1)} if m[4] else {m[6]}; n={x for x in VSE if x[0]==par and odst in (None,x[1]) and x[2] in pis}
        if {x[2] for x in n}!=pis or len(n)!=len(pis): raise SystemExit(f'§ {par} odst. {odst}: výčet míří na písmeno, které není: {pis}')
        ven|=n
    pridej(); return ven
POKUTY=[(T.cislo(r'pokutu do ([\d ]+) Kč','§ 121 odst. 2'),{x for x in VSE if x[0]==121})]+[(T.cislo(r'([\d ]+) Kč, jde-li',f'§ {p} odst. {o} písm. {c})'),vyber(T.u(f'§ {p} odst. {o} písm. {c})').split('přestupek podle')[1],p)) for p,o in ((122,2),(123,2),(124,2),(125,3)) for c in 'abcd' if f'par_{p}/odst_{o}/pism_{c}' in M]
URADY=[(i,vyber(T.u(f'§ 126 odst. 1 písm. {c})').split('přestupky podle')[1])) for i,c in enumerate('abcde',1)]
VSTUPU={'U':8,'E':6,'L':10,'V':2,'T':2,'A':4,'B':3,'S':2,'K':3,'C':4,'F':4,'D':2,'O':2,'R':2,'N':3,'M':2,'P':3,'Q':4,'X':4,'Y':2}
POPIS={'U':('§ 60 písm. a), § 77 písm. i), § 93 písm. c), příloha č. 2','druh, rok, uvedeno na trh letos a ve třech předchozích letech, odebráno → nejmenší povinná hmotnost a zda je splněna'),
       'E':('nařízení (EU) 2023/1542 čl. 59 odst. 3, příloha XI','rok a uvedeno na trh → cíl a nejmenší povinná hmotnost'),'L':('§ 65 odst. 1 písm. c)','rok, panely a ostatní elektrozařízení → nejmenší povinná hmotnost'),
       'V':('příloha č. 3','skupina elektrozařízení → využití a recyklace'),'T':('příloha č. 7','rok → využití a recyklace pneumatik'),'A':('§ 109 odst. 3','hmotnost vozidel, využito, recyklováno → splněno'),
       'B':('příloha č. 5, nařízení (EU) 2023/1542 příloha XII část B','rok a složení baterie → účinnost recyklace podle zákona a podle nařízení'),'S':('§ 72 odst. 1, § 31 odst. 1, směrnice 2012/19/EU čl. 12 odst. 1','den uvedení panelu na trh → kdo platí'),
       'K':('§ 31 odst. 1','kauce a roční náklady → zda stačí'),'C':('§ 32 odst. 2','kauce, čerpaná částka a zbývající náklady → zda lze čerpat'),'F':('§ 35 odst. 2 písm. e)','forma a kapitál → splněno'),'D':('§ 35 odst. 2 písm. h)','bod → tuny na společníka'),
       'O':('§ 35 odst. 2 písm. c)','podíly společníků → splněno'),'R':('§ 48 odst. 4','řada období → zda je chybějící rezerva přípustná'),'N':('§ 48 odst. 3','rezerva a náklady → zda je dosažená'),'M':('§ 65 odst. 2 písm. a), § 85 odst. 2 písm. a)','obyvatelé → místa pro elektrozařízení a baterie'),
       'P':('§ 85 odst. 2 písm. d)','kusy a gramy → nárok prodejny'),'Q':('§ 114 až 116','stupeň EURO, osvobození, dřívější poplatek → Kč'),'X':('§ 121 až 126','přestupek → horní hranice pokuty a příslušný úřad'),'Y':('§ 121 až 125','počet skutkových podstat')}
def radky():
    r=random.Random(20270101); okoli=lambda x: {max(0,x-1),x,x+1}
    for d in 'ebp':
        for _ in range(250):
            y=r.randrange(2021,2030); u=[r.choice((0,r.randrange(1,2_000_000),1000*r.randrange(1,500))) for _ in range(4)]; n=nejmene(d,y,u); m=r.choice((n,max(0,n-1),r.randrange(0,2*n+5)))
            x=uroven(d,u,m); yield f"U;{d};{y};{';'.join(map(str,u))};{m};{n};{int(x is None or x>=CIL[d][y>2021])}"
    for y in range(2022,2034):
        c=max((p for k,p in SBER.items() if y>=k),default=0)
        for _ in range(15): u=[r.choice((0,r.randrange(1,900_000))) for _ in range(4)]; yield f"E;{y};{';'.join(map(str,u))};{c};{nejmene_eu(c,u)}"
    for _ in range(150):
        a=[r.choice((0,r.randrange(1,2_000_000))) for _ in range(4)]; b=r.choice(([0]*4,[r.choice((0,r.randrange(1,9000))) for _ in range(4)])); s=[x+y for x,y in zip(a,b)]
        yield f"L;2026;{';'.join(map(str,a+b))};{nejmene('e',2026,s) if any(b) else 0}"
    for s in range(1,7): yield f'V;{s};{ELEKTRO[s][0]};{ELEKTRO[s][1]}'
    for y in range(2021,2031): k=min(y,ROKY7[-1]); yield f"T;{y};{PNEU['A'][k]};{PNEU['B'][k]}"
    for _ in range(80): h=r.randrange(1,90_000); a=r.choice((ceil(Z(v1*h,100)),ceil(Z(v1*h,100))-1,h)); b=r.choice((ceil(Z(v2*h,100)),ceil(Z(v2*h,100))-1)); yield f'A;{h};{a};{b};{int(Z(100*a,h)>=v1 and Z(100*b,h)>=v2)}'
    for y in range(2023,2034):
        for k in 'onlj': yield f'B;{y};{k};{UC[k]};{next((UE[q][k] for q in (2030,2025) if y>=q and k in UE[q]),0)}'
    for d in sorted({date(y,m,t) for y in range(2011,2015) for m in range(1,13) for t in (1,12,13,14,28)}|{date(2012,12,31),date(2013,1,2)}): yield f'S;{d:%Y%m%d};{int(d<=OD_PROV)};{int(d>=OD_KAUCE)};{int(d>=OD_EU)}'
    for _ in range(80): n=r.randrange(1,9_000_000); k=r.choice((ceil(Z(kauce*n,100)),ceil(Z(kauce*n,100))-1,r.randrange(0,n))); yield f'K;{k};{n};{int(Z(100*k,n)>=kauce)}'
    for _ in range(120): k=r.randrange(0,1_000_000); c=r.randrange(0,k+9); z=r.choice((max(0,k-c),max(0,k-c)+1,r.randrange(0,1_000_000))); yield f'C;{k};{c};{z};{int(k-c>=z and c<=k)}'
    for a in (0,1):
        for x in sorted({0}|okoli(kc)):
            for e in sorted({0}|okoli(eur)): yield f'F;{a};{x};{e};{int(x>=kc or bool(a) and e>=eur)}'
    for b in TUN: yield f'D;{b};{TUN[b]}'
    for p in ([100],[50,50],[34,66],[34,33,33],[34,34,32],[35,33,32],[25]*4,[34,34,31],[20]*5): yield f"O;{','.join(map(str,p))};{int(sum(p)==100 and max(p)<=podil)}"
    for n in range(1,7):
        for i in range(2**n): s=[i>>j&1 for j in range(n)]; yield f"R;{','.join(map(str,s))};{int(all(s[j] or ((j==0 or s[j-1]) and (j==n-1 or s[j+1])) for j in range(n)))}"
    for _ in range(50): n=r.randrange(1,10**8); k=r.choice((ceil(Z(rez*n,100)),ceil(Z(rez*n,100))-1)); yield f'N;{k};{n};{int(Z(100*k,n)>=rez)}'
    for o in sorted(okoli(ob_e)|okoli(ob_b)): yield f'M;{o};{int(o>ob_e)};{int(o>ob_b)}'
    for k in sorted({0}|okoli(ks)):
        for g in sorted({0}|okoli(kg*1000)): yield f'P;{k};{g};{int(k>=ks or g>=kg*1000)}'
    for e in range(7):
        for o in (0,1):
            for z in (0,1): yield f'Q;{e};{o};{z};{0 if e>=3 or o or z else EMISE[e]}'
    for x in VSE: yield f"X;{';'.join(map(str,x))};1;{','.join(str(k) for k,m in POKUTY if x in m)};{','.join(str(u) for u,m in URADY if x in m)}"
    yield f'Y;vse;{len(VSE)}'
def cisla():
    """Čísla, která musí být v README zákona."""
    klesa,roste=[40,100,100,120],[120,100,100,40]; pok=lambda *x: next(c for c,m in POKUTY if x in m); urad=lambda *x: next(c for c,m in URADY if x in m)
    if any('2023/1542' in (f.get('xhtml') or '') for f in F): raise SystemExit('zákon už nařízení 2023/1542 uvádí, upravte nález N2')
    return dict(mezera_dnu=(OD_PROV-OD_EU).days+1,ucinnost={k:[UC[k],UE[2025][k],UE[2030].get(k,UE[2025][k])] for k in 'onlj'},cil=CIL['b'][1],sber=SBER,
                klesa=[nejmene('b',2026,[x*1000 for x in klesa]),nejmene_eu(CIL['b'][1],[x*1000 for x in klesa])],roste=[nejmene('b',2026,[x*1000 for x in roste]),nejmene_eu(CIL['b'][1],[x*1000 for x in roste])],
                panely=nejmene('e',2026,[0]+[1_001_000]*3),novacek=[nejmene('e',2026,[100_000,1000,0,0]),nejmene('e',2026,[100_000,0,0,0])],kauce=kauce,
                pokuty={'N1':pok(125,2,'o'),'N6':pok(125,2,'l'),'N10':pok(125,2,'w'),'q':pok(125,2,'q'),'h':pok(125,2,'h')},urady={k:urad(125,2,k) for k in 'lqh'},podstat=len(VSE),sazeb=sum(sum(x in m for _,m in POKUTY)==1 for x in VSE),uradu=sum(sum(x in m for _,m in URADY)==1 for x in VSE))
if __name__=='__main__':
    for x in radky(): print(x)
    print(cisla(),file=sys.stderr)
