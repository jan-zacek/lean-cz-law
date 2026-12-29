"""P1: promítla se novela č. 215/2026 Sb. do úplného znění, které vydává e-Sbírka?

python -X utf8 novela.py [výstupní složka]

Úplné znění je jen informativní, závazná je novela. Skript projde body čl. I a u každého zkusí ověřit výsledek:
  nový text     vkládaná a doplňovaná slova a nové odstavce musí být ve znění, od kterého bod platí,
  zrušení       zrušený paragraf v tom znění být nesmí,
  předčasně     nové odstavce bodů, které platí až později, nesmí být už v dřívějším znění.
Bod, který se takto ověřit nedá (jen ruší slova, přečíslovává), je v souhrnu jako neověřený."""
import collections, csv, html, json, re, sys
from pathlib import Path
TU=Path(__file__).resolve().parent; KOREN=TU.parents[2]; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else TU; VEN.mkdir(parents=True,exist_ok=True)
def holy(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or '')).replace('\xa0',' ')).strip()
def husty(x): return re.sub(r'[\s„“"]+','',x)            # porovnání bez mezer a uvozovek
def nacti(p): return json.loads(p.read_text('utf8'))
NOV=nacti(KOREN/'zakony/215-2026-novela-stavebniho-zakona/P0/zdroje/215_2026_vyhlasene.fragmenty.json')
ZNENI={d:nacti(TU.parent/f'P0/zdroje/283_2021_zneni_{d}.fragmenty.json') for d in ('2026-12-01','2027-01-01','2028-01-01')}
PAR={}; VSE={}                                          # znění -> paragraf -> hustý text; znění -> hustý text všeho
for d,F in ZNENI.items():
    p=collections.defaultdict(str)
    for f in F:
        m=re.search(r'/(par_\w+|priloha_\d+)',f['eli'])
        if m: p[m[1]]+=husty(holy(f.get('xhtml')))
    PAR[d]=p; VSE[d]=''.join(p.values())+''.join(husty(holy(f.get('xhtml'))) for f in F if '/poznamkypodcarou' in f['eli'])
def cisla(s):
    v=set()
    for kus in re.split(r',\s*| a ',s):
        m=re.fullmatch(r'(\d+)(?: až (\d+))?',kus.strip())
        if m: v|=set(range(int(m[1]),int(m[2] or m[1])+1))
    return v
ucin=next(holy(f['xhtml']) for f in NOV if '/cl_85' in f['eli'] and 'čl. I bodů 12,' in holy(f.get('xhtml')))
pozde=next(holy(f['xhtml']) for f in NOV if '/cl_85' in f['eli'] and '1. ledna 2028' in holy(f.get('xhtml')))
DRIV=cisla(re.search(r'čl\. I bodů (.*?), čl\. II',ucin)[1]); POZD=cisla(re.search(r'čl\. I bodů (.*?), čl\. LVII',pozde)[1])
def od(n): return '2026-12-01' if n in DRIV else '2028-01-01' if n in POZD else '2027-01-01'
body=collections.OrderedDict()
for f in NOV:
    m=re.search(r'/cast_1/cl_1/bod_(\d+)(/.*)?$',f['eli'])
    if m: body.setdefault(int(m[1]),[]).append(holy(f.get('xhtml')))
NOVY=r'(?:nahrazuj\w+ (?:slov\w+|čísl\w+|text\w+|vět\w+)|(?:vkládaj\w+|vkládá|doplňuj\w+|doplňuje) (?:se )?(?:slov\w+|čísl\w+|text\w+|vět\w+|čárk\w+ a slov\w+)) „([^“]+)“'
radky=[]; stav=collections.Counter()
for n,casti in body.items():
    T=casti[0]; d=od(n); m=re.match(r'\d+\. (?:V|Na konci|Za|Nadpis|Pod|U) (?:nadpis\w* )?(?:§ (\d+[a-z]*)|přílo\w+ č\. (\d+))',T); cil=('par_'+m[1] if m[1] else 'priloha_'+m[2]) if m else ''
    vysledky=[]
    for b in re.findall(NOVY,T):
        if not cil: continue
        vysledky.append(('nový text',husty(b.strip(' ,')) in PAR[d].get(cil,''),b[:80]))
    bloky=[c for c in casti[1:] if len(c)>25 and not re.match(r'Dosavadní |Poznámk\w+ pod čarou č\. [\d, a]+ (?:zní|znějí|se zrušuj)',c)]   # přečíslování se ověřuje kontrolou stavby v odkazy.py
    for b in bloky:
        h=husty(re.sub(r'“\.$','',b)); vysledky.append(('nový text',h in VSE[d] or h[:-1] in VSE[d],b[:80]))

    for z in re.findall(r'^\d+\. § (\d+[a-z]*)(?: až (\d+[a-z]*))? se (?:včetně [^.]*?)?zrušuj',T):
        for p in filter(None,z): vysledky.append(('zrušení','par_'+p not in PAR[d],'§ '+p))
    if not vysledky: stav['neověřeno']+=1; continue
    stav['ověřeno' if all(v[1] for v in vysledky) else 'nesedí']+=1
    for druh,ok,co in vysledky:
        if not ok: radky.append((n,d,cil.replace('par_','§ ').replace('priloha_','příloha č. '),druh,co,T[:160]))
# předčasně: nové odstavce bodů s pozdější účinností nesmějí být v prosincovém znění, pokud tam nebyly už před novelou (vyhlášené znění neznáme, proto jen delší bloky)
predcasne=[]
for n,casti in body.items():
    if od(n)=='2026-12-01': continue
    for b in casti[1:]:
        h=husty(re.sub(r'“\.$','',b))
        if len(h)>120 and h in VSE['2026-12-01']: predcasne.append((n,od(n),'','předčasně',b[:80],casti[0][:160]))
with (VEN/'novela_nesedi.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow('bod plati_od cil druh co zadani'.split()); w.writerows(radky+predcasne)
S=dict(bodu=len(body),drive=len(DRIV&set(body)),pozdeji=len(POZD&set(body)),overeno=stav['ověřeno'],nesedi=stav['nesedí'],neovereno=stav['neověřeno'],predcasne=len(predcasne))
(VEN/'novela.json').write_text(json.dumps(S,ensure_ascii=False,indent=1,sort_keys=True)+'\n',encoding='utf8'); print(S)
P=TU/'novela_posouzeni.csv'; pos={(r['bod'],r['co']) for r in csv.DictReader(P.read_text('utf-8-sig').splitlines(),delimiter=';')} if P.exists() else set()
bez=[r for r in radky+predcasne if (str(r[0]),r[4]) not in pos]
for r in bez[:60]: print('NEPOSOUZENO',r)
if bez: raise SystemExit(f'{len(bez)} bodů novely nesedí a nejsou posouzené')
