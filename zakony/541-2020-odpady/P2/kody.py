"""P2: porovná Katalog odpadů se seznamem odpadů EU a kódy odpadů v zákoně a ve vyhlášce č. 273/2021 Sb. s Katalogem.

python -X utf8 kody.py [výstupní složka]

1. Katalog (vyhláška č. 8/2021 Sb., příloha č. 1) proti rozhodnutí 2000/532/ES, a to ve znění do 8. 11. 2026 i od 9. 11. 2026: chybějící a zrušené kódy, hvězdička u nebezpečných odpadů.
2. Návrh změny Katalogu: které kódy přidává a ruší a co by po něm zůstalo jinak než v seznamu EU.
3. Kódy v přílohách zákona a vyhlášky č. 273/2021 Sb.: zda v Katalogu jsou, zda mají stejný název a hvězdičku. Název se porovnává podobností, hranice je 0,6.
Čtou se buňky tabulek, kde je kód sám. Zda je rozdíl chyba, posuzuje člověk v README. Skript hlídá i čísla v README vyhlášky č. 8/2021 Sb."""
import csv, difflib, html, json, re, sys
from pathlib import Path
TU=Path(__file__).resolve().parent; ROOT=TU.parent; Z=ROOT.parent; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else TU; VEN.mkdir(parents=True,exist_ok=True)
K8=Z/'8-2021-katalog-odpadu'; EU=Z/'eu-2000-532-seznam-odpadu/P0/zdroje'; KOD=r'(\d\d \d\d \d\d(?: \d\d)?) ?(\*?)'
n=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s)).replace('\xa0',' ')).strip()
def radky(p):
    j=json.loads(p.read_text('utf8'))
    for f in (j if isinstance(j,list) else j['seznam']):
        for r in re.findall(r'<tr.*?</tr>',f.get('xhtml') or '',re.S): yield (f['eli'] or '').split('/dokument/')[-1],[n(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)]
def katalog():
    d={}
    for m,b in radky(K8/'P0/zdroje/8_2021_zneni_2023-01-01.fragmenty.json'):
        if '/priloha_1/' in '/'+m+'/' and b and (k:=re.match(KOD,b[0])): 
            if k[1] in d: raise SystemExit('kód dvakrát: '+k[1])
            d[k[1]]=(k[2],' '.join(b[1:]))
    return d
def seznam(p): return {m[1]:(m[2],m[3]) for l in p.read_text('utf8').split('\n') if (m:=re.match(r'^(\d\d \d\d \d\d) ?(\*?) ¦ (.*)$',l))}
K=katalog(); S=seznam(EU/'CELEX_02000D0532-20231206_CS.txt'); N=seznam(EU/'CELEX_02000D0532-20261209_CS.txt'); K6={k:v for k,v in K.items() if len(k)==8}
R=[]; pis=lambda *x: R.append(x)
for jm,E in (('seznam EU do 8. 11. 2026',S),('seznam EU od 9. 11. 2026',N)):
    for k in sorted(set(E)-set(K6)): pis('Katalog a '+jm,k,'příloha č. 1','v Katalogu není',E[k][0],E[k][1])
    for k in sorted(set(K6)-set(E)): pis('Katalog a '+jm,k,'příloha č. 1','v seznamu EU není',K[k][0],K[k][1])
    for k in sorted(set(K6)&set(E)):
        if K[k][0]!=E[k][0]: pis('Katalog a '+jm,k,'příloha č. 1','hvězdička jen '+('v Katalogu' if K[k][0] else 'v seznamu EU'),E[k][0],K[k][1])
# návrh změny Katalogu
t=(K8/'P0/zdroje/VEKLEP_KORNDZMTY7C9_navrh_vyhlasky.txt').read_text('utf8').split('ČÁST DRUHÁ')[0]; G=dict(K6)
for m in re.finditer(r'(?m)^'+KOD+r'\n(.+)$',t): G[m[1]]=(m[2],m[3])
for m in re.finditer(r'kódem (\d\d \d\d \d\d)\*? (?:označený )?řádek zrušuje|zrušuje řádek pod kódem (\d\d \d\d \d\d)',t): G.pop(m[1] or m[2],None)
zbyva=[('chybí',k) for k in sorted(set(N)-set(G))]+[('navíc',k) for k in sorted(set(G)-set(N))]+[('hvězdička',k) for k in sorted(set(G)&set(N)) if G[k][0]!=N[k][0]]
for co,k in zbyva: pis('návrh změny Katalogu a seznam EU od 9. 11. 2026',k,'příloha č. 1',co,N.get(k,('',))[0],(G.get(k) or N[k])[1])
# kódy v zákoně a ve vyhlášce o podrobnostech nakládání
pouziti={}
for jm,p in (('zákon','541_2020_zneni_2027-01-01'),('vyhláška č. 273/2021 Sb.','273_2021_zneni_2027-01-01')):
    c=0
    for m,b in radky(ROOT/f'P0/zdroje/{p}.fragmenty.json'):
        for i,x in enumerate(b[:-1]):
            if re.fullmatch(r'\d \d\d \d\d ?\*?',x): pis(jm,x,m,'kód nemá šest číslic','',b[i+1]); continue
            k=re.fullmatch(KOD,x)
            if not k: continue
            c+=1
            if k[1] not in K: pis(jm,k[1]+k[2],m,'v Katalogu není','',b[i+1]); continue
            h,nz=K[k[1]]; a=re.sub(r' ?\((?:pouze|zejména).*','',b[i+1])
            if h and not k[2]: pis(jm,k[1],m,'chybí hvězdička',h,b[i+1])
            if k[2] and not h: pis(jm,k[1]+'*',m,'hvězdička navíc',h,b[i+1])
            if a and not nz.lower().startswith(a.lower()) and difflib.SequenceMatcher(None,a.lower(),nz.lower()).ratio()<.6: pis(jm,k[1]+k[2],m,'jiný název, v Katalogu: '+nz,h,b[i+1])
    pouziti[jm]=c
with open(VEN/'kody.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow('srovnani;kod;misto;rozdil;hvezdicka_ve_vzoru;nazev'.split(';')); w.writerows(R)
chybi=sorted(set(N)-set(K6)); navic=sorted(set(K6)-set(N))
v={'katalog_druhu':len(K6),'katalog_poddruhu':len(K)-len(K6),'eu_drive':len(S),'eu_nyni':len(N),'chybi':len(chybi),'chybi_nebezpecnych':sum(bool(N[k][0]) for k in chybi),'navic':navic,'hvezdicka_jen_eu':[k for k in sorted(set(K6)&set(N)) if N[k][0] and not K[k][0]],'hvezdicka_jen_katalog':[k for k in sorted(set(K6)&set(N)) if K[k][0] and not N[k][0]],
   'po_navrhu':[f'{a} {b}' for a,b in zbyva],'kodu_v_zakone':pouziti['zákon'],'kodu_ve_vyhlasce':pouziti['vyhláška č. 273/2021 Sb.'],'rozdilu_v_zakone':sum(r[0]=='zákon' for r in R),'rozdilu_ve_vyhlasce':sum(r[0].startswith('vyhl') for r in R)}
(VEN/'kody.json').write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n','utf8',newline='\n'); print(json.dumps(v,ensure_ascii=False))
if (K8/'README.md').exists():
    T=(K8/'README.md').read_text('utf8'); chce=[f'{v["eu_nyni"]} druhů odpadu',f'{v["katalog_druhu"]} druhů',f'chybí {v["chybi"]} kódů',f'z toho {v["chybi_nebezpecnych"]} nebezpečných']
    if chyby:=[x for x in chce if x not in T]: raise SystemExit(f'v README vyhlášky chybí {chyby}')
