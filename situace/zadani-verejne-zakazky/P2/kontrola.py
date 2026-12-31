"""P2: nezávislý výpočet z textu předpisů. Limity, částky a procenta čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypíše řádky ve stejném tvaru jako P4/PrehraniZakazky.lean. Porovnává je ../overit.py."""
import html, itertools, json, random, re
from fractions import Fraction as F
from pathlib import Path
K=Path(__file__).resolve().parents[3]
cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<sup>.*?</sup>\)?|<[^>]+>','',x or '',flags=re.S))).replace('\xa0',' ').strip()
def predpis(jm):
    """{cesta: text}; text bez označení ve vlastní části paragrafu je pod cestou paragrafu s „/text“."""
    d={}
    for f in json.loads(next(K.glob(f'zakony/*/P0/zdroje/{jm}.fragmenty.json')).read_text('utf8')):
        m=re.search(r'/dokument/norma/(?:.*/)?(par_\w+(?:/(?:odst|pism|bod)_\w+)*)(/frag_\d+)?$',f.get('eli') or '')
        if m and f['kodTypuFragmentu'] not in ('Paragraf','Nadpis_pod'): d.setdefault(m[1]+('/text' if m[2] else ''),[]).append(cl(f.get('xhtml')))
    return {k:' '.join(v) for k,v in d.items()}
Z,N=predpis('134_2016_zneni_2027-01-01'),predpis('172_2016_zneni_2026-01-01')
def kc(D,cesta,pred=''):
    """Jediná částka v Kč v dané části textu; `pred` je slovo, které jí má předcházet."""
    v=re.findall(pred+r'((?:\d{1,3} )*\d{3}) Kč',D[cesta])
    if len(v)!=1: raise SystemExit(f'{cesta}: čekána jedna částka, nalezeno {v}')
    return int(v[0].replace(' ',''))
def proc(cesta,vzor):
    m=re.search(vzor,Z[cesta])
    if not m: raise SystemExit(f'{cesta}: nenalezeno {vzor}')
    return F(int(m[1]),100)
# nařízení vlády č. 172/2016 Sb.
DOD_A,DOD_B,DOD_2=kc(N,'par_2/odst_1/pism_a'),kc(N,'par_2/odst_1/pism_b'),kc(N,'par_2/odst_2')
SL_A,SL_B,SL_2=kc(N,'par_3/odst_1/pism_a'),kc(N,'par_3/odst_1/pism_b'),kc(N,'par_3/odst_2')
SOC,SOC_SEKT=kc(N,'par_3/odst_4','činí '),kc(N,'par_3/odst_4/pism_a')
STAV=kc(N,'par_4/text','činí '); CAST_DS,CAST_ST=kc(N,'par_5/pism_a'),kc(N,'par_5/pism_b')
for c,slovo in (('par_2/odst_1/pism_a','§ 4 odst. 1 písm. a) až c)'),('par_3/odst_1/pism_a','§ 4 odst. 1 písm. a) až c)'),('par_3/odst_4','více než 50 % předpokládané hodnoty tvoří sociální'),('par_3/odst_4/pism_a','sektorové'),('par_5/pism_b','stavebních prací')):
    if slovo not in N[c]: raise SystemExit(f'nařízení {c}: chybí „{slovo}“')
# zákon č. 134/2016 Sb.
MALY_DS,MALY_ST=kc(Z,'par_27/pism_a'),kc(Z,'par_27/pism_b'); ZPR=kc(Z,'par_52/pism_a')
PETINA=proc('par_18/odst_3',r'nepřesáhne (\d+) % souhrnné předpokládané hodnoty')
P10,P15=proc('par_222/odst_4/pism_b/bod_1',r'^1\. (\d+) % původní hodnoty závazku'),proc('par_222/odst_4/pism_b/bod_2',r'^2\. (\d+) % původní hodnoty závazku ze smlouvy na veřejnou zakázku na stavební práce')
P30=proc('par_222/odst_9',r'nesmí přesáhnout (\d+) % původní hodnoty závazku')
for c,slovo in (('par_25/text','je rovna nebo přesahuje finanční limit'),('par_26/odst_1','nedosahuje limitu podle § 25 a přesahuje hodnoty stanovené v § 27'),('par_27/text','je rovna nebo nižší'),('par_18/odst_3','je nižší než částka stanovená nařízením vlády'),
                ('par_52/pism_a','přesáhne'),('par_222/odst_4/text','nižší než finanční limit'),('par_222/odst_4/pism_b/text','je rozhodný součet hodnot všech těchto změn'),('par_222/odst_9','je rozhodný součet cenových nárůstů všech změn')):
    kde=Z.get(c) or ' '.join(v for k,v in Z.items() if k.startswith(c.rsplit('/text',1)[0]))
    if slovo not in kde: raise SystemExit(f'zákon {c}: chybí „{slovo}“')
def limit(druh,zad,sekt,obr,bezv,soc):
    if druh=='P': return STAV                                           # § 4 nařízení
    if druh=='D':
        if sekt or obr: return DOD_2                                    # § 2 odst. 2
        return DOD_B if zad=='O' or bezv else DOD_A                     # § 2 odst. 1 písm. b) body 1 až 4, jinak písm. a)
    if soc: return SOC_SEKT if sekt else SOC                            # § 3 odst. 4; koncese model nemá
    if sekt or obr: return SL_2                                         # § 3 odst. 2
    return SL_A if zad=='U' else SL_B                                   # § 3 odst. 1
def rezim(druh,h,L):
    maly=MALY_ST if druh=='P' else MALY_DS
    if h>=L: return 'N'                                                 # § 25
    if h<=maly: return 'M'                                              # § 27
    return 'P'                                                          # § 26 odst. 1
def zpr(druh,h,r): return int(r=='P' and not (druh=='P' and h>ZPR))    # § 52 písm. a)
def vyclenit(souhrn,casti): return int(sum(h for _,h in casti)<=PETINA*souhrn and all(h<(CAST_ST if d=='P' else CAST_DS) for d,h in casti))   # § 18 odst. 3
def mala(puv,stav,lim,zm): s=sum(zm); return int(s<lim and (s<P10*puv or (stav and s<P15*puv)))                                      # § 222 odst. 4
def narust(dod): return sum(a-b for a,b in dod)
def do30(puv,dod): return int(narust(dod)<=P30*puv)                                                                                    # § 222 odst. 9
def radky():
    r=random.Random(134); LIM=sorted({DOD_A,DOD_B,DOD_2,SL_A,SL_B,SL_2,SOC,SOC_SEKT,STAV}); HR=sorted({MALY_DS,MALY_ST,ZPR,CAST_DS,CAST_ST,*LIM})
    for druh,zad,sekt,obr,bezv,soc in itertools.product('DSP','UO',(0,1),(0,1),(0,1),(0,1)):
        L=limit(druh,zad,sekt,obr,bezv,soc)
        for h in sorted({0,1,*(x+d for x in HR for d in (-1,0,1)),*(r.randrange(1,200_000_000) for _ in range(12))}):
            q=rezim(druh,h,L); yield f'R;{druh};{zad};{sekt};{obr};{bezv};{soc};{h};{L};{q};{zpr(druh,h,q)}'
    for i in range(4000):
        souhrn=r.choice([r.randrange(1,400_000_000),r.choice(HR)*5]); n=r.randrange(0,4); casti=[]
        for _ in range(n):
            d=r.choice('DSP'); c=CAST_ST if d=='P' else CAST_DS; casti.append((d,r.choice([c-1,c,c+1,r.randrange(1,c+c//4),souhrn//5,souhrn//5+1,max(1,souhrn//(5*n))])))
        yield f"V;{souhrn};{','.join(f'{d}:{h}' for d,h in casti)};{vyclenit(souhrn,casti)}"
    for i in range(6000):
        puv=r.choice([r.randrange(1,2_000_000_000),r.randrange(1,50_000_000),100_000_000,898_426_667]); stav=r.randrange(2); lim=r.choice(LIM)
        cil=r.choice([puv//10,puv*15//100,lim,r.randrange(0,puv//5+2)])+r.choice([-1,0,1,0]); n=r.randrange(0,4); zm=[]
        for j in range(n): zm.append(max(0,cil-sum(zm)) if j==n-1 else r.randrange(0,cil//n+1 if cil>0 else 1))
        yield f"M;{puv};{stav};{lim};{','.join(map(str,zm))};{mala(puv,stav,lim,zm)}"
    for i in range(6000):
        puv=r.choice([r.randrange(1,2_000_000_000),r.randrange(1,50_000_000),100_000_000]); n=r.randrange(0,4); dod=[]
        for j in range(n): dod.append((r.choice([0,puv*3//10,puv*3//10+1,r.randrange(0,puv*2+1)]),r.choice([0,0,r.randrange(0,puv+1)])))
        yield f"N;{puv};{','.join(f'{a}:{b}' for a,b in dod)};{do30(puv,dod)};{narust(dod)}"
VYSLEDKU={'R':3,'V':1,'M':1,'N':2}                                     # kolik polí na konci řádku je výsledek
def cisla():
    return dict(maly_dodavky_sluzby=MALY_DS,maly_stavby=MALY_ST,limit_ustredni=DOD_A,limit_ostatni=DOD_B,limit_stavby=STAV,limit_socialni=SOC,limit_sektor_obrana=SL_2,castka_casti_dodavky=CAST_DS,castka_casti_stavby=CAST_ST,
                odstup_ustredni=DOD_A-MALY_DS,zlom_stavby=next(p for p in range(STAV*100//15-2,STAV*100//15+3) if P15*p>=STAV),strop_zpr=ZPR)
if __name__=='__main__':
    import collections; R=list(radky()); print(len(R),collections.Counter(x[0] for x in R),cisla()); print(*R[::2500],sep='\n')
