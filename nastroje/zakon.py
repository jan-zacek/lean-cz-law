"""Čtení archivovaných zákonů: přesné znění, hledání, odkazy a nálezy. Jen standardní knihovna, nic nestahuje ani nemění.

python -X utf8 nastroje/zakon.py seznam
python -X utf8 nastroje/zakon.py hledej "spoluvlastn podíl"                        v kterém zákoně se o tom píše
python -X utf8 nastroje/zakon.py hledej "spoluvlastn podíl" --zakon 338            ustanovení jednoho zákona
python -X utf8 nastroje/zakon.py hledej "§ 11a odst. 2" --presne --zakon 338       slova přesně za sebou
python -X utf8 nastroje/zakon.py text "§ 11a odst. 2" --zakon 338 [--zneni 2026]
python -X utf8 nastroje/zakon.py text "čl. 7 odst. 1" --zakon eu-2024              nařízení EU a novely mají články
python -X utf8 nastroje/zakon.py porovnej "§ 11" --zakon 338 --zneni 2026           starší znění proti nejnovějšímu, jiné zvolí --proti
python -X utf8 nastroje/zakon.py souvislosti "§ 11a" --zakon 338

Hledá se bez ohledu na velikost písmen a diakritiku, víc slov musí být ve stejném ustanovení. Kvůli skloňování zadávejte kmen slova.
Zákon vybírá --zakon, stačí začátek názvu složky. Příkaz seznam vypíše všechny."""
import argparse, csv, datetime, difflib, html, json, re, sys, unicodedata
try: import fitz                                        # PyMuPDF je nepovinné, bez něj se nečtou jen předlohy v PDF
except ImportError: fitz=None
from pathlib import Path
KOREN=Path(__file__).resolve().parents[1]
def konec(t): raise SystemExit('CHYBA: '+t)
def bez(t): return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))
def cisti(x):
    x=re.sub(r'\s+',' ',x or ''); x=re.sub(r'</t[dh]>\s*<t[dh][^>]*>',' | ',x); x=re.sub(r'</tr>','\n',x)
    x=re.sub(r'<sup>2</sup>','²',x); x=re.sub(r'<sup>([^<]+)</sup>',r'^\1',x)
    return re.sub(r'[ \xa0]+',' ',re.sub(r' *\n *','\n',html.unescape(re.sub(r'<[^>]+>','',x)))).strip()
def zakon(jmeno):
    vse=[p for p in sorted((KOREN/'zakony').iterdir()) if (p/'P0/manifest.csv').exists()]; k=bez(jmeno or '').replace('/','-')
    v=[p for p in vse if p.name.startswith(k)] or [p for p in vse if k in bez(p.name)]
    if len(v)!=1: konec(('žádný zákon neodpovídá, k dispozici jsou' if not v else 'vyberte zákon parametrem --zakon')+': '+', '.join(p.name for p in v or vse))
    return v[0]
def tabulka(p,od=';'): return list(csv.DictReader(p.read_text('utf-8-sig').splitlines(),delimiter=od)) if p.exists() else []
def soubory(z): return [x for x in tabulka(z/'P0/manifest.csv') if re.search(r'\.fragmenty.*\.json$|\.jsonl$|^CELEX.*\.txt$'+(r'|\.pdf$' if fitz else ''),x['soubor']) and (z/'P0/zdroje'/x['soubor']).exists()]
def vlastni(z): return 'CELEX' if z.name.startswith('eu-') else '_'.join(z.name.split('-')[:2])+'_'
def vyber(z,predpis,zneni,tise=False):
    f=[x for x in soubory(z) if x['soubor'].startswith(predpis or vlastni(z))]
    f=[x for x in f if x['soubor'].split('.')[0]==predpis] or f
    if zneni: f=[x for x in f if zneni in x['soubor'] or zneni in x['zneni']]
    if not f: konec('v archivu není. K dispozici: '+', '.join(x['soubor'].split('.')[0] for x in soubory(z)))
    datum=lambda x: max(re.findall(r'\d{4}-\d\d(?:-\d\d)?',x['zneni'].split(';')[0]+' '+x['soubor']),default='')
    x=max(f,key=datum); dalsi=[q['soubor'].split('.')[0] for q in f if q is not x]          # bez --zneni nejnovější znění v archivu
    if dalsi and not zneni and not tise: print('Další znění v archivu (--zneni): '+', '.join(dalsi))
    dnes=datetime.date.today().isoformat()
    if not tise and datum(x)>dnes:                          # budoucí znění: upozornit a nabídnout to, které platí teď
        plati=max((q for q in f if ''<datum(q)<=dnes),key=datum,default=None)
        print(f'POZOR: toto znění platí až od {datum(x)}, dnes je {dnes}.'+(f' Dnešní znění: --zneni {plati["soubor"].split(".")[0].rsplit("_",1)[-1]}' if plati and not zneni else ''))
    return x
def radky(t):                                           # text po řádcích JSON: místo v zákoně plyne z hloubky a označení
    zas,r=[],[]
    for f in map(json.loads,t.splitlines()):
        h,typ,s=f['hloubka'],f['typ'],cisti(f.get('xhtml') or f.get('text')); c=s.lstrip('„ '); seg=None
        if typ in ('PPC','Poznamka'): r+=[dict(cesta='poznámka pod čarou',typ=typ,text=s,url='')] if s else []; continue
        while zas and zas[-1][0]>=h: zas.pop()
        for druh,vzor,zn in (('Paragraf',r'§\s*(\d+[a-z]*)','par_'),('Clanek',r'Čl\.\s*([IVXLC]+|\d+)','cl_'),('Odstavec_Dc',r'\((\d+[a-z]?)\)','odst_'),('Pismeno_Lb',r'([a-z]{1,2})\)','pism_'),('Bod_Dd',r'(\d+)[.)]','bod_')):
            m=re.match(vzor,c) if typ==druh else None
            if m: seg=zn+m[1].lower()
        if seg and typ=='Paragraf' and not any(q[1].startswith('cl_') for q in zas): zas=[]
        if typ in ('Hlavicka_priloha','Block_Prechodne_Ustanoveni_Nov'): zas=[q for q in zas if q[1].startswith('cl_')]; seg=s.lower() or 'přechodná ustanovení'
        if seg: zas.append((h,seg))
        cesta='/'.join(q[1] for q in zas)
        if s: r.append(dict(cesta=cesta if seg else cesta+'/frag_0' if cesta else s[:60],typ=typ,text=s,url='',vlastni=bool(seg)))
    return r
def clanky(t):                                          # nařízení EU z PDF: články, odstavce a písmena podle začátků řádků
    t=re.sub(r'(?m)^(?:▼.*|\x0c.*|.{0,3}0\d{4}R\d+ — .*)$','',t); t=re.sub(r'\xad\s*\n|(?<=[a-zá-ž])-\n(?=[a-zá-ž])','',t); cl=od=pi=None; r=[]
    for l in (q.strip() for q in t.split('\n')):
        if not l: continue
        if m:=re.fullmatch(r'Článek (\d+)',l): cl,od,pi=m[1],0,''; r.append(dict(cesta='cl_'+cl,typ='Clanek',text='Článek '+cl,url='',vlastni=True)); continue
        if re.match(r'KAPITOLA|PŘÍLOHA',l): cl=None
        z0='cl_'+cl if cl else 'mimo články'
        if cl and (m:=re.match(r'(\d+)\.(?:\s|$)',l)) and int(m[1])==od+1: od+=1; pi=''; k=f'{z0}/odst_{od}'
        elif cl and (m:=re.match(r'([a-z])\)\s',l)) and (m[1]=='a' or pi and ord(m[1])==ord(pi)+1): pi=m[1]; k=z0+(f'/odst_{od}' if od else '')+'/pism_'+pi
        elif r and r[-1]['typ']!='Clanek' and r[-1]['cesta'].split('/')[0]==z0: r[-1]['text']+=' '+l; continue
        else: k=z0+'/frag_0' if cl else z0
        r.append(dict(cesta=k,typ='Text',text=l,url='',vlastni='frag' not in k))
    return r
def nacti(z,x):
    r=[]
    if x['soubor'].endswith('.pdf'):                      # stránky po odstavcích, hodí se jen pro hledej
        for i,s in enumerate(fitz.open(z/'P0/zdroje'/x['soubor']),1): r+=[dict(cesta=f'strana {i}',typ='PDF',text=re.sub(r'\s+',' ',b[4].replace('\xad\n','')).strip(),url='') for b in s.get_text('blocks') if b[4].strip()]
        return r
    t=(z/'P0/zdroje'/x['soubor']).read_text('utf8')
    if x['soubor'].endswith('.jsonl'): return radky(t)
    if x['soubor'].endswith('.txt'): return clanky(t)
    j=json.loads(t)
    for f in j if isinstance(j,list) else j['seznam']:
        k=re.sub(r'^.*?/dokument/','',f['eli'] or ''); m=re.search(r'(par_.*)$',k); t=cisti(f.get('xhtml'))
        if t: r.append(dict(cesta=m[1] if m else k,typ=f['kodTypuFragmentu'],text=t,url=f.get('staleUrl') or ''))
    return r
UST=re.compile(r'(§|čl\.?)\s*(\d+[a-z]{0,2}|[ivxlc]+)(?:\s*odst\.?\s*(\d+[a-z]?))?(?:\s*písm\.?\s*([a-z]{1,2})\)?)?(?:\s*bod\w*\s*(\d+))?\s*$')
def cesta(u):
    m=UST.match(u.strip().lower())
    if not m: konec(f'nerozumím „{u}“, zadejte jedno ustanovení, například "§ 11a odst. 2 písm. b)" nebo "čl. 7 odst. 1"')
    s,p,o,a,b=m.groups()
    return ('par_' if s=='§' else 'cl_')+p+(f'/odst_{o}' if o else '')+(f'/pism_{a}' if a else '')+(f'/bod_{b}' if b else '')
def nazev(c):
    v=[]
    for s in c.split('/'):
        if s.startswith('frag_'): continue
        m=re.fullmatch(r'(par|cl|odst|pism|bod)_(\w+)',s)
        if not m: return c
        v.append(dict(par=f'§ {m[2]}',cl='čl. '+(m[2] if m[2][0].isdigit() else m[2].upper()),odst=f'odst. {m[2]}',pism=f'písm. {m[2]})',bod=f'bod {m[2]}')[m[1]])
    return ' '.join(v)
def hlavicka(z,x): print(f'Předpis {x["predpis"]}, znění: {x["zneni"]}, archiv z {x["stazeno"]}\nSoubor: {(z/"P0/zdroje"/x["soubor"]).relative_to(KOREN).as_posix()}\n')
def odsad(f): return '  '*(f['cesta'].count('/') if '/frag_' not in f['cesta'] else 0)
def text(z,a):
    x=vyber(z,a.predpis,a.zneni); c=cesta(a.co); hlavicka(z,x); F=nacti(z,x); par=c.split('/')[0]
    def patri(k): return [f for f in F if f'/{k}/' in f'/{f["cesta"]}/']
    v=patri(c)
    if not v and '/pism_' in c and '/odst_' not in c: c=c.replace('/pism_','/odst_1/pism_'); v=patri(c)
    if not v and c==par+'/odst_1' and patri(par) and not any('/odst_' in f['cesta'] for f in patri(par)): c=par; v=patri(c); print(f'{nazev(par)} nemá číslované odstavce, vypisuji ho celý.\n')
    if not v and re.search(r'/pism_[a-z]+$',c):          # písmena v tabulkách sazeb nejsou samostatné části textu
        rod,pis=c.rsplit('/pism_',1)
        for f in F:
            if f['typ']=='Tabulka' and f['cesta'].startswith(rod+'/'): v+=[dict(f,cesta=c,text=r) for r in f['text'].split('\n') if r.startswith(pis+')')]
    if not v:
        ma=list(dict.fromkeys(nazev(f['cesta']) for f in patri(par) if re.search(r'/(odst|pism)_\w+$',f['cesta']) and f['cesta'].count('/')==1))
        konec(f'{nazev(c)} v tomto znění není.'+(f' {nazev(par)} obsahuje: '+', '.join(ma)+'.' if ma else f' {nazev(par)} je bez odstavců.' if patri(par) else ''))
    kolik=sum(1 for f in v if f.get('vlastni') and f'/{f["cesta"]}'.endswith('/'+c))
    if kolik>1: print(f'Pozor: označení {nazev(c)} je v textu {kolik}×, vypisuji všechny výskyty.\n')
    casti=v[0]['cesta'].split('/'); nad={'/'.join(casti[:i]) for i in range(1,len(casti))}
    for f in F:                                         # nadpis paragrafu a úvodní věty, bez kterých písmeno nedává smysl
        if f in v: break
        if f['cesta'] in nad or (f['typ'].startswith('Nadpis') and casti[0].startswith('par_') and f['cesta'].startswith(casti[0]+'/')): print(odsad(f)+f['text']+('' if f['typ'].startswith(('Nadpis','Paragraf','Clanek')) else '   [uvozující text]'))
    for f in v: print(odsad(f)+f['text'].replace('\n','\n'+odsad(f)))
    u=v[0]['cesta']; odkaz='https://e-sbirka.gov.cz'+v[0]['url'] if v[0]['url'] else x['zdroj'] if u.startswith('cl_') else x['zdroj']+'#'+re.sub('/frag_.*','',u).replace('/','-')
    print(f'\nCitace: {nazev(u if kolik==1 else c)}, předpis {x["predpis"]}\nOdkaz: {odkaz}')
def hledej(z,a):
    s=[bez(a.co)] if a.presne else bez(a.co).split()
    if z is None:                                       # bez --zakon jen přehled, kde se o věci píše
        print('Počet ustanovení v nejnovějším archivovaném znění, podrobnosti ukáže --zakon:'); n=0
        for p in sorted((KOREN/'zakony').iterdir()):
            if (p/'P0/manifest.csv').exists() and soubory(p):
                x=vyber(p,None,None,True); k=sum(all(w in bez(f['text']) for w in s) for f in nacti(p,x)); n+=k
                if k: print(f'  {p.name}: {k}')
        print('' if n else '  nic. Zkuste kratší kmen slova nebo synonymum.'); return
    x=vyber(z,a.predpis,a.zneni); hlavicka(z,x); v=[f for f in nacti(z,x) if all(w in bez(f['text']) for w in s)]
    print(f'Nalezeno ustanovení: {len(v)}'+(f', zobrazeno {a.max}' if len(v)>a.max else ''))
    if not v and not a.predpis:
        for y in soubory(z):
            if y['soubor'].startswith(vlastni(z)): continue
            k=sum(all(w in bez(f['text']) for w in s) for f in nacti(z,y))
            if k: print(f'  jinde v archivu: {y["soubor"].split(".")[0]} ({k}×), zadejte --predpis')
        print('Zkuste kratší kmen slova nebo synonymum. Že zákon slovo nepoužívá, ještě neznamená, že věc neupravuje.')
    for f in v[:a.max]:
        if f['text'].count('\n')>15:                       # velká tabulka: hlavička a jen řádky, které odpovídají
            l=f['text'].split('\n'); q=[y for y in l[1:] if all(w in bez(y) for w in s)]
            if q: print(f'\n{nazev(f["cesta"])} (tabulka, odpovídá {len(q)} řádků)\n  '+'\n  '.join([l[0][:900]]+q[:a.max])); continue
        t=f['text'].replace('\n',' / '); i=bez(t).find(s[0]); od=max(0,i-150) if len(t)>420 else 0
        print(f'\n{nazev(f["cesta"])}\n  '+('…' if od else '')+t[od:od+420]+('…' if len(t)>od+420 else ''))
def porovnej(z,a):
    if not a.zneni: konec('zadejte starší znění parametrem --zneni, dostupná vypíše seznam')
    A,B=vyber(z,a.predpis,a.zneni,True),vyber(z,a.predpis,a.proti,True); c=cesta(a.co) if a.co else ''
    if A is B: konec('obě znění jsou stejná, druhé zvolte parametrem --proti')
    def casti(x):
        r={}
        for f in nacti(z,x):
            k=re.sub(r'/frag_\w+','/text',f['cesta'])
            if re.match('par_|cl_',k) and (not c or f'{k}/'.startswith(c+'/')): r.setdefault(k,[]).append(f['text'])
        return r
    p,q=casti(A),casti(B); jm=lambda k: nazev(k.replace('/text',''))+(' (nadpis nebo text)' if k.endswith('/text') else '')
    print(f'Předpis {A["predpis"]}\nStarší: {A["zneni"]} ({A["soubor"].split(".")[0]})\nNovější: {B["zneni"]} ({B["soubor"].split(".")[0]})\n')
    if c and not p and not q: konec(f'{nazev(c)} není ani v jednom znění.')
    zmena=[k for k in dict.fromkeys([*q,*p]) if p.get(k)!=q.get(k)]
    if not zmena: print('Text je v obou zněních stejný.'); return
    print(f'Rozdílných míst: {len(zmena)}'+(f', zobrazeno {a.max}, víc ukáže --max' if len(zmena)>a.max else ''))
    for k in zmena[:a.max]:
        s,n=p.get(k),q.get(k); spolu=[t for t in s or [] if t in (n or [])]
        for t in spolu: s=[*s]; n=[*n]; s.remove(t); n.remove(t)
        print(f'\n{jm(k)}: '+('NOVÉ' if not p.get(k) else 'V NOVĚJŠÍM ZNĚNÍ NENÍ' if not q.get(k) else 'ZMĚNA'))
        for t in s or []: print('  - '+t.replace('\n',' / '))
        for t in n or []: print('  + '+t.replace('\n',' / '))
    print('\nPorovnává se podle čísla ustanovení. Při přečíslování se stejný text ukáže na dvou místech.')
def rozsah(t):                                          # "§ 12a, 12e" nebo "§ 18–19b" -> porovnání jen podle čísla paragrafu
    r=lambda q:(int(re.match(r'\d+',q)[0]),re.sub(r'^\d+','',q)); v=[]
    t=re.sub(r'odst\. \d+(?:(?:–|, | a )\d+(?![a-z\d]))*|písm\. [a-z]+\)','',t)
    for m in re.finditer(r'(\d+[a-z]{0,2})(?:–(\d+[a-z]{0,2}))?',t): v.append((r(m[1]),r(m[2] or m[1])))
    return v
def souvislosti(z,a):
    c=cesta(a.co); c=c.replace('/pism_','/odst_1/pism_') if '/odst_' not in c and (z/'P1/odkazy_zakona.csv').exists() else c; n=nazev(c); par=nazev(c.split('/')[0]); uvnitr=lambda q: q==n or re.match(re.escape(n)+r'(?![\da-z])',q or '')
    o=tabulka(z/'P1/odkazy_zakona.csv')
    if not o: print(f'Mapu odkazů tento zákon nemá. Kdo na ustanovení odkazuje, najde: hledej "{n}" --presne --zakon {z.name}')
    ven=dict.fromkeys(f'{x["v ustanovení"]} → {x["cíl"] or x["odkaz"]+" (jiný předpis)"}' for x in o if uvnitr(x['v ustanovení'])); dov=dict.fromkeys(f'{x["v ustanovení"]} → {x["cíl"]}' for x in o if uvnitr(x['cíl']) and not uvnitr(x['v ustanovení']))
    for h,s in ((f'{n} odkazuje na',ven),(f'Na {n} odkazuje',dov)) if o else (): print(h+':',*(['  '+q for q in s] or ['  nic']),sep='\n')
    k=(int(re.search(r'\d+',par)[0]),re.sub(r'^\D*\d+','',par)) if re.search(r'\d',par) else (0,'')
    pok=[x for x in tabulka(z/'P2/pokryti.csv') if any(i<=k<=j for i,j in rozsah(x['ustanovení']))]
    if (z/'P2/pokryti.csv').exists(): print(f'\nCo s {par} dělá výpočetní model:',*([f'  {x["ustanovení"]}: {x["obsah"]} – {x["stav v jádru"]}'+(f' ({x["poznámka"]})' if x['poznámka'] else '') for x in pok] or ['  neuvedeno']),sep='\n')
    t=(z/'README.md').read_text('utf8') if (z/'README.md').exists() else ''; hled=re.compile(r'§ (?:\d+[a-z]*(?: odst\. \d+)?(?: písm\. [a-z]+\))?(?:, | a | až | nebo ))*'+re.escape(par[2:])+r'(?![\da-z])' if par[0]=='§' else re.escape(par)+r'(?![\da-z])')
    nalezy=lambda t:[re.sub(r'\s+',' ',b)[:1800] for b in re.split(r'\n(?=### |## |\| N\d)',t) if re.match(r'(### N\d|\| N\d)',b) and hled.search(b)]; nal=nalezy(t)
    print(f'\nNálezy, které zmiňují {par}:',*(['  '+b for b in nal] or ['  žádné']),sep='\n')
    cizi=[f'{p.name}: '+', '.join(re.search(r'N\d+',b)[0] for b in v) for p in sorted((KOREN/'zakony').iterdir()) if p!=z and (p/'README.md').exists() and (v:=nalezy((p/'README.md').read_text('utf8')))]
    if cizi: print(f'\nOznačení {par} zmiňují i nálezy k jiným zákonům (ověřte, o který zákon v nich jde):',*('  '+q for q in cizi),sep='\n')
    sit=[p for p in sorted((KOREN/'situace').glob('*/README.md')) if z.name in p.read_text('utf8')]
    if sit: print('\nS předpisem pracují životní situace: '+', '.join(p.parent.relative_to(KOREN).as_posix() for p in sit))
    zm=[x for q in sorted((z/'P1').glob('zmeny_*.csv'))[-1:] for x in tabulka(q) if '/'+c.split('/')[0]+'/' in x['fragment']+'/']
    if zm: print(f'\nPoslední novela mění: '+', '.join(nazev(re.search(r'par_.*',x['fragment'])[0])+f' ({x["druh"]})' for x in zm))
def seznam(z,a):
    for p in sorted((KOREN/'zakony').iterdir()):
        if not (p/'P0/manifest.csv').exists(): continue
        print(p.name)
        for x in tabulka(p/'P0/manifest.csv'):
            if '.meta.' in x['soubor']: continue
            d='text a hledání' if x in soubory(p) else ('jen soubor' if fitz or not x['soubor'].endswith('.pdf') else 'PDF, hledání potřebuje knihovnu pymupdf') if (p/'P0/zdroje'/x['soubor']).exists() else 'není v repozitáři'
            print(f'  {x["soubor"].split(".")[0]}: {x["predpis"]}, {x["zneni"]}, {x["role"]} [{d}]')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('prikaz',choices=['seznam','text','hledej','porovnej','souvislosti']); p.add_argument('co',nargs='*'); p.add_argument('--zakon'); p.add_argument('--zneni'); p.add_argument('--proti'); p.add_argument('--predpis'); p.add_argument('--max',type=int,default=15); p.add_argument('--presne',action='store_true')
    a=p.parse_args(); a.co=' '.join(a.co); sys.stdout.reconfigure(encoding='utf8')
    if a.prikaz not in ('seznam','porovnej') and not a.co: konec('chybí ustanovení nebo hledaný výraz')
    dict(seznam=seznam,text=text,porovnej=porovnej,hledej=hledej,souvislosti=souvislosti)[a.prikaz](None if a.prikaz=='seznam' or (a.prikaz=='hledej' and not a.zakon) else zakon(a.zakon),a)
