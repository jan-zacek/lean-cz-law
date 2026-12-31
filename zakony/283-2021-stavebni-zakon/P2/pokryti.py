"""P2 a P3: soupis toho, co se v zákoně dá počítat, a co z toho už někdo zkontroloval.

python -X utf8 pokryti.py [výstupní složka]     zapíše pokryti.csv a lhuty.csv (lhůty patří do ../P3)

Soupis je mechanický: hledá v textu lhůty, číselné meze, zmocnění k prováděcím předpisům a přestupky.
Neříká, že je ustanovení správně, jen kde je co k modelování a kde už kontrola proběhla."""
import collections, csv, html, json, re, sys
from pathlib import Path
TU=Path(__file__).resolve().parent; Z=TU.parent; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else None
ZNENI='2027-01-01'
# Ustanovení, která porovnává situace/vystavba-vhcn/P2 (prameny v její tabulce pravidla.csv a v modelu).
MODELOVANO={'171':'drobné stavby bez povolení','196':'lhůty pro rozhodnutí','212':'zrychlené řízení','212a':'povolení uplynutím lhůty','priloha_1':'drobné stavby sítí'}
def holy(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or '')).replace('\xa0',' ')).strip()
F=json.loads((Z/f'P0/zdroje/283_2021_zneni_{ZNENI}.fragmenty.json').read_text('utf8'))
LHUTA=re.compile(r'(?:(do|ve lhůtě|nejpozději|nejdéle|po dobu|na dobu|po uplynutí|uplynutím|od|alespoň|nejméně|před|o|déle než|kratší než|delší než) )?(?:dalších )?(\d+) (pracovních dnů|dnů|dní|dne|dny|měsíců|měsíce|měsíc|let|roků|roky|roku|týdnů|hodin)\b')
MEZ=re.compile(r'(\d[\d ]*(?:,\d+)?) ?(m2|m3|m|km|kW|MW|kV|ha|%|Kč|l|t|osob|bar|MPa)\b')
P=collections.OrderedDict(); lhuty=[]; nazev=None
for f in F:
    m=re.search(r'/(par_(\w+?)|priloha_(\d+))(?:/|$)',f['eli'])
    if not m: continue
    k=m[2] or 'priloha_'+m[3]; t=holy(f.get('xhtml')); cast=re.search(r'/cast_(\d+)',f['eli'])
    p=P.setdefault(k,dict(oznaceni='§ '+m[2] if m[2] else 'příloha č. '+m[3],cast=cast[1] if cast else 'přílohy',nadpis='',znaku=0,lhut=0,mezi=0,zmocneni=0,prestupek=0))
    if f['kodTypuFragmentu'] in ('Nadpis_pod','Nadpis') and not p['nadpis']: p['nadpis']=t
    if f['kodTypuFragmentu'] in ('Paragraf','Hlavicka_priloha','Nadpis_pod','Nadpis'): continue
    p['znaku']+=len(t); p['zmocneni']+=len(re.findall(r'[Pp]rováděcí právní předpis stanoví|stanoví prováděcí právní předpis|vydá (?:vyhlášk|nařízení)',t)); p['prestupek']+=len(re.findall(r'dopustí přestupku|se uloží pokuta|[Zz]a přestupek',t))
    misto=re.sub(r' zákona č\..*','',f['zkracenaCitace'])
    for x in LHUTA.finditer(t):
        p['lhut']+=1; lhuty.append((misto,x[2],x[3],x[1] or '',t[max(0,x.start()-60):x.end()+60]))
    cisty=LHUTA.sub('',t); p['mezi']+=len(MEZ.findall(cisty))
radky=[]
for k,p in P.items():
    druh=[n for n,c in (('lhůty',p['lhut']),('číselné meze',p['mezi']),('zmocnění',p['zmocneni']),('přestupky',p['prestupek'])) if c]
    stav='porovnáno v situaci výstavba sítí: '+MODELOVANO[k] if k in MODELOVANO else 'neporovnáno, dá se počítat' if p['lhut'] or p['mezi'] else 'neporovnáno, posuzuje člověk'
    radky.append((p['oznaceni'],p['nadpis'],stav,', '.join(druh),p['cast'],p['znaku'],p['lhut'],p['mezi'],p['zmocneni'],p['prestupek']))   # první čtyři sloupce čte nastroje/zakon.py
def uloz(p,hlavicka,r):
    with p.open('w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow(hlavicka.split(';') if ';' in hlavicka else hlavicka.split()); w.writerows(r)
(VEN or TU).mkdir(parents=True,exist_ok=True); cil3=VEN or Z/'P3'; cil3.mkdir(exist_ok=True)
uloz((VEN or TU)/'pokryti.csv','ustanovení;obsah;stav v jádru;poznámka;část;znaků;lhůt;číselných_mezí;zmocnění;přestupků',radky)
uloz(cil3/'lhuty.csv','ustanovení počet jednotka uvození okolí',lhuty)
S=dict(zneni=ZNENI,ustanoveni=len(radky),porovnano=sum(r[2].startswith('porovnáno') for r in radky),da_se_pocitat=sum(r[2]=='neporovnáno, dá se počítat' for r in radky),posuzuje_clovek=sum(r[2].endswith('člověk') for r in radky),
 lhut=len(lhuty),ustanoveni_s_lhutou=sum(1 for r in radky if r[6]),ciselnych_mezi=sum(r[7] for r in radky),zmocneni=sum(r[8] for r in radky),ustanoveni_s_prestupkem=sum(1 for r in radky if r[9]),
 lhuty_podle_delky=dict(sorted(collections.Counter(f'{a} {b}' for _,a,b,_,_ in lhuty).most_common(8))))
((VEN or TU)/'pokryti.json').write_text(json.dumps(S,ensure_ascii=False,indent=1,sort_keys=True)+'\n',encoding='utf8'); print(S)
