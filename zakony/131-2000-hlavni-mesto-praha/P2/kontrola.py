"""P2: nezávislý výpočet z textu zákona. Počty členů, zlomky a částky čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypíše řádky ve stejném tvaru jako P4/PrehraniPraha.lean. Porovnává je ../overit.py.

Řádky: Z;obyvatel;od;do  R;zastupitelů;radních;přípustná  U;všech;pro;přijato  T;všech;žádajících;stačí
F;stanoveno;členů;rada MČ vykonává;může se usnést  H;členů;rada HMP vykonává;může se usnést
K;jednání;haléřů;kdo (hlavní město)  M;jednání;haléřů;kdo (městská část). Kdo: Z zastupitelstvo, R rada, O zbytková působnost rady."""
import json, random, re
from pathlib import Path
Z=Path(__file__).resolve().parents[1]; ZNENI='131_2000_zneni_2027-01-01'
F=[json.loads(l) for l in (Z/f'P0/zdroje/{ZNENI}.jsonl').read_text('utf8').splitlines()]
cl=lambda t: re.sub(r'[ \xa0]+',' ',t)
def ustanoveni():
    """{(paragraf, odstavec, písmeno): text}"""
    d={}; p=o=''
    for f in F:
        t=cl(f['text'])
        if f['typ']=='Paragraf': p,o=t[2:],''
        elif f['typ']=='Odstavec_Dc':
            o=(re.match(r'\((\d+)\)',t) or ['',''])[1]; d[p,o,'']=t
        elif f['typ']=='Pismeno_Lb' and (m:=re.match(r'([a-z])\)',t)): d[p,o,m[1]]=t
        elif f['typ']=='Tabulka': d[p,o,'tab']=t
    return d
U=ustanoveni()
def jedno(vzor,text):
    m=re.findall(vzor,text)
    if len(m)!=1: raise SystemExit(f'{vzor}: nalezeno {len(m)} v „{text[:80]}“')
    return m[0]
cislo=lambda x: int(x.replace(' ',''))
# § 88 odst. 2: pásma počtu obyvatel
pasma=[(cislo(h or '0') or None,int(a),int(b)) for h,a,b in re.findall(r'[a-f]\) (?:nad [\d ]+ )?(?:do ([\d ]+) )?obyvatel (\d+) až (\d+) členů',U['88','2','tab'])]
if len(pasma)!=6 or pasma[-1][0] is not None: raise SystemExit('§ 88 odst. 2: čekáno 6 pásem')
def rozpeti(ob): return next((a,b) for h,a,b in pasma if h is None or ob<=h)
# § 95 odst. 1, § 69 odst. 1, § 71
t95=U['95','1','']; rmin,rmax=map(int,jedno(r'nejméně (\d+) a nejvýše (\d+) členů, přičemž nesmí přesahovat jednu třetinu',t95)); bez_rady=int(jedno(r'má méně než (\d+) členů',t95))
rada_hmp=int(jedno(r', má (\d+) členů a tvoří ji',U['69','1','']))
t71=next(v for (p,o,a),v in U.items() if p=='71'); doplnit=int(jedno(r'pod polovinu zákonného počtu a na nejbližším zasedání zastupitelstva hlavního města Prahy nebude doplněn alespoň na (\d+),',t71))
for k,vz in ((('62','',''),'nadpoloviční většiny všech členů zastupitelstva'),(('70','2',''),'nadpoloviční většiny všech jejích členů'),(('90','',''),'nadpoloviční většiny všech členů zastupitelstva městské části'),
             (('60','2',''),'alespoň jedné třetiny všech jeho členů'),(('96','1',''),'pod polovinu stanoveného počtu a na nejbližším zasedání zastupitelstva městské části nebude doplněn alespoň na polovinu stanoveného počtu')):
    t=U.get(k) or next(v for (p,o,a),v in U.items() if p==k[0])
    if vz not in t: raise SystemExit(f'§ {k[0]}: chybí „{vz}“')
VSTUPU={'Z':2,'R':3,'U':3,'T':3,'F':3,'H':2,'K':3,'M':3}   # kolik polí řádku je vstup pro Lean, zbytek je výsledek
POPIS={'Z':('§ 88 odst. 2','počet obyvatel → rozpětí počtu členů zastupitelstva'),'R':('§ 95 odst. 1','počet zastupitelů a radních → zda je rada přípustná'),
       'U':('§ 62, § 70 odst. 2 a § 90','všichni členové a hlasy pro → zda je usnesení přijaté'),'T':('§ 60 odst. 2','všichni členové a žadatelé → zda stačí na svolání zasedání'),
       'F':('§ 96 odst. 1','stanovený a skutečný počet radních → zda rada trvá a zda se může usnést'),'H':('§ 69 odst. 1 a § 71','počet radních hlavního města → totéž'),
       'K':('§ 59 odst. 3 a § 68 odst. 2 a 3','druh jednání a částka → kdo rozhoduje v hlavním městě'),'M':('§ 89 odst. 2','druh jednání a částka → kdo rozhoduje v městské části')}
def rada_ok(n,r): return n>=bez_rady and rmin<=r<=rmax and 3*r<=n
def prijato(n,p): return 2*p>n
# § 59 odst. 3, § 68 odst. 2, § 89 odst. 2: částky a slova, kterými je hranice vymezena
NAD=r'(?:vyšší(?:ch)? než|větší než|nad) ([\d ]+) Kč'; DO=r'(?:nepřesahujících|nepřevyšující|nejde-li o závazek vyšší než) ([\d ]+) Kč'; POD=r'nižší než ([\d ]+) Kč'
JED={'ucast':('majetkové účasti','b','m','d'),'uver':('přijetí a poskytnutí úvěru','c','n','a'),'dluh':('převzetí dluhu','d','o','a'),'dotace':('poskytování dotací a návratných','f','l','b'),
     'postoupeni':('bezúplatném postoupení','g','p','g'),'vklad':('vkladech','j','q','c'),'dar':('darování movitých','k',None,'f'),'prominuti':('vzdání se práva','l','r','h'),'zastava':('zastavení movitých','m','s','j')}
H={}
for j,(slova,z,r,m) in JED.items():
    tz,tm=U['59','3',z],U['89','2',m]; tr=U['68','2',r] if r else ''
    for t in (tz,tr,tm):
        if t and slova not in t: raise SystemExit(f'{j}: písmeno neodpovídá, „{t[:70]}“')
    hz=cislo(jedno(NAD,tz))*100
    hr=('do',cislo(re.findall(DO,tr)[0])*100) if re.findall(DO,tr) else ('pod',cislo(jedno(POD,tr))*100) if tr else None
    hm=cislo(re.findall(NAD,tm)[0])*100 if re.findall(NAD,tm) else None
    H[j]=(hz,hr,hm)
def hmp(j,h):
    hz,hr,_=H[j]
    if h>hz: return 'Z'
    if hr and (h<=hr[1] if hr[0]=='do' else h<hr[1]): return 'R'
    return 'O'
def mc(j,h):
    hm=H[j][2]; return 'Z' if hm is None or h>hm else 'O'
def radky():
    r=random.Random(20261230)
    for ob in sorted({0,1,*[x+d for h,_,_ in pasma if h for x in (h,) for d in (-1,0,1)],*[r.randrange(0,200000) for _ in range(300)],1400000}):
        a,b=rozpeti(ob); yield f'Z;{ob};{a};{b}'
    for n in range(0,50):
        for q in range(0,13): yield f'R;{n};{q};{int(rada_ok(n,q))}'
    for n in [*range(0,12),*range(15,46),*range(55,71)]:
        for p in range(0,n+1): yield f'U;{n};{p};{int(prijato(n,p))}'
        for k in range(0,n+1): yield f'T;{n};{k};{int(3*k>=n)}'
    for s in range(rmin,rmax+1):
        for a in range(0,s+1): yield f'F;{s};{a};{int(2*a>=s)};{int(prijato(s,a))}'
    for a in range(0,rada_hmp+1): yield f'H;{a};{int(a>=doplnit)};{int(prijato(rada_hmp,a))}'
    hranice=sorted({x for hz,hr,hm in H.values() for x in (hz,hr and hr[1],hm) if x})
    castky=sorted({0,1,*[x+d for x in hranice for d in (-100,-1,0,1,100)],*[r.randrange(0,12_000_000_000) for _ in range(400)]})
    for j in JED:
        for h in castky: yield f'K;{j};{h};{hmp(j,h)}'; yield f'M;{j};{h};{mc(j,h)}'
def cisla():
    R=list(radky()); zb=sorted({(l.split(';')[1],int(l.split(';')[2])) for l in R if l.startswith('K;') and l.endswith(';O') and H[l.split(';')[1]][1]})
    sude=[s for s in range(rmin,rmax+1) if any(2*a>=s and not prijato(s,a) for a in range(s+1))]
    return dict(radku=len(R),pasem=len(pasma),jednani=len(JED),hranic=len({x for hz,hr,hm in H.values() for x in (hz,hr and hr[1],hm) if x}),
                rada_trva_a_neusnese_se=sude,zbytkove_castky_u_dvojic=[f'{j}:{h}' for j,h in zb],nejmensi_zmc_pro_devet=min(n for n in range(100) if rada_ok(n,rmax)))
if __name__=='__main__': print(json.dumps(cisla(),ensure_ascii=False)); print(pasma,rmin,rmax,bez_rady,rada_hmp,doplnit); print(H)
