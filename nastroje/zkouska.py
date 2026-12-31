"""Zkouška nástrojů pro dotazy: citace, hledání, mapa odkazů a výpočet proti částkám, které spočítal Lean. python -X utf8 nastroje/zkouska.py"""
import csv, datetime, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
K=Path(__file__).resolve().parents[1]; Z=K/'zakony/338-1992-dan-z-nemovitych-veci'; V=['--zakon','338-1992']
def bez(x,*a):
    r=subprocess.run([sys.executable,'-X','utf8',str(x),*a],capture_output=True,encoding='utf8'); return r.returncode,r.stdout+r.stderr
T=K/'nastroje/zakon.py'; S=Z/'P2/spocitej.py'
sys.path.insert(0,str(T.parent)); sys.dont_write_bytecode=True; import zakon
lean=[int(r[1]) for r in csv.reader((Z/'P6/modelovi_poplatnici.csv').read_text('utf-8-sig').splitlines()[1:],delimiter=';')]
modelovi=[('--praha','4','--jednotka','byt:82'),('--obyvatel','8000','--jednotka','byt:60'),
 ('--obyvatel','3500','--mk','1,5','--stavba','dum:120,podlazi=100','--pozemek','zastavena:400','--pozemek','orna:500,cena=11,18'),
 ('--obyvatel','800','--stavba','dum:100','--pozemek','zastavena:300'),('--obyvatel','800','--stavba','chata:50','--pozemek','zastavena:400'),
 ('--obyvatel','30000','--mk','1,5','--stavba','podnikani:300,podlazi=300+300','--pozemek','zpevnena-podnikani:500'),('--obyvatel','800','--zemedelec','--pozemek','orna:1000000,cena=11,18')]
assert len(lean)==len(modelovi)
U=[(S,m,0,f'celkem {c:,} Kč'.replace(',',' ')) for m,c in zip(modelovi,lean)]+[
 (S,('--praha','--mk','7','--jednotka','byt:3'),1,'místní koeficient je 0,5 až 5,0'),(S,('--obyvatel','800','--pozemek','orna:500'),1,'chybí cena'),
 (S,('--praha','4','--jednotka','garaz:18'),0,'místní koeficient 3; daň 957 Kč'),(S,('--praha','Praha 8','--stavba','dum:100','--pozemek','zastavena:100'),0,'místní koeficient obce 1,5, městské části 1,7'),
 (S,('--obec','Mariánské Lázně','--stavba','chata:40'),0,'koeficient velikosti obce 3,5'),(S,('--obec','Beroun','--jednotka','byt:60'),0,'obyvatel (§ 12f)'),(S,('--obec','Lhota','--jednotka','byt:60'),1,'přidejte okres'),(S,('--obec','Neexistov','--jednotka','byt:60'),1,'není'),
 (S,('--praha','99','--jednotka','byt:3'),1,'vyhláška nezná'),(S,('--obyvatel','800','--jednotka','byt:82,mk=2'),0,'místní koeficient 2;'),
 (S,('--obyvatel','900','--podil','1/4','--samostatne','--pozemek','zastavena:300'),0,'celkem 90 Kč'),
 (T,('text','§ 15 odst. 2',*V),0,'Nepřesáhne-li roční daň z nemovitých věcí částku 5 000 Kč'),(T,('text','§ 11 odst. 1 písm. f)',*V),0,'3,50 Kč'),
 (T,('text','§ 4 odst. 1 písm. v)','--zneni','2026',*V),0,'v zastavěném území'),(T,('text','§ 13 písm. o)','--predpis','283_2021_stavebni_zakon_2027',*V),0,'balkonů a arkýřů se nezapočítávají'),(T,('hledej','arkyr','--predpis','206_2026_priloha',*V),0,'arkýřů se započítávají') if zakon.fitz else (T,('seznam',),0,'potřebuje knihovnu pymupdf'),
 (T,('text','§ 99',*V),1,'v tomto znění není'),
 (T,('hledej','arkyr',*V),0,'283_2021_stavebni_zakon_2027 (1×)'),(T,('hledej','arkyr'),0,'283-2021-stavebni-zakon: 1'),
 (T,('text','§ 11 odst. 5','--zakon','218-2026'),0,'nelze vydat po uplynutí 2 měsíců'),(T,('text','§ 115 odst. 1 písm. c)','--zakon','500'),1,'§ 115 písm. c)'),(T,('text','§ 2n odst. 4','--zakon','416','--zneni','2026'),0,'v textu 2×'),
 (T,('text','čl. 3 odst. 2 písm. b)','--zakon','eu-1182'),0,'lhůta určená podle dnů počíná'),(T,('text','čl. I bod 9','--zakon','219'),0,'operátorům'),(T,('text','§ 5','--zakon','200/1994x'),1,'žádný zákon neodpovídá'),(T,('souvislosti','§ 13a odst. 5',*V),0,'§ 15 odst. 4 → § 13a odst. 5'),(T,('text','§ 15',*V),0,'--zneni 2026\n' if datetime.date.today().isoformat()<'2027' else '§ 15'),(T,('porovnej','§ 2n odst. 4','--zakon','416','--zneni','2026-12'),0,'  - (4) Odvolání proti rozhodnutí'),(T,('porovnej','§ 212a','--zakon','283','--zneni','2026-12'),0,'§ 212a: NOVÉ'),(T,('porovnej','§ 40','--zakon','500','--zneni','vyhl'),0,'Starší: vyhlášené'),
 (T,('souvislosti','§ 212a','--zakon','283'),0,'218-2026-site-s-velmi-vysokou-kapacitou: N1, N2'),(S,('--obyvatel','800','--pozemek','zahrada:600,cena=4,98'),0,'základ 2 988 Kč'),
 (T,('seznam',),0,'338_1992_zneni_2027-01-01')]
with ThreadPoolExecutor(4) as ex: v=list(ex.map(lambda u:bez(u[0],*u[1]),U))
chyby=[(u[1],kod,o[-300:]) for u,(kod,o) in zip(U,v) if kod!=u[2] or u[3] not in o.replace('\xa0',' ')]
for sk in sorted(p.name for p in (K/'.agents/skills').iterdir()):
    a,b=[re.search(r'^---\n.*?\n---\n',(K/p/'skills'/sk/'SKILL.md').read_text('utf8').replace('\r\n','\n'),re.S)[0] for p in ('.agents','.claude')]
    if a!=b: chyby.append(f'hlavičky obou SKILL.md se liší: {sk}')
# odvozené místo v textu proti úřednímu označení e-Sbírky
st,n=K/'zakony/283-2021-stavebni-zakon',lambda t: re.sub(r'\W+','',t); mist=0
for datum,cast in (('2027-01-01','283_2021_stavebni_zakon_2027'),('2026-12-01','283_2021_stavebni_zakon_2026')):
    A={(f['cesta'],n(f['text'])) for f in zakon.nacti(st,dict(soubor=f'283_2021_zneni_{datum}.jsonl'))}
    for f in zakon.nacti(Z,zakon.vyber(Z,cast,None,True)):
        if re.fullmatch(r'par_\w+(/(odst|pism|bod)_\w+)*',f['cesta']):
            mist+=1
            if (f['cesta'],n(f['text'])) not in A: chyby.append(('jiné místo nebo text',f['cesta']))
if mist<1000: chyby.append('porovnání míst neproběhlo')
for c in chyby: print('CHYBA',c)
print(f'zkoušek {len(U)+1}, porovnaných míst v textu {mist}, chyb {len(chyby)}'); sys.exit(bool(chyby))
