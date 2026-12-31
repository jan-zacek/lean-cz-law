"""P1: promítly se novely č. 180/2026 Sb. a č. 215/2026 Sb. do úplného znění od 1. 1. 2027, které vydává e-Sbírka?

python -X utf8 novela.py [výstupní složka]

Úplné znění je jen informativní, závazná je novela. Každý řádek tabulky říká, co má být po bodu novely v ustanovení nového znění,
co v něm být nemá a ve znění od 1. 1. 2026 ještě bylo. Slova z novely se ověřují i v novele samotné, aby tabulka nebyla opsaná špatně.
Kontrola také srovná obě znění po paragrafech: změněný paragraf, na který žádný bod nemíří, je chyba.
Bod 9 přečísloval § 72 odst. 5 až 9 na 3 až 7: odkaz na tyto odstavce v paragrafu, který novela neopravila, je také chyba."""
import json, re, sys
from pathlib import Path
TU=Path(__file__).resolve().parent; Z=TU.parent; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else TU; VEN.mkdir(parents=True,exist_ok=True)
sys.dont_write_bytecode=True; sys.path.insert(0,str(TU.parents[2]/'nastroje'))
from text_zakona import Text, holy
S,N=Text(Z,'2026-01-01'),Text(Z,'2027-01-01'); hust=lambda x: ''.join(x.split())
nov=lambda p: hust(' '.join(holy(f.get('xhtml')) for f in json.loads(p.read_text('utf8')) if '/par_32/' in f['eli'] or '/cl_54/' in f['eli']))
TEXT={'180/2026':nov(Z/'P0/zdroje/180_2026_vyhlasene.fragmenty.json'),'215/2026':nov(TU.parents[1]/'215-2026-novela-stavebniho-zakona/P0/zdroje/215_2026_vyhlasene.fragmenty.json')}
# novela, bod, ustanovení ve starém znění, ustanovení v novém znění, slova z novely, co v novém znění je, co v něm není (a ve starém bylo)
B=[('180/2026',1,'§ 19c odst. 5','§ 19c odst. 5','V § 19c odst. 5 se písmeno c) zrušuje','','f)'),
   ('180/2026',2,'§ 19c odst. 5','§ 19c odst. 5 písm. c)','slova „až c)“ nahrazují slovy „a b)“','a b)','až c)'),
   ('180/2026',3,'§ 46 odst. 1 písm. i) bod 1','§ 46 odst. 1 písm. i) bod 1','„10 000 Kč“ nahrazuje částkou „20 000 Kč“','20 000 Kč','10 000 Kč'),
   ('180/2026',4,'§ 46 odst. 1 písm. i) bod 2','§ 46 odst. 1 písm. i) bod 2','„6 měsíců“ nahrazují slovy „3 měsíce“','3 měsíce','6 měsíců'),
   ('180/2026',5,'§ 46 odst. 1 písm. i) bod 3','§ 46 odst. 1 písm. i) bod 3','nebude přesahovat 100 000 Kč včetně daně','nebude přesahovat 100 000 Kč včetně daně','20 000 Kč'),
   ('180/2026',6,'§ 46 odst. 1 písm. i) bod 4','§ 46 odst. 1 písm. i) bod 4','slova „u této pohledávky“','u této pohledávky',''),
   ('180/2026',7,'§ 46 odst. 9',None,'V § 46 se odstavec 9 zrušuje','',''),
   ('180/2026',8,'§ 62 odst. 2','§ 62 odst. 2','číslo „6“ nahrazuje číslem „4“','§ 72 odst. 4','§ 72 odst. 6'),
   ('180/2026',9,'§ 72 odst. 10',None,'V § 72 se odstavce 3, 4 a 10','',''),
   ('180/2026',10,'§ 74b odst. 3','§ 74b odst. 3','slovo „šestého“ nahrazuje slovem „třetího“ a číslo „6“ se nahrazuje číslem „3“','lhůta 3 kalendářních měsíců','šestého'),
   ('180/2026',11,'§ 77a',None,'§ 77a se včetně nadpisu zrušuje','',''),
   ('180/2026',12,'§ 82 odst. 1','§ 82 odst. 1','číslo „9“ nahrazuje číslem „7“','§ 72 odst. 7','§ 72 odst. 9'),
   ('180/2026',12,'§ 82 odst. 4','§ 82 odst. 4','V § 82 odst. 1 a 4','§ 72 odst. 7','§ 72 odst. 9'),
   ('180/2026',13,'příloha č. 2','příloha č. 2','podávání jiných než alkoholických','podávání jiných než alkoholických','vybraných nápojů'),
   ('180/2026',14,'příloha č. 2','příloha č. 2','Vnitřním vodovodem se pro účely daně z přidané hodnoty rozumí','','Vnitřním vodovodem'),
   ('180/2026',15,'příloha č. 2','příloha č. 2','„Nealkoholickým“ nahrazuje slovem „Alkoholickým“','Alkoholickým nápojem se','Nealkoholickým'),
   ('180/2026',16,'příloha č. 3','příloha č. 3','Vybraným nápojem se pro účely daně z přidané hodnoty rozumí jiný než alkoholický nápoj','Vybraným nápojem se pro účely daně z přidané hodnoty rozumí jiný než alkoholický nápoj',''),
   ('215/2026','čl. LIV','§ 55a odst. 2 písm. a)','§ 55a odst. 2 písm. a)','slovo „zastavěného“ nahrazuje slovem „zastavitelného“','zastavitelného','zastavěného')]
chyby=[]
for n,b,st,no,slova,je,neni in B:
    k=f'{n} bod {b}'; s=S.u(st)
    if hust(slova) not in TEXT[n]: chyby.append(f'{k}: v novele není „{slova}“')
    if no is None:
        if N.je(no or st): chyby.append(f'{k}: {st} má být zrušené')
        continue
    t=N.u(no)
    if je and (je not in t or je in s): chyby.append(f'{k}: „{je}“ má v {no} přibýt')
    if neni and (neni in t or neni not in s): chyby.append(f'{k}: „{neni}“ má z {no} zmizet')
par=lambda T: {m.split('/')[0]:'' for m,_ in T.mista if m}
def texty(T):
    p=par(T)
    for m,t in T.mista:
        if m: p[m.split('/')[0]]+=hust(t)
    return p
a,c=texty(S),texty(N); zmena=sorted(k for k in a.keys()|c.keys() if a.get(k)!=c.get(k))
klic=lambda u: 'par_'+u.split()[1] if u.startswith('§') else 'priloha_'+u.split()[-1]
cekam=sorted({klic(x[2]) for x in B})
if zmena!=cekam: chyby.append(f'změněná ustanovení {zmena}, novely míří na {cekam}')
odkazy=[(m,x) for m,t in N.mista if not m.startswith('par_72/') for x in re.findall(r'§ 72 odst\. (\d+)',t) if int(x)>2]
for m,x in odkazy:
    if m not in {'par_62/odst_2','par_82/odst_1','par_82/odst_4'}: chyby.append(f'{m}: neopravený odkaz na § 72 odst. {x}')
V=dict(bodu=len({x[:2] for x in B}),overeni=len(B),zmenenych_ustanoveni=len(zmena),odkazu_na_precislovane=len(odkazy),chyb=len(chyby))
(VEN/'novela.json').write_text(json.dumps(V,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
for x in chyby: print('CHYBA',x)
print(V); sys.exit(bool(chyby))
