"""P1: míří odkaz po přečíslování pořád na stejné ustanovení?

python -X utf8 precislovani.py [výstupní složka]

Když novela vloží nebo zruší odstavec, písmeno či bod, následující se přečíslují („Dosavadní body 5 až 34 se označují
jako body 6 až 35“). Odkaz, který na ně míří, se musí změnit ve stejný den. Skript najde odkazy na přečíslovaná místa,
jejichž vlastní text se v tom znění nezměnil. Takový odkaz existuje, ale ukazuje na jiné ustanovení než dřív.
Pracuje jen s odkazy, ke kterým e-Sbírka uvádí cíl."""
import csv, html, json, re, sys
from pathlib import Path
TU=Path(__file__).resolve().parent; KOREN=TU.parents[2]; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else TU; VEN.mkdir(parents=True,exist_ok=True)
def holy(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or '')).replace('\xa0',' ')).strip()
def nacti(p): return json.loads(p.read_text('utf8'))
NOV=nacti(KOREN/'zakony/215-2026-novela-stavebniho-zakona/P0/zdroje/215_2026_vyhlasene.fragmenty.json')
PORADI=['2026-06-11','2026-12-01','2027-01-01','2028-01-01']
Z={d:{f['id']:f for f in nacti(TU.parent/f'P0/zdroje/283_2021_zneni_{d}.fragmenty.json')} for d in PORADI}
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
ABC='abcdefghijklmnopqrstuvwxyz'
def rada(a,b,spoj):
    if spoj!='až': return [x for x in (a,b) if x]
    if a.isdigit(): return [str(i) for i in range(int(a),int(b)+1)]
    return list(ABC[ABC.index(a):ABC.index(b)+1])
DRUH={'odstav':'odst','písmen':'pism','bod':'bod'}
body={}
for f in NOV:
    m=re.search(r'/cast_1/cl_1/bod_(\d+)(/.*)?$',f['eli'])
    if m: body.setdefault(int(m[1]),[]).append(holy(f.get('xhtml')))
radky=[]; cteni=[]; zmen=0
for n,casti in body.items():
    T=casti[0]; h=re.match(r'\d+\. V (?:§ (\d+[a-z]*)|příloze č\. (\d+))(?: odst\. (\d+))?(?: písm\. ([a-z]+)\))?',T)
    for c in casti[1:]:
        m=re.match(r'Dosavadní (odstav|písmen|bod)\w* ([0-9a-z]+)\)?(?: (až|a) ([0-9a-z]+)\)?)? se označuj\w+ jako \w+ ([0-9a-z]+)\)?(?: (až|a) ([0-9a-z]+)\)?)?',c)
        if not m or not h: continue
        zmen+=1; druh=DRUH[m[1]]; stare=rada(m[2],m[4],m[3]); nove=rada(m[5],m[7],m[6]); d=od(n); pred=PORADI[PORADI.index(d)-1]
        kont=('par_'+h[1] if h[1] else 'pril_'+h[2])+(f'-odst_{h[3]}' if h[3] and druh!='odst' else '')+(f'-pism_{h[4]}' if h[4] and druh=='bod' else '')
        dotcene={f'{kont}-{druh}_{x}' for x in stare+nove}
        for f in Z[d].values():
            for o in f['odkazyZFragmentu']:
                k=o['cil'].get('staleUrl','').partition('#')[2]
                if not k or '/sb/2021/283/' not in o['cil']['staleUrl']: continue
                zasah=[x for x in dotcene if k==x or k.startswith(x+'-') or k.startswith(x+'$')]
                if not zasah: continue
                stary=Z[pred].get(f['id'])
                if stary is None or holy(stary.get('xhtml'))!=holy(f.get('xhtml')): continue     # odkazující text se v tomto znění měnil
                popis={a[1]:holy(a[2]) for a in re.finditer(r'<a data-odkaz-id="(\d+)"[^>]*>(.*?)</a>',f.get('xhtml') or '')}.get(str(o['odkazBaseId']),'')
                radky.append((d,n,re.sub(r' zákona č\..*','',f['zkracenaCitace']),popis,k,c[:90]))
        # Druhé čtení z prostého textu: zachytí i odkazy, ke kterým e-Sbírka cíl neuvádí.
        kde=f'§ {h[1]}' if h[1] else f'přílo[hz]\\w* č\\. {h[2]}'; vnitrni='/par_'+h[1] if h[1] else '/pril_'+h[2]
        zn={'odst':r'odst(?:\.|av\w+) ','pism':r'písm(?:\.|en\w+) ','bod':r'bod\w* '}[druh]
        upres=(rf'odst(?:\.|av\w+) {h[3]}\b[^§;]{{0,12}}' if h[3] and druh!='odst' else '')+(rf'písm\. {h[4]}\)[^§;]{{0,6}}' if h[4] and druh=='bod' else '')
        for f in Z[d].values():
            stary=Z[pred].get(f['id']); T2=holy(f.get('xhtml'))
            if stary is None or holy(stary.get('xhtml'))!=T2 or '/poznamkypodcarou' in f['eli']: continue
            uvnitr=re.search(vnitrni+r'(/|$)',f['eli'].replace('/priloha_','/pril_')) is not None
            mez=90 if h[2] else 25
            vzory=[rf'{kde}\b[^§;]{{0,{mez}}}?{upres}{zn}([^§;]{{0,70}})']+([rf'{upres}{zn}([^§;]{{0,70}})(?: této přílohy| tohoto paragrafu)?'] if uvnitr else [rf'{upres}{zn}([^§;]{{0,70}}?) (?:této )?{kde}'] if h[2] else [])
            for vz in vzory:
                for m in re.finditer(vz,T2):
                    if not uvnitr and h[1] and re.match(r' (?:odst\. \d+ )?(?:písm\. \w+\) )?(?:zákona|vyhlášky|nařízení|\w+ho zákona|\w+ího zákona|\w+ zákoníku|\w+ řádu)',T2[m.end():]): continue
                    if uvnitr and h[2] is None and re.search(r'§ \d+[a-z]*[^§;]{0,25}$',T2[:m.start()]) and not re.search(rf'§ {h[1]}\b[^§;]{{0,25}}$',T2[:m.start()]): continue
                    kus=re.split(r' (?:písm|bod|odst|a v |nebo v |tohoto|této|k tomuto)',m[1])[0] if druh!='bod' else re.split(r' (?:písm|odst|a v |nebo v |tohoto|této|k tomuto)',m[1])[0]
                    tok=set(re.findall(r'\b([a-z]{1,2})\)',kus)) if druh=='pism' else set(re.findall(r'\b(\d+)\b',kus))
                    if ' až ' in kus and len(tok)>=2:
                        a,b=sorted(tok,key=lambda x:(len(x),x))[0],sorted(tok,key=lambda x:(len(x),x))[-1]
                        tok|=set(rada(a,b,'až')) if (a.isdigit() or (len(a)==len(b)==1)) else set()
                    if tok & set(stare+nove): cteni.append((d,n,re.sub(r' zákona č\..*','',f['zkracenaCitace']),m[0][:110],kont+'-'+druh+'_'+'+'.join(sorted(tok & set(stare+nove),key=lambda x:(len(x),x))),c[:90]))
znam={(r[0],r[2],r[4].rsplit('-',1)[0]) for r in radky}; radky=sorted(set(radky)|{r for r in set(cteni) if (r[0],r[2],r[4].rsplit('-',1)[0]) not in znam})
with (VEN/'precislovani.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow('zneni bod_novely odkazuje odkaz cil precislovani'.split()); w.writerows(radky)
S=dict(precislovani=zmen,odkazu_na_precislovana_mista_beze_zmeny=len(radky),podle_zneni={d:sum(r[0]==d for r in radky) for d in PORADI[1:]})
(VEN/'precislovani.json').write_text(json.dumps(S,ensure_ascii=False,indent=1,sort_keys=True)+'\n',encoding='utf8'); print(S)
P=TU/'precislovani_posouzeni.csv'; pos={(r['zneni'],r['odkazuje'],r['odkaz']) for r in csv.DictReader(P.read_text('utf-8-sig').splitlines(),delimiter=';')} if P.exists() else set()
bez=[r for r in radky if (r[0],r[2],r[3]) not in pos]
for r in bez[:80]: print('NEPOSOUZENO',r)
if bez: raise SystemExit(f'{len(bez)} odkazů na přečíslovaná místa není posouzeno')
