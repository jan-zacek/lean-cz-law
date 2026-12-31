"""P1: odkazy v úředním vzoru přiznání a kontrolního hlášení na zákon, a citáty z obou vzorů, na kterých stojí nálezy.

python -X utf8 formulare.py [výstupní složka]

Vzory jsou přílohy č. 1 a 12 vyhlášky č. 387/2025 Sb. ve znění od 1. 1. 2027, e-Sbírka je vydává jen jako PDF.
Text čte formulare_text.py, potřebuje PyMuPDF.
Skript přečte každý odkaz „§ …“ z názvů řádků i z pokynů a ověří, že ustanovení v zákoně od 1. 1. 2027 je. Kde pokyny výslovně
odkazují na dřívější znění, hledá se v něm. Odkazy bez cíle a odkazy, jejichž cíl neodpovídá popisu, musí být v posouzeni_formularu.csv.
Věcnou správnost cíle posoudil jazykový model čtením, skript hlídá, že posouzený je každý odkaz bez cíle a že posouzení nepřebývá."""
import collections, csv, json, re, sys
from pathlib import Path
TU=Path(__file__).resolve().parent; Z=TU.parent; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else TU; VEN.mkdir(parents=True,exist_ok=True)
sys.dont_write_bytecode=True; sys.path.insert(0,str(TU.parents[2]/'nastroje'))
from text_zakona import Text
from formulare_text import STRANY, CELE as cela
N,S=Text(Z,'2027-01-01'),Text(Z,'2026-01-01'); JE={'2027-01-01':{m for m,_ in N.mista},'2026-01-01':{m for m,_ in S.mista}}
def odkazy(t):
    """Vrací (začátek, konec, [místa]). Čte i „§ 102 odst. 1 písm. d) a odst. 3 písm. a)“ a „§ 76 odst. 7–10“."""
    for m in re.finditer(r'§\s*(\d+[a-z]{0,2})\b',t):
        par='par_'+m[1]; odst=pism=None; druh='par'; mista=[]; i=m.end(); posl=par
        while True:
            x=re.match(r'(\s*(?:,|a|až|nebo|–|-)\s*|\s+)?(odst\.|písm\.|bodu|bod)\s*(\d+[a-z]?|[a-z](?=\)|\s*[(,.]|\s))\)?',t[i:])
            y=re.match(r'\s*(,|\ba\b|až|nebo|–|-)\s*(\d+)(?!\d|\.\s*\d|\s*(?:písmen|\w*\s*(?:měsí|dn|let|Kč)))',t[i:]) if druh=='odst' else re.match(r'\s*(až)\s*(\d+[a-z]{0,2})\b',t[i:]) if druh=='par' else re.match(r'\s*(,|\ba\b|až|nebo)\s*([a-z])\)',t[i:]) if druh=='pism' else None
            if x:
                d={'odst.':'odst','písm.':'pism','bodu':'bod','bod':'bod'}[x[2]]; h=x[3]
                if x[1] and x[1].strip() or d==druh: mista.append(posl)
                if d=='odst': odst,pism=h,None; posl=f'{par}/odst_{h}'
                elif d=='pism': pism=h; posl=par+(f'/odst_{odst}' if odst else '')+f'/pism_{h}'
                else: posl=par+(f'/odst_{odst}' if odst else '')+(f'/pism_{pism}' if pism else '')+f'/bod_{h}'
                druh=d; i+=x.end()
            elif y:
                mista.append(posl)
                if druh=='par': posl=par='par_'+y[2]; i+=y.end(); continue
                a,b=posl.rsplit('_',1)[1],y[2]; z=posl.rsplit('_',1)[0]
                if y[1] in ('až','–','-'): mista+=[f'{z}_{q}' for q in (range(int(a)+1,int(b)) if a.isdigit() else map(chr,range(ord(a)+1,ord(b))))]
                posl=f'{z}_{b}'; i+=y.end()
                if druh=='odst': odst=b
                else: pism=b
            else: break
        yield m.start(),i,[*mista,posl]
def nazev(k): return ' '.join({'par':'§ ','odst':'odst. ','pism':'písm. ','bod':'bod '}[d]+c+(')' if d=='pism' else '') for d,c in (s.split('_') for s in k.split('/')))
CIZI=re.compile(r'^[^§]{0,25}?(?:daňového řádu|zákona č\.|zákona o Finanční|DŘ)|^(?:\s*(?:,|a|nebo|až|odst\.|\d+))*\s*daňového')
def nacti():
    R=collections.OrderedDict(); jiny=0
    for f,strany in STRANY.items():
        for s,t in enumerate(strany,1):
            for a,b,mista in odkazy(t):
                za,okoli=t[b:b+80],t[max(0,a-60):b+60].strip()
                if CIZI.match(za) or re.search(r'§ \d+ odst\. \d+ (?:a \d+ )?daňového',t[a:b+20]): jiny+=1; continue
                stare=re.match(r'[^§.]{0,60}?ve\s+znění\s+(?:účinném\s+)?do\s+(?:31\.\s*(\d+)\.\s*(\d{4})|konce roku (\d{4}))',za)
                rok=(stare[2] or stare[3]) if stare else None; zneni='2026-01-01' if rok=='2026' else '2027-01-01' if not rok else f'do roku {rok}'
                for k in mista: R.setdefault((f,nazev(k),zneni,('jiné znění' if zneni not in JE else 'je' if k in JE[zneni] else 'chybí')),[]).append((s,okoli))
    return R,jiny
# citáty z PDF: (nález, vzor, text). Vzor od roku 2026 je v e-Sbírce i jako text, z něj cituje nalezy.csv.
CITATY=[('N5','přiznání','do výpočtu koeficientu podle § 76 odst. 4 se nezahrnují rovněž hodnoty plnění podle § 76 odst. 1 písm. b), která plátce, který byl bezprostředně předtím, než se stal plátcem, v režimu pro malé podniky, uskutečnil v kalendářním roce, ve kterém byl registrován plátcem, uvedené v ř. 50'),
 ('N5','přiznání','jmenovatel = čitatel + ř. 50 – ř. 51 (sloupec „Bez nároku na odpočet“)'),
 ('N6','přiznání','Pokud nárok na odpočet daně neuplatní v tomto daňovém přiznání nebo na požádání správce daně neposkytne informace nutné ke správnému stanovení nároku na odpočet daně, nárok mu zaniká.'),
 ('N7','přiznání','Daň se vypočte ze základu daně způsobem podle § 37 odst. 1.'),
 ('N7','přiznání','(např. zvláštní režim pro investiční zlato podle § 92 odst. 2 a 3)'),
 ('N7','přiznání','vypočteným z údajů za celé vypořádávané období s prominutím všech oprav podle § 76 odst. 9'),
 ('N8','kontrolní hlášení','Plátce (§ 6 až § 6f) a skupina (§ 5a) podávají kontrolní hlášení'),
 ('N8','kontrolní hlášení','L – jedná se o opravu u osoby povinné k dani, která přestala být plátcem podle § 42a'),
 ('O5','kontrolní hlášení','u kterých je povinen přiznat daň příjemce dle § 108 odst. 2 a 3 (§ 24, § 25)'),
 ('O5','kontrolní hlášení','u kterého mu vznikla povinnost přiznat daň podle § 108 odst. 4 písm. b)'),
 ('O6','přiznání','– ř. 14 (levý sloupec „Základ daně") + ř. 20 až 26'),
 ('O6','přiznání','se uvede údaj o základu daně a souhrnné výši daně bez rozdílu sazby daně v případě opravy podle § 42a')]
if __name__=='__main__':
    R,jiny=nacti()
    P={(r['vzor'],r['ustanovení'],r['znění']):r for r in csv.DictReader((TU/'posouzeni_formularu.csv').read_text('utf-8-sig').splitlines(),delimiter=';')}; uzito=set(); radky=[]; chyby=[]
    for (f,k,z,ok),v in R.items():
        r=P.get((f,k,z)); uzito.add((f,k,z))
        if ok=='chybí' and not r: chyby.append(f'bez posouzení: {f} {k} {z}')
        radky.append((f,k,z,{'je':'v zákoně je','chybí':'v zákoně není'}.get(ok,'neověřeno, starší znění v archivu není'),len(v),' '.join(map(str,sorted({s for s,_ in v}))),r['závěr'] if r else '',r['nález'] if r else ''))
    chyby+=[f'posouzení navíc: {k}' for k in P if k not in uzito]
    chyby+=[f'citát není ve vzoru: {n} {f} „{q[:80]}“' for n,f,q in CITATY if q not in cela[f]]
    if chyby: raise SystemExit('\n'.join(chyby))
    with (VEN/'odkazy_formularu.csv').open('w',encoding='utf-8-sig',newline='') as h: w=csv.writer(h,delimiter=';',lineterminator='\n'); w.writerow('vzor ustanovení znění stav výskytů strany závěr nález'.split()); w.writerows(radky)
    s=dict(ustanoveni=len(radky),vyskytu=sum(r[4] for r in radky),bez_cile=sum(r[3]=='v zákoně není' for r in radky),neovereno=sum(r[3].startswith('neov') for r in radky),jiny_predpis=jiny,citatu=len(CITATY),podle_vzoru=dict(collections.Counter(r[0] for r in radky)),zavery=dict(sorted(collections.Counter(r[6] for r in radky if r[6]).items())))
    (VEN/'formulare.json').write_text(json.dumps(s,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n'); print('OK',s)
