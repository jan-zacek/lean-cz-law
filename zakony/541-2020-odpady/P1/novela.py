"""P1: promítla se novela č. 215/2026 Sb. (článek LXXV) do úplného znění od 1. 1. 2027, které vydává e-Sbírka?

python -X utf8 novela.py [výstupní složka]

Úplné znění je jen informativní, závazná je novela. Každý řádek tabulky říká, co má být po bodu novely v ustanovení nového znění
a co v něm být nemá, přestože to v předchozím znění bylo. Slova z novely se ověřují i v novele samotné.
Kontrola také srovná obě znění po paragrafech: změněný paragraf, na který žádný bod nemíří, je chyba. Odkaz na zrušené ustanovení je také chyba."""
import json, re, sys
from pathlib import Path
TU=Path(__file__).resolve().parent; Z=TU.parent; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else TU; VEN.mkdir(parents=True,exist_ok=True)
sys.dont_write_bytecode=True; sys.path.insert(0,str(TU.parents[2]/'nastroje'))
from text_zakona import Text, holy
S,N=Text(Z,'2025-07-01'),Text(Z,'2027-01-01'); hust=lambda x: ''.join(x.split())
TEXT=hust(' '.join(holy(f.get('xhtml')) for f in json.loads((TU.parents[1]/'215-2026-novela-stavebniho-zakona/P0/zdroje/215_2026_vyhlasene.fragmenty.json').read_text('utf8')) if '/cl_75/' in f['eli']))
PO='průmyslu a obchodu'; b1='slova „průmyslu a obchodu“ nahrazují slovem „hospodářství“'
# bod, ustanovení ve starém znění, ustanovení v novém znění (None = zrušené nebo nové), slova z novely, co v novém znění je, co v něm není (a ve starém bylo)
B=[*((1,u,u,b1,'',PO) for u in ('§ 8 odst. 2','§ 9 odst. 2','§ 9 odst. 7','§ 10 odst. 5','§ 10 odst. 7','§ 126 písm. b)','§ 129')),
   (2,'§ 21 odst. 2','§ 21 odst. 2','V § 21 odst. 2 se věta poslední zrušuje','','portálu stavebníka'),
   (3,'§ 30 odst. 6',None,'Dosavadní odstavec 6 se označuje jako odstavec 5','',''),(3,'§ 30 odst. 5','§ 30 odst. 5','V § 30 se odstavec 5 zrušuje','Veškerý odpad',''),
   (4,'§ 93a','§ 93a','nahrazují slovy „stavebnímu úřadu“','stavebnímu úřadu','obecnímu úřadu obce s rozšířenou působností'),
   (5,'§ 93a odst. 2',None,'V § 93a se odstavec 2 včetně poznámky pod čarou č. 26 zrušuje','',''),
   (6,'§ 126 písm. l)','§ 126 písm. l)','„l) stavební úřady,“','stavební úřady',''),
   (7,'§ 146 odst. 3','§ 146 odst. 3','vydává vyjádření k žádosti o zřízení zařízení určeného pro nakládání s odpady','vydává vyjádření k žádosti o zřízení','závazné stanovisko k terénním úpravám'),
   (8,'§ 146 odst. 4',None,'V § 146 se odstavce 4 a 5 zrušují','',''),(8,'§ 146 odst. 5',None,'V § 146 se odstavce 4 a 5 zrušují','',''),
   (9,None,'§ 146a','Stavební úřad v rozhodnutí o záměru podle stavebního zákona posuzuje splnění požadavků','Stavební úřad v rozhodnutí o záměru',''),
   (10,'§ 148 odst. 1 písm. b)','§ 148 odst. 1 písm. b)','slova „až 5“ nahrazují slovy „a 3“','§ 146 odst. 2 a 3','až 5'),
   (11,'§ 149',None,'§ 149 se včetně nadpisu zrušuje','',''),(12,'§ 151 odst. 2',None,'V § 151 se odstavec 2 zrušuje','','')]
chyby=[]
for n,st,no,slova,je,neni in B:
    if hust(slova) not in TEXT: chyby.append(f'bod {n}: v novele není „{slova}“')
    if st and not S.je(st): chyby.append(f'bod {n}: {st} ve starém znění není')
    if no is None:
        if N.je(st): chyby.append(f'bod {n}: {st} má být zrušené')
        continue
    s,t=S.u(st) if st else '',N.u(no)
    if je and (je not in t or je in s): chyby.append(f'bod {n}: „{je}“ má v {no} přibýt')
    if neni and (neni in t or neni not in s): chyby.append(f'bod {n}: „{neni}“ má z {no} zmizet')
def texty(T):
    p={}
    for m,t in T.mista:
        if m: p[m.split('/')[0]]=p.get(m.split('/')[0],'')+hust(t)
    return p
a,c=texty(S),texty(N); zmena=sorted(k for k in a.keys()|c.keys() if a.get(k)!=c.get(k)); cekam=sorted({'par_'+(x[1] or x[2]).split()[1] for x in B})
if zmena!=cekam: chyby.append(f'změněná ustanovení {zmena}, novela míří na {cekam}')
for m,t in N.mista:
    for x in re.findall(r'§ 149\b|§ 146 odst\. [45]|§ 146 odst\. 3 písm|§ 30 odst\. 6|§ 93a odst|§ 151 odst',t):
        if m and not m.startswith(('priloha','par_155')): chyby.append(f'{m}: odkaz na zrušené {x}')
V=dict(bodu=len({x[0] for x in B}),overeni=len(B),zmenenych_ustanoveni=len(zmena),chyb=len(chyby))
(VEN/'novela.json').write_text(json.dumps(V,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
for x in chyby: print('CHYBA',x)
print(V); sys.exit(bool(chyby))
