"""P1: vnitřní odkazy rozpočtových zákonů v nejnovějším archivovaném znění. python -X utf8 odkazy.py <výstupní složka>
Čte kotvy, které k odkazům přidává e-Sbírka, a ověřuje, že ustanovení v tomtéž znění existuje. Odkazy do jiných zákonů nekontroluje."""
import collections, csv, html, json, re, sys
from pathlib import Path
K=Path(__file__).resolve().parents[3]; out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
SOUBORY=['23_2017_zneni_2026-08-29','243_2000_zneni_2026-08-29','218_2000_zneni_2027-01-01','250_2000_zneni_2027-01-01','90_1995_zneni_2026-09-15']
cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or ''))).strip()
CAST=re.compile(r'(?:§ (?P<p>\d+[a-z]*))?(?:(?:^| )odst(?:\.|avc\w*|av\w*) (?P<o>\d+[a-z]?))?(?:(?:^| )písm(?:\.|en\w*) (?P<a>[a-z]{1,2})\))?(?:(?:^| )bod\w* (?P<b>\d+))?',re.I)
def cti(jm):
    zas,mam,r=[],set(),[]
    for f in map(json.loads,next(K.glob(f'zakony/*/P0/zdroje/{jm}.jsonl')).read_text('utf8').splitlines()):
        t=f['text']; typ=f['typ']; h=f['hloubka']
        while zas and zas[-1][0]>=h: zas.pop()
        for druh,vzor,k in (('Paragraf',r'§ (\d+[a-z]*)$','p'),('Odstavec_Dc',r'\((\d+[a-z]?)\)','o'),('Pismeno_Lb',r'([a-z]{1,2})\)','a'),('Bod_Dd',r'(\d+)\.','b')):
            m=re.match(vzor,t) if typ==druh else None
            if m:
                if k=='p': zas=[]
                zas.append((h,k,m[1]))
        if typ=='PPC' and (m:=re.match(r'(\d+[a-z]*)\)',t)): mam.add(('ppc',m[1]))
        d={k:v for _,k,v in zas}; mam.add(tuple(d.get(k,'') for k in 'poab')); r.append((f,d))
    return mam,r
souhrn,chyby,nejasne=[],[],[]
for jm in SOUBORY:
    mam,r=cti(jm); n=collections.Counter()
    for f,d in r:
        posl={}
        for a in re.finditer(r'<a [^>]*class="int_odkaz"[^>]*>(.*?)</a>',f['xhtml'] or '',re.S):
            l=cl(a[1]); n['odkazu']+=1
            if m:=re.fullmatch(r'(\d+[a-z]*)\)',l):
                n['poznamky']+=1
                if ('ppc',m[1]) not in mam: chyby.append((jm,f['fragmentId'],l,'poznámka chybí',f['text'][:200]))
                continue
            m=CAST.match(l); c={k:v for k,v in m.groupdict().items() if v}
            if not c:                       # holé číslo nebo písmeno pokračuje v předchozím odkazu
                q=re.match(r'(\d+[a-z]*)\b\.?$|([a-z]{1,2})\)$',l)
                if q and posl:              # „§ 12 a 13“ míří na paragraf, „odst. 1 a 4“ na odstavec
                    k='a' if q[2] else max((x for x in 'pob' if x in posl),key='poab'.index); c={x:posl[x] for x in 'poab' if x in posl and 'poab'.index(x)<'poab'.index(k)}; c[k]=q[1] or q[2]
                else: n['neurceno']+=1; nejasne.append((jm,f['fragmentId'],l,f['text'][:160])); continue
            elif 'p' not in c:
                zdroj=posl if 'p' in posl and re.search(r'(?:,|\ba|nebo|až|anebo)$',cl((f['xhtml'] or '')[:a.start()])) else d
                prvni=min('poab'.index(x) for x in c); c={**{x:zdroj[x] for x in 'poab'[:prvni] if x in zdroj},**c}
            posl=c
            n['overeno']+=1; klic=tuple(c.get(k,'') for k in 'poab')
            # písmena uvnitř bodu mají v klíči i bod, například § 63 jednacího řádu
            if klic not in mam and not ('b' in d and (*klic[:3],d['b']) in mam): chyby.append((jm,f['fragmentId'],l,'§ {} odst. {} písm. {} bod {}'.format(*[x or '–' for x in klic]),f['text'][:200]))
    souhrn.append((jm,n['odkazu'],n['overeno'],n['poznamky'],n['neurceno'],sum(1 for c in chyby if c[0]==jm)))
def uloz(jm,h,x):
    with (out/jm).open('w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow(h.split()); w.writerows(x)
uloz('souhrn.csv','soubor odkazu overeno poznamky neurceno bez_cile',souhrn); uloz('bez_cile.csv','soubor fragment popis hledano text',chyby)
if __name__=='__main__':
    for s in souhrn: print(*s)
    if '-v' in sys.argv:
        for c in chyby: print(' ',*c,sep=' | ')
        print(collections.Counter(re.sub(r'\d+','N',x[2]) for x in nejasne).most_common(12)); [print('  ?',*x,sep=' | ') for x in nejasne[:25]]
