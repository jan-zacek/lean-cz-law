"""P1: odkazy uvnitř zákona o zadávání veřejných zakázek a jeho prováděcích předpisů. python -X utf8 odkazy.py <výstupní složka>
Odkazy se čtou z textu: „§ 53 odst. 4“, „§ 81 až 85“, „odstavce 2 písm. b)“. Značky, které k odkazům přidává e-Sbírka, slouží jako druhá,
nezávislá kontrola: do znacky_esbirky.csv se vypíší odkazy, které e-Sbírka vede do jiného než čteného znění nebo nikam.
Odkaz, za kterým následuje jiný předpis („§ 2 zákona o …“), se nepočítá. Poznámky pod čarou a přílohy se nečtou.
V prováděcích předpisech se odkazy se slovem „zákona“ ověřují proti zákonu č. 134/2016 Sb. ve znění od 1. 1. 2027."""
import collections, csv, html, json, re, sys
from pathlib import Path
K=Path(__file__).resolve().parents[3]; out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
ZAKON='134_2016_zneni_2027-01-01'
SOUBORY=['134_2016_zneni_2025-04-03',ZAKON,'172_2016_zneni_2026-01-01','170_2016_zneni_2016-10-01','169_2016_zneni_2018-01-01','260_2016_zneni_2016-10-01','345_2023_zneni_2024-07-01']
cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<sup>.*?</sup>\)?|<[^>]+>','',x or '',flags=re.S))).replace('\xa0',' ').strip()
def cti(jm):
    """Vrátí množinu existujících cest (par_1/odst_2/pism_a) a seznam (cesta, číslo části, text) normativního textu."""
    mam,r=set(),[]
    for f in json.loads(next(K.glob(f'zakony/*/P0/zdroje/{jm}.fragmenty.json')).read_text('utf8')):
        m=re.search(r'/dokument/norma/(?:.*/)?(par_\w+(?:/(?:odst|pism|bod)_\w+)*)(/frag_\d+)?$',f.get('eli') or '')
        if not m: continue
        mam.add(m[1])
        if f['kodTypuFragmentu'] not in ('Paragraf','Nadpis_pod','Nadpis_nad','Nadpis'): r.append((m[1],f['id'],cl(f.get('xhtml'))))
    return mam,r
P=r'\d+[a-z]{0,2}'; O=r'\d+'; A=r'[a-z]{1,2}'; SPOJ=r'(?:a|až|nebo|anebo|či)'
ODST=rf'(?: odst(?:\.|avc\w+|avec) (?P<o>{O})(?P<o2>(?:, {O})*(?: {SPOJ} {O})?)(?![\d.]| (?:%|Kč|dn|prac|měs|let|rok|hod)))?'
PISM=rf'(?: písm(?:\.|en\w+) (?P<a>{A})\)(?P<a2>(?:, {A}\))*(?: {SPOJ} {A}\))?))?'
BOD=r'(?: bod\w* (?P<b>\d+))?'
ABS=re.compile(rf'§ (?P<p>{P}){ODST}{PISM}{BOD}(?P<p2>(?:(?:,| a| až| nebo| anebo| či) (?:§ )?{P}(?! (?:%|Kč|dn|prac|měs|let|rok|hod|odst|písm)|[\d.]|\)))*)')
REL=re.compile(rf'(?<![§\d] )odstav(?:ec|ce|ci|cem|ců|cích|cům) (?P<o>{O})(?P<o2>(?:, {O})*(?: {SPOJ} {O})?)(?![\d.]| (?:%|Kč|dn|prac|měs|let|rok|hod)){PISM}{BOD}')
JINY=re.compile(r'\)?,? ?(?:(?:a|až|nebo) [^.;]{0,40}? )?(?:zákon[au]? (?!o zadávání|\()|zákon[au]? č\.|(?:tohoto |uveden\w+ )?nařízení|vyhlášky|\w+ho zákoníku|\w+ho řádu|zákoníku|správního|trestního|občanského|daňového|insolvenčního|(?:přímo použitelného )?předpisu|směrnice|krizového|kompetenčního|stavebního|\w+ho zákona)')
VYCET=re.compile(r'(?:[ ,]|§|odst\.|písm\.|\d+[a-z]{0,2}\b|[a-z]{1,2}\)|\b(?:a|až|nebo|anebo|či)\b)*')   # zbytek výčtu odkazů před názvem předpisu
rozvin=lambda prvni,zbytek,vzor: [prvni]+re.findall(rf'(?<![\w§]){vzor}(?![\w)])' if vzor!=A else rf'({A})\)',zbytek or '')
souhrn,chyby=[],[]; MAMZ,_=cti(ZAKON)
for jm in SOUBORY:
    mam,r=cti(jm); n=collections.Counter(); vlastni=jm.startswith('134_')
    for c,fid,t in r:
        par=c.split('/')[0]; pouzite=[]
        for m in ABS.finditer(t):
            za=t[m.end():]; za=za[VYCET.match(za).end():][:70]; kam=mam; pouzite.append(m.span())
            if not vlastni and re.match(r'zákona(?! č\.| o (?!zadávání))',za): kam=MAMZ; n['do_zakona']+=1   # „§ 4 odst. 1 zákona“ míří z prováděcího předpisu do zákona
            elif JINY.match(za): n['jiny_predpis']+=1; continue
            cile=[]
            for p in rozvin(m['p'],m['p2'],P):
                z='par_'+p
                if p!=m['p'] or not (m['o'] or m['a']): cile.append(z); continue
                for o in rozvin(m['o'],m['o2'],O) if m['o'] else [None]:
                    zo=z+(f'/odst_{o}' if o else '')
                    if o!=m['o'] or not m['a']: cile.append(zo); continue
                    cile+=[f'{zo}/pism_{a}'+(f'/bod_{m["b"]}' if m['b'] and not m['a2'] else '') for a in rozvin(m['a'],m['a2'],A)]
            if not vlastni and kam is mam and any(x not in mam for x in cile) and re.search(r'zákona o zadávání veřejných zakázek',t[m.end():]): kam=MAMZ; n['do_zakona']+=1   # výčet přerušený slovy
            for x in cile:
                n['odkazu']+=1
                if x not in kam: chyby.append((jm,fid,c,m[0],x,t[:240]))
        for m in REL.finditer(t):                             # „podle odstavce 2 písm. b)“ míří do téhož paragrafu
            if any(a<=m.start()<b for a,b in pouzite) or JINY.match(t[m.end():m.end()+70]): continue
            for o in rozvin(m['o'],m['o2'],O):
                cile=[f'{par}/odst_{o}/pism_{a}' for a in rozvin(m['a'],m['a2'],A)] if m['a'] and o==m['o'] else [f'{par}/odst_{o}']
                for x in cile:
                    n['odkazu']+=1; n['v_paragrafu']+=1
                    if x not in mam: chyby.append((jm,fid,c,m[0],x,t[:240]))
    souhrn.append((jm,n['odkazu'],n['v_paragrafu'],n['do_zakona'],n['jiny_predpis'],sum(1 for x in chyby if x[0]==jm)))
znacky=[]                                                     # druhá kontrola: kam odkaz vede podle e-Sbírky
for jm in SOUBORY:
    for f in json.loads(next(K.glob(f'zakony/*/P0/zdroje/{jm}.fragmenty.json')).read_text('utf8')):
        if '/norma/' not in (f.get('eli') or ''): continue
        zneni=re.search(r'/sb/\d+/\d+/([\d-]+)',f['eli'])[1]; cile={o['odkazBaseId']:(o.get('cil') or {}).get('staleUrl') for o in f.get('odkazyZFragmentu') or []}
        for a in re.finditer(r'<a data-odkaz-id="(\d+)"[^>]*class="int_odkaz"[^>]*>(.*?)</a>',f.get('xhtml') or '',re.S):
            l=cl(a[2]); c=cile.get(int(a[1]))
            if re.fullmatch(r'\d+[a-z]*\)?',l) or (c and f'/{zneni}#' in c): continue
            znacky.append((jm,f['id'],f['eli'].split('/norma/')[1],l,c or 'bez cíle'))
def uloz(jm,h,x):
    with (out/jm).open('w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow(h.split()); w.writerows(x)
uloz('souhrn.csv','soubor odkazu z_toho_v_paragrafu do_zakona jiny_predpis bez_cile',souhrn); uloz('bez_cile.csv','soubor fragment kde odkaz hledano text',chyby); uloz('znacky_esbirky.csv','soubor fragment kde odkaz cil_podle_esbirky',znacky)
if __name__=='__main__':
    for s in souhrn: print(*s)
    if '-v' in sys.argv: [print(' ',*c,sep=' | ') for c in chyby]
