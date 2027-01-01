"""P2: nezávislý výpočet z textu zákona. Sazby, podíly, meze a výčty přestupků čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypisuje řádky ve stejném tvaru jako P4/Prehrani541.lean, porovnává je ../overit.py."""
import json, random, re, sys
from datetime import date, timedelta
from fractions import Fraction as Z
from math import ceil, floor
from pathlib import Path
TU=Path(__file__).resolve(); sys.path.insert(0,str(TU.parents[3]/'nastroje'))
from text_zakona import Text, holy
DATUM='2027-01-01'; T=Text(TU.parents[1],DATUM)
F=json.loads((TU.parents[1]/f'P0/zdroje/541_2020_zneni_{DATUM}.fragmenty.json').read_text('utf8')); F=F['seznam'] if isinstance(F,dict) else F
def tabulky(misto):
    """Tabulky po buňkách. Text po odstranění značek slepuje sousední čísla, proto se čte zdrojový zápis."""
    return [[[holy(b) for b in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)] for r in re.findall(r'<tr.*?</tr>',t,re.S)]
            for f in F if f['eli'].split('/dokument/')[-1].startswith(misto) for t in re.findall(r'<table.*?</table>',f.get('xhtml') or '',re.S)]
cele=lambda s: int(s.replace(' ',''))
def jedina(misto,slovo):
    t=[x for x in tabulky(misto) if slovo in str(x)]
    if len(t)!=1: raise SystemExit(f'{misto}: tabulek se slovem „{slovo}“ je {len(t)}')
    return t[0]
# příloha č. 9, § 110 odst. 2, § 157 odst. 4 a 5
DRUHY={'a':'využitelných','b':'nebezpečných','c':'vybraných technologických','d':'sanačních','e':'zbytkových'}
t1=jedina('prilohy/priloha_9/bod_1/','sanačních'); t2=jedina('prilohy/priloha_9/bod_2/','zbytkových'); ROKY=[int(re.match(r'\d{4}',x)[0]) for x in t1[1][1:]]
if ROKY!=list(range(2021,2031)) or t1[1][-1]!='2030 a dále' or t2[1]!=t1[1][1:]: raise SystemExit('příloha č. 9: jiné sloupce')
radek=lambda t,k: next(r[1:] for r in t if r[0].startswith(DRUHY[k]))
SAZBA={k:dict(zip(ROKY,map(cele,radek(t1,k)))) for k in DRUHY}; PODIL={}
for k in 'abce':
    d=[tuple(map(int,x.split('/'))) for x in radek(t2,k)]
    if any(a+b!=100 for a,b in d): raise SystemExit('příloha č. 9: podíly nedávají 100 %')
    PODIL[k]=dict(zip(ROKY,(a for a,_ in d)))
T.obsahuje('ve výši dílčího poplatku za ukládání sanačních odpadů je příjmem rozpočtu obce','§ 110 odst. 2'); PODIL['d']={r:100 for r in ROKY}
SAZBA['k']={r:T.cislo(r'činí (\d+) Kč za tunu','§ 157 odst. 4') for r in ROKY}; T.obsahuje('obdobně ustanovení o rozpočtovém určení dílčího poplatku za ukládání zbytkového odpadu','§ 157 odst. 5'); PODIL['k']=PODIL['e']
T.obsahuje('jako součet dílčích poplatků','§ 108 odst. 1'); T.obsahuje('součin dílčího základu poplatku a sazby','§ 108 odst. 2')
osvobozeno=T.cislo(r'až do (\d+) % celkové hmotnosti','§ 105 odst. 2')
# § 157 a příloha č. 12
do_roku=T.cislo(r'do roku (\d{4}) se komunální odpad','§ 157 odst. 1'); T.obsahuje('pouze část odpadu do jeho dosažení','§ 157 odst. 1'); t12=jedina('prilohy/priloha_12/','obyvatele')
NA_OBYVATELE={int(r):Z(m.replace(',','.')) for r,m in zip(t12[0][1:],t12[1][1:])}
if max(NA_OBYVATELE)!=do_roku: raise SystemExit('příloha č. 12 končí jiným rokem než § 157')
T.obsahuje('počet obyvatel původní obce skutečně uvedený v bilanci','příloha č. 12 bod 3')
# § 106 odst. 1
for p,s in (('a','odpadů vymezených v § 40 odst. 1'),('b','nebezpečných odpadů, s výjimkou azbestu a odpadů podle písmene d)'),('c','vybraných technologických odpadů'),('d','nebezpečných odpadů pocházejících z odstraňování nebo sanací ekologických zátěží'),('e','odpadů neuvedených pod písmeny a) až d) a azbestu')): T.obsahuje(s,f'§ 106 odst. 1 písm. {p})')
# § 42 odst. 6, § 59 odst. 3, § 95 odst. 3, § 90
vyssi=T.cislo(r'(\d+) Kč za 1 tunu','§ 42 odst. 6 písm. a)'); nizsi=T.cislo(r'(\d+) Kč za 1 tunu','§ 42 odst. 6 písm. b)'); T.obsahuje('komunálního odpadu, s výjimkou odpadu z azbestu','§ 42 odst. 6 písm. a)')
CILE={r:T.cislo(rf'{r} a (?:následujících|v následujících) letech alespoň (\d+) %','§ 59 odst. 3') for r in (2025,2030,2035)}
hl_n=T.cislo(r'více než (\d+) kg nebezpečných','§ 95 odst. 3'); hl_o=T.cislo(r'více než (\d+) tunami ostatních','§ 95 odst. 3')*1000
vic=T.cislo(r's více než (\d+) tunami','§ 90 odst. 1')*1000; min_=T.cislo(r'nakládá s méně než (\d+) tunami odpadů ze zdravotní nebo veterinární péče ročně, je povinna zaměstnance','§ 90 odst. 4')*1000
# příloha č. 8
T.obsahuje('Z = M x (A + T + S)','příloha č. 8 bod 1'); T.obsahuje('zaokrouhluje směrem nahoru na celé tisíce [Kč]','příloha č. 8 bod 1'); nejmene=T.cislo(r'vzorce \(1\) je ([\d ]+) Kč','příloha č. 8 bod 1')
vz=re.findall(r'T = (\d+) \+ (\d,\d) x \(L \+ (\d+)\)',T.u('příloha č. 8 bod 2'))
if len(vz)!=1: raise SystemExit('příloha č. 8: vzorec T')
c0,c1,c2=(Z(x.replace(',','.')) for x in vz[0])
A_KC=[cele(re.match(r'[\d ]+',r[2])[0]) for r in jedina('prilohy/priloha_8/','Pneumatiky')[1:]]; S_KC=[(cele(r[1]),cele(r[2])) for r in jedina('prilohy/priloha_8/','Kapalný')[1:]]
# § 142
prac=T.cislo(r've lhůtě (\d+) pracovních dnů ode dne doručení','§ 142 odst. 2'); kal=T.cislo(r've lhůtě (\d+) dnů od odeslání','§ 142 odst. 3')
# § 117 až 122: skutkové podstaty jsou nejmenší části prvních odstavců, sazby poslední odstavec
def podstaty(par):
    o=sorted({m.split('/')[1] for m,_ in T.mista if m.startswith(f'par_{par}/odst_')}); M={m for m,_ in T.mista}; ven=[]
    for od in o[:-1]:
        for m in sorted(x for x in M if re.fullmatch(rf'par_{par}/{od}/pism_[a-z]',x)):
            b=sorted(x for x in M if re.fullmatch(m+r'/bod_\d+',x)); ven+=[(par,int(od[5:]),m[-1],int(x.split('_')[-1])) for x in b] or [(par,int(od[5:]),m[-1],0)]
    return ven,o[-1][5:]
PODSTATY={p:podstaty(p) for p in range(117,123)}; VSE=[x for v,_ in PODSTATY.values() for x in v]
def vyber(text,par=None):
    """Množina podstat z výčtu „odstavce 1 písm. a) až c), písm. d) bodu 2 nebo odstavce 2 písm. f)“. Odstavec bez písmen znamená celý."""
    ven,odst,pis,samo=set(),None,[],False
    def pridej(): ven.update(x for x in VSE if samo and x[:2]==(par,odst))
    for m in re.finditer(r'§ (\d+) odst\. (\d)|odstavce (\d)|bod[uů] (\d(?:(?: nebo | a |, )\d)*)|\b([a-z])\) až ([a-z])\)|\b([a-z])\)',text):
        if m[1] or m[3]:
            pridej(); par,odst,samo=(int(m[1]),int(m[2]),True) if m[1] else (par,int(m[3]),True); continue
        samo=False
        if m[4]: ven-={x for x in VSE if x[:3]==(par,odst,pis[-1])}; ven|={(par,odst,pis[-1],int(b)) for b in re.findall(r'\d',m[4])}; continue
        pis=[chr(c) for c in range(ord(m[5]),ord(m[6])+1)] if m[5] else [m[7]]; n={x for x in VSE if x[:2]==(par,odst) and x[2] in pis}
        if len({x[2] for x in n})!=len(pis): raise SystemExit(f'§ {par} odst. {odst}: výčet míří na písmeno, které není: {pis}')
        ven|=n
    pridej(); return ven
POKUTY=[(T.cislo(r'([\d ]+) Kč, jde-li',f'§ {par} odst. {o} písm. {c})'),vyber(T.u(f'§ {par} odst. {o} písm. {c})').split('přestupek podle')[1],par)) for par,(_,o) in PODSTATY.items() for c in 'abcde' if T.je(f'§ {par} odst. {o} písm. {c})')]
URADY=[(i,vyber(T.u(f'§ 123 odst. 1 písm. {c})').split('přestupky podle')[1])) for i,c in enumerate('abcdef',1)]
# § 124
pul=T.cislo(r'Pokuty uložené inspekcí jsou z (\d+) % příjmem rozpočtu obce','§ 124 odst. 2'); pul2=T.cislo(r'působností jsou z (\d+) % příjmem rozpočtu obce','§ 124 odst. 3'); pul3=T.cislo(r'porušila povinnost, je z (\d+) % příjmem rozpočtu Státního fondu','§ 124 odst. 3')
T.obsahuje('Pokuta uložená inspekcí obci, která na svém území porušila povinnost, je příjmem rozpočtu Státního fondu','§ 124 odst. 2'); T.obsahuje('zemědělským jsou příjmem rozpočtu Státního fondu','§ 124 odst. 4')
DELENI={(1,0):(pul2,100-pul2,0),(1,1):(0,100-pul3,pul3),(3,0):(pul,0,100-pul),(3,1):(0,0,100),(6,0):(0,0,100),(6,1):(0,0,100)}
VSTUPU={'S':3,'P':3,'T':3,'K':5,'O':4,'D':6,'R':4,'C':4,'H':4,'V':2,'Z':7,'I':4,'X':5,'N':2,'F':3}
POPIS={'S':('příloha č. 9, § 110 odst. 2, § 157 odst. 4 a 5','dílčí základ a rok → sazba a podíl obce'),'P':('§ 108, § 110','rok a hmotnosti šesti dílčích základů → poplatek, část pro obec a pro fond'),
       'T':('§ 105 odst. 2','technologický materiál a všechen uložený odpad → osvobozená hmotnost'),'K':('§ 157 odst. 1, příloha č. 12 bod 1','rok, obyvatelé, dosud uloženo a nově uloženo → roční množství, část v nižší sazbě a poplatek'),
       'O':('příloha č. 12 bod 3','obyvatelé původní obce a přihlášení v obou částech → počty po oddělení'),'D':('§ 106 odst. 1','pět vlastností odpadu → všechny dílčí základy, které mu odpovídají'),
       'R':('§ 42 odst. 6','nebezpečný, komunální, azbest → rezerva za tunu'),'C':('§ 59 odst. 3','rok, vytříděno a celkem → cíl a zda je splněn'),'H':('§ 95 odst. 3','množství za rok → zda se posílá hlášení'),'V':('§ 90 odst. 1 a 4','množství za rok → odborná osoba, školení, nebo nic'),
       'Z':('příloha č. 8','hmotnost, částky A a S, vzdálenost a kurz → finanční záruka'),'I':('§ 142 odst. 2 a 3','den odeslání, den doručení a svátky → konec obou lhůt'),'X':('§ 117 až 123','přestupek → horní hranice pokuty a příslušný úřad'),
       'N':('§ 117 až 122','počet skutkových podstat'),'F':('§ 124','úřad a zda pokutu dostala obec → dělení pokuty')}
rok_=lambda r: min(max(r,ROKY[0]),ROKY[-1])
def jen(x):
    if Z(x).denominator!=1: raise SystemExit(f'nečekaný zlomek {x}')
    return int(x)
def zaklady(n,a,v,t,s):
    Zb=set('a' if v else '')|set('b' if n and not a and not (n and s) else '')|set('c' if t else '')|set('d' if n and s else '')
    return ''.join(sorted(Zb|({'e'} if not Zb or a else set())))
def zaruka(m,a,s,l,k): return max(nejmene,1000*ceil(Z(m,1000)*(a+(c0+c1*(l+c2))*Z(k,1000)+s)/1000))
PONDELI=date(2027,1,4)
def stanovisko(d,svatky):
    x=PONDELI+timedelta(d); n=0
    while n<prac:
        x+=timedelta(1); n+=x.weekday()<5 and (x-PONDELI).days not in svatky
    return (x-PONDELI).days
def radky():
    r=random.Random(20270101); okoli=lambda x: {max(0,x-1),x,x+1}
    for k in 'abcdek':
        for y in range(2021,2036): yield f'S;{k};{y};{SAZBA[k][rok_(y)]};{PODIL[k][rok_(y)]}'
    for _ in range(300):
        y=r.randrange(2021,2034); h=[r.choice((0,r.randrange(1,9_000_000))) for _ in range(6)]; d=[(Z(x,1000)*SAZBA[k][rok_(y)],PODIL[k][rok_(y)]) for k,x in zip('abcdek',h)]
        o=sum(a*Z(p,100) for a,p in d); c=sum(a for a,_ in d); yield f"P;{y};{','.join(map(str,h))};{jen(c*1000)};{jen(o*100000)};{jen((c-o)*100000)}"
    for _ in range(200): c=r.randrange(1,20_000_000); m=r.choice((r.randrange(0,c+1),c*osvobozeno//100,c*osvobozeno//100+1)); yield f'T;{m};{c};{jen(4*min(Z(m),Z(c*osvobozeno,100)))}'
    for _ in range(600):
        y=r.randrange(2021,2033); o=r.randrange(30,60_000); lim=jen(o*NA_OBYVATELE.get(y,0)*1000); d=r.choice((0,r.randrange(0,lim+2),lim,lim+5)); n=r.choice((r.randrange(0,2*lim+9),max(0,lim-d),max(0,lim-d)+1))
        z=max(0,min(d+n,lim)-d); yield f'K;{y};{o};{d};{n};{lim};{z};{z*SAZBA["k"][rok_(y)]+(n-z)*SAZBA["a"][rok_(y)]}'
    for _ in range(150): o=r.randrange(1,90_000); x=r.randrange(1,o+50); y=r.randrange(1,o+50); yield f'O;{o};{x};{y};{floor(Z(o*x,x+y))};{floor(Z(o*y,x+y))}'
    for i in range(32): b=[i>>j&1 for j in range(5)]; yield f"D;{';'.join(map(str,b))};{zaklady(*b)}"
    for i in range(8): n,k,a=(i>>j&1 for j in range(3)); yield f'R;{n};{k};{a};{nizsi if a or not (n or k) else vyssi}'
    for y in range(2022,2038):
        cil=max((c for od,c in CILE.items() if y>=od),default=0)
        for _ in range(12): c=r.randrange(1,5_000_000); t=min(c,r.choice((ceil(Z(cil*c,100)),max(0,ceil(Z(cil*c,100))-1),r.randrange(0,c+1)))); yield f'C;{y};{t};{c};{cil};{int(Z(100*t,c)>=cil)}'
    for n in sorted({0}|okoli(hl_n)):
        for o in sorted({0}|okoli(hl_o)):
            for x in (0,1): yield f'H;{n};{o};{x};{int(n>hl_n or o>hl_o or x)}'
    for k in sorted({1}|okoli(vic)|okoli(min_)|{r.randrange(0,30_000) for _ in range(20)}): yield f'V;{k};{1 if k>vic else 2 if k<min_ else 0}'
    for a in [0,*A_KC]:
        for i,(sn,so) in enumerate(S_KC):
            for n,s in ((1,sn),(0,so)):
                for _ in range(3): m=r.choice((r.randrange(1,2000),r.randrange(1,3_000_000))); l=r.randrange(1,3000); k=r.randrange(23_000,27_000); yield f'Z;{m};{a};{i};{n};{l};{k};{s};{zaruka(m,a,s,l,k)}'
    for o in range(7):
        for z in range(4):
            for sv in ([],[7],[r.randrange(0,14)],[4,7]): yield f"I;{o};{o+z};{','.join(map(str,sv))};{stanovisko(o+z,sv)};{(PONDELI+timedelta(o)+timedelta(kal)-PONDELI).days}"
    for x in VSE: yield f"X;{';'.join(map(str,x))};1;{','.join(str(k) for k,m in POKUTY if x in m)};{','.join(str(u) for u,m in URADY if x in m)}"
    yield f'N;vse;{len(VSE)}'
    for u in range(1,7):
        for o in (0,1): yield f"F;{u};{o};{','.join(map(str,DELENI[u,o])) if (u,o) in DELENI else 'neurčeno'}"
def cisla():
    """Čísla, která musí být v README zákona."""
    s=lambda k,y=2027: SAZBA[k][y]; obci=lambda y: jen(Z(SAZBA['a'][y]*PODIL['a'][y],100)); ob=10_000; lim=jen(NA_OBYVATELE[2027]*ob)
    vol=10_000*osvobozeno//100; mn=1000; mz=2000                        # nález N4: 10 000 t odpadu, z toho 1 000 t nebezpečného a 2 000 t zbytkového materiálu
    pokuta=lambda *x: next(c for c,m in POKUTY if any(y[:3]==x for y in m))
    return dict(pokuty={'N1 fyzická osoba':pokuta(117,2,'h'),'N1 firma':pokuta(121,4,'f'),'N2':pokuta(119,2,'h'),'N6':pokuta(118,2,'e'),'N8':pokuta(121,3,'o')},technologicky=[s('c'),s('a'),s('a')+s('c')],nebezpecny=[s('a'),s('b'),s('a')+s('b')],material=[(mz-(vol-mn))*s('e'),(mn-(vol-mz))*s('b')],obci_z_tuny=[obci(2021),obci(2027),obci(2029)],
                mnozstvi_obce=lim,rozdil_vyuzitelny_zbytkovy=s('a')-s('e'),radky_let=[f"| {y} | {SAZBA['a'][y]:,} | {SAZBA['e'][y]} | {PODIL['a'][y]} % | {jen(NA_OBYVATELE[y]*1000)} |".replace(',',' ') for y in (2026,2027)],uspora_obce=lim*(s('a')-s('k')),podstat=len(VSE),sazeb=sum(len([1 for _,m in POKUTY if x in m])==1 for x in VSE),uradu=sum(len([1 for _,m in URADY if x in m])==1 for x in VSE))
if __name__=='__main__':
    for x in radky(): print(x)
    print(cisla(),file=sys.stderr)
