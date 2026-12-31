"""Ověří otisky úředních textů a citáty, na kterých stojí nálezy. python -X utf8 zakony/citaty.py
Nálezy jsou v zakony/<zákon>/P1/nalezy.csv, texty v zakony/<zákon>/P0/zdroje. Způsoby kontroly:
obsahuje = fragment obsahuje citát, neobsahuje = fragment citát nemá, xhtml = totéž ve zdrojovém zápisu e-Sbírky, paragraf_je / paragraf_chybi = znění má, nebo nemá daný paragraf."""
import csv, hashlib, html, json, re
from pathlib import Path
Z=Path(__file__).resolve().parent; tab=lambda p: list(csv.DictReader(p.read_text('utf-8-sig').splitlines(),delimiter=';'))
cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or ''))).strip()
soubory,otisku={},0
for m in sorted(Z.glob('*/P0/manifest.csv')):
    for r in tab(m):
        p=m.parent/'zdroje'/r['soubor']
        if not p.exists(): continue
        if hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']: raise SystemExit(f'Nesedí otisk {p}')
        soubory[p.name]=p; otisku+=1
nacteno={}
def text(n):
    """Vrátí {fragment: (text, xhtml)}. Prostý text má jediný fragment ''."""
    if n not in nacteno:
        t=soubory[n].read_text('utf8')
        if n.endswith('.jsonl'): d={str(x['fragmentId']):(cl(x['text']),x['xhtml'] or '') for x in map(json.loads,t.splitlines())}
        elif n.endswith('.json'): d={str(x['id']):(cl(x.get('xhtml')),x.get('xhtml') or '') for x in (lambda j: j if isinstance(j,list) else j['seznam'])(json.loads(t))}
        else: d={'':(re.sub(r'\s+',' ',re.sub('\u00ad\\s*','',t)),'')}
        nacteno[n]=d
    return nacteno[n]
celkem=0
for s in sorted(Z.glob('*/P1/nalezy.csv')):
    for r in tab(s):
        d,q,kde=text(r['soubor']),r['text'],f"{s.parts[-3]} {r['nalez']}: {r['soubor']} {r['fragment']}"
        if r['zpusob']=='obsahuje': ok=q in d[r['fragment']][0]
        elif r['zpusob']=='neobsahuje': ok=q not in d[r['fragment']][0]
        elif r['zpusob']=='xhtml': ok=q in d[r['fragment']][1]
        elif r['zpusob'] in ('paragraf_je','paragraf_chybi'): ok=any(t==q for t,_ in d.values())==(r['zpusob']=='paragraf_je')
        else: raise SystemExit('Neznámý způsob '+r['zpusob'])
        if not ok: raise SystemExit(f'Neplatí {kde}: {r["zpusob"]} „{q}“')
        celkem+=1
print(f'OK {otisku} otisků, {celkem} citátů')
