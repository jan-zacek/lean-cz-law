"""Srovnání zákona s předpisy EU: ověří tabulku P2/predpisy_eu.csv. Volá ho krátký skript P2/predpisy_eu.py ve složce zákona.

Řádek tabulky: téma; ustanovení zákona; slova zákona; předpis EU; místo; slova předpisu; závěr; poznámka.
Skript ověří, že slova zákona stojí v uvedeném ustanovení a slova předpisu EU v uvedeném článku nebo příloze. Obojí hledá v archivu.
Zda se pravidla shodují, skript neposuzuje. Závěr je psaný po přečtení obou textů a musí být jeden z těch v ZAVERY.
Prázdná slova zákona jsou dovolená jen u závěru „v zákoně není“, pak se ověřuje jen předpis EU."""
import collections, csv, html, json, re, sys
from pathlib import Path
ZAVERY=('shoda','zákon je přísnější','pozorování','nález','v zákoně není')
def _cisti(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or ''))).strip()
def cesta(u):
    m=re.fullmatch(r'(?:§|příloha č\.) (\d+[a-z]?)(?: odst\. (\d+[a-z]?))?(?: písm\. ([a-z]{1,2})\))?(?: bod (\w+))?',u)
    if not m: raise SystemExit('nečitelné ustanovení: '+u)
    return '/'.join(([f'par_{m[1]}'] if u[0]=='§' else [f'priloha_{m[1]}'])+[f'{n}_{x}' for n,x in (('odst',m[2]),('pism',m[3]),('bod',m[4])) if x])
def useky(t):
    """Text předpisu EU po článcích a přílohách. Nadpis je samostatný řádek „Článek 12“ nebo „PŘÍLOHA XII“."""
    ven=collections.defaultdict(str); k='úvod'
    for r in re.sub('\u00ad\\s*','',t).split('\n'):
        if m:=re.match(r'(?:Článek (\d+[a-z]*)|PŘÍLOHA ([IVXL]+[a-z]*|\b)) ?$',r.strip()): k=f'čl. {m[1]}' if m[1] else f'příloha {m[2]}'.strip()
        ven[k]+=' '+r
    return {k:re.sub(r'\s+',' ',v) for k,v in ven.items()}
def hlavni(tu,zneni):
    tu=Path(tu).resolve(); root=tu.parent; ven=Path(sys.argv[1]) if len(sys.argv)>1 else tu; ven.mkdir(parents=True,exist_ok=True); zk=root.parent
    f=json.loads((root/'P0/zdroje'/f'{"_".join(root.name.split("-")[:2])}_zneni_{zneni}.fragmenty.json').read_text('utf8')); f=f if isinstance(f,list) else f['seznam']
    F=[((x['eli'] or '').split('/dokument/')[-1].replace('odpar_','par_')+'/',_cisti(x.get('xhtml'))) for x in f]; E={}; chyby=[]
    with open(tu/'predpisy_eu.csv',encoding='utf-8-sig',newline='') as s: R=list(csv.DictReader(s,delimiter=';'))
    for i,r in enumerate(R,2):
        c=r['soubor_eu']
        if c not in E:
            p=list(zk.glob('*/P0/zdroje/'+c))
            if len(p)!=1: raise SystemExit(f'{c}: nalezeno {len(p)}krát')
            E[c]=useky(p[0].read_text('utf8'))
        if r['zaver'] not in ZAVERY: chyby.append(f'řádek {i}: závěr „{r["zaver"]}“')
        if (not r['slova_zakona'])!=(r['zaver']=='v zákoně není'): chyby.append(f'řádek {i}: slova zákona a závěr k sobě nepasují')
        if r['zaver'] in ('nález','pozorování') and not re.match(r'[NO]\d+',r['poznamka']): chyby.append(f'řádek {i}: chybí číslo nálezu nebo pozorování')
        if r['slova_zakona'] and not any(('/'+k).find('/'+cesta(r['ustanoveni'])+'/')>=0 and r['slova_zakona'] in t for k,t in F): chyby.append(f'řádek {i}: v {r["ustanoveni"]} není „{r["slova_zakona"][:70]}“')
        m=re.match(r'čl\. \d+[a-z]*|příloha(?: [IVXL]+[a-z]*)?',r['misto'])
        if not m or r['slova_eu'] not in E[c].get(m[0],''): chyby.append(f'řádek {i}: v {r["predpis"]} {r["misto"]} není „{r["slova_eu"][:70]}“, je v: {[k for k,t in E[c].items() if r["slova_eu"] in t][:3]}')
    for x in chyby: print('CHYBA',x)
    if chyby: raise SystemExit(1)
    z=collections.Counter(r['zaver'] for r in R); v={'radku':len(R),'predpisu':len({r['predpis'] for r in R}),'zavery':{k:z[k] for k in ZAVERY if z[k]}}
    (ven/'predpisy_eu.json').write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n','utf8',newline='\n'); print(json.dumps(v,ensure_ascii=False))
