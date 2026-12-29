"""P1 – odkazy uvnitř zákona a odkazy modelu na zákon. Nadpisy paragrafů se nepočítají, výčty („odst. 4 až 6“, „písm. v), x) nebo z)“) se rozepisují
a kontrolují se i odkazy bez paragrafu („podle odstavce 2“, „uvedené v písmenu a)“). Čte jen P0/zdroje, které jsou v repozitáři.
Každý zápis v textu je jeden odkaz, každé ustanovení, na které míří, je jeden cíl. python -X utf8 odkazy.py"""
import csv, html, json, re
from collections import Counter
from pathlib import Path
P1=Path(__file__).resolve().parent; ZDROJ=P1.parent/'P0/zdroje/338_1992_zneni_2027-01-01.fragmenty.json'
cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or ''))).replace('\xa0',' ').strip()
F=[(re.sub(r'^/eli/cz/sb/\d+/\d+/[\d-]+/dokument/','',x['eli'] or str(x['id'])),x['id'],x['kodTypuFragmentu'],cl(x.get('xhtml'))) for x in json.loads(ZDROJ.read_text('utf8'))['seznam']]
def klic(k):   # norma/cast_2/par_4/odst_1/pism_h -> ('4','1','h')
    m=re.search(r'par_(\w+?)(?:/odst_(\w+?))?(?:/pism_(\w+?))?(?:/bod_\w+)?(?:/frag_\w+)?$',k); return m and m.groups()
cile={klic(k) for k,*_ in F if klic(k)}
for k,_,typ,x in F:                                  # písmena uvnitř tabulek sazeb nejsou samostatné fragmenty
    if typ=='Tabulka' and klic(k): cile|={(*klic(k)[:2],a) for a in re.findall(r'(?<![a-zá-ž])([a-z])\)',x)}
odstavce={}
for p,o,_ in cile:
    if o: odstavce.setdefault(p,set()).add(o)
def existuje(p,o,a):
    if (p,o,a) in cile: return True
    return o is None and (p,'1',a) in cile and len(odstavce.get(p,()))<=1       # paragraf s jediným, nečíslovaným odstavcem
SP=r'(?:, | a | i | nebo | až | anebo )'
CIS=rf'\d+(?![\d.,]*\d| ?(?:Kč|m²|%))(?:{SP}(?:odst\. )?\d+(?!\d|\.| ?(?:Kč|m²|%)))*'; PIS=rf'[a-z]{{1,2}}\)(?: bodu \d+)?(?:{SP}(?:písm\. )?[a-z]{{1,2}}\)(?: bodu \d+)?)*'
PAR=re.compile(rf'§ (\d+[a-z]{{0,2}})(?: odst\. ({CIS}))?(?: písm\. ({PIS}))?')
ODS=re.compile(rf'(?<![\w§])odstav(?:ec|ce|ci|cem|ců|cům|cích)\s+({CIS})(?: písm\. ({PIS}))?'); PSM=re.compile(rf'(?<!\w)písmen(?:o|a|e|u|em|ech|y)?\s+({PIS})')
JINY=re.compile(r'[^.;]{0,45}?(zákona č|zákona České|zákoníku|řádu|stavebního zákona|vyhlášk|občansk|o rozpočtovém|katastrálního)')
ABC='abcdefghijklmnoprstuvwxyz'                       # písmeno q) nemá § 4 ani § 9 v žádném archivovaném znění
def rozepis(t,cisla):
    if not t: return [None]
    v=[]; prev=None
    for sep,x in re.findall(rf'({SP})?(?:odst\. |písm\. )?({"[0-9]+" if cisla else "[a-z]{1,2}(?=[)])"})',t):
        if sep==' až ': v+=[str(i) for i in range(int(prev)+1,int(x)+1)] if cisla else list(ABC[ABC.index(prev)+1:ABC.index(x)+1])
        else: v.append(x)
        prev=x
    return v
cile_par=lambda m: [(m[1],o,a) for o in rozepis(m[2],True) for a in rozepis(m[3],False)]
nazev=lambda p,o,a: f'§ {p}'+(f' odst. {o}' if o else '')+(f' písm. {a})' if a else '')
radky=[]
for k,i,typ,x in F:
    kde=klic(k)
    if not kde or not x: continue
    def pridej(m,cil,druh):
        okoli=x[max(0,m.start()-60):m.end()+60]
        for c in cil: radky.append([nazev(*kde),i,m.group(0),druh,nazev(*c) if c else '','jiný předpis' if c is None else 'ok' if existuje(*c) else 'NENALEZENO',okoli])
    for m in PAR.finditer(x):
        if x==f'§ {m[1]}' : continue                  # nadpis paragrafu, ne odkaz
        if JINY.match(x[m.end():]) and not re.match(r'\s*tohoto zákona',x[m.end():]): pridej(m,[None],'paragraf')
        else: pridej(m,cile_par(m),'paragraf')
    for m in ODS.finditer(x): pridej(m,[(kde[0],o,a) for o in rozepis(m[1],True) for a in rozepis(m[2],False)],'odstavec')
    for m in PSM.finditer(x): pridej(m,[(kde[0],kde[1],a) for a in rozepis(m[1],False)],'písmeno')
model=[]
for f in ('jadro/CzechPropertyTax.lean','jadro/README.md'):
    for n,r in enumerate((P1.parent/f).read_text('utf8').splitlines(),1):
        for m in PAR.finditer(r):
            for c in cile_par(m): model.append([f,n,m.group(0),nazev(*c),'ok' if existuje(*c) else 'NENALEZENO',r.strip()[:140]])
if __name__=='__main__':
    with open(P1/'odkazy_zakona.csv','w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f,delimiter=';'); w.writerow(['v ustanovení','fragment','odkaz','druh','cíl','stav','okolí']); w.writerows(radky)
    with open(P1/'odkazy_modelu.csv','w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f,delimiter=';'); w.writerow(['soubor','řádek','odkaz','cíl','stav','text']); w.writerows(model)
    print('zákon',Counter((r[3],r[5]) for r in radky)); print('model',Counter(r[4] for r in model)); chyb=[r for r in radky+model if 'NENALEZENO' in r]
    for r in chyb: print('NENALEZENO',r)
    raise SystemExit(bool(chyb))
