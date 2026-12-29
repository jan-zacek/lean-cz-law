"""P1 – porovnání zdrojů: rozdíl znění 2026/2027, shoda úředního textu se zakonyprolidi.cz, rozpory mezi zdroji.
Potřebuje i zdroje, které v repozitáři nejsou. Odkazy zákona a modelu kontroluje odkazy.py, odkazy vzoru přiznání nalezy.py."""
import json, re, html, csv, difflib
from pathlib import Path
root=Path(__file__).resolve().parents[1]; Z=root/'P0/zdroje'; out=root/'P1'
cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or ''))).replace('\xa0',' ').strip()
def load(n):
    s=json.loads((Z/n).read_text('utf8'))['seznam']; r={}
    for x in s:
        k=re.sub(r'^/eli/cz/sb/\d+/\d+/[\d-]+/dokument/','',x['eli'] or str(x['id']))
        r[k]=(x['id'],x['kodTypuFragmentu'],cl(x.get('xhtml')))
    return r
L=load('338_1992_zneni_2027-01-01.fragmenty.json'); L6=load('338_1992_zneni_2026.fragmenty.json')
def w(name,head,rows):
    with open(out/name,'w',newline='',encoding='utf-8-sig') as f:
        c=csv.writer(f,delimiter=';'); c.writerow(head); c.writerows(rows)
from collections import Counter
# 1) 2026 -> 2027
rows=[]
for k in sorted(set(L)|set(L6),key=lambda k:(list(L).index(k) if k in L else 9999)):
    a=L6.get(k,('','',''))[2]; b=L.get(k,('','',''))[2]
    if a!=b: rows.append([k,'nové' if not a else 'zrušené' if not b else 'změněné',a,b])
w('zmeny_2026_2027.csv',['fragment','druh','2026','2027'],rows); print('změny 2026→2027',len(rows)); [print('  ',r[0][-45:],r[1],'|',r[3][:230] or r[2][:120]) for r in rows]
# 2) shoda se zakonyprolidi
zp=cl(re.sub(r'(?is)<(script|style).*?</\1>','',(Z/'zakonyprolidi_338_1992_2027-01-01.html').read_text('utf8'))); nz=re.sub(r'[\W_]+','',zp).lower()
miss=[]; n=0
for k,(i,t,x) in L.items():
    if len(x)>12:
        n+=1; body=re.sub(r'[\W_]+','',re.sub(r'^(\(\d+\)|[a-z]{1,2}\)|\d+\.)\s*','',x)).lower()
        if body not in nz: miss.append([k,i,x])
w('neshoda_uredni_vs_sekundarni.csv',['fragment','id','úřední text'],miss); print('porovnáno',n,'neshod',len(miss)); [print('  ',m[0][-40:],m[2][:160]) for m in miss[:12]]

# 3) rozpory mezi zdroji – každý citát skript hledá v archivu, chybějící citát shodí běh
def frag(f,i): return next(cl(x.get('xhtml')) for x in json.loads((Z/f).read_text('utf8'))['seznam'] if x['id']==i)
F='388_2025_formular.fragmenty.json'; A='338_1992_zneni_2027-01-01.fragmenty.json'
import fitz
pdf=lambda n: cl(' '.join(p.get_text() for p in fitz.open(Z/n)))
vzor=pdf('206_2026_priloha_vzor_2027.pdf'); S26,S27='283_2021_stavebni_zakon_2026.fragmenty_str1.json','283_2021_stavebni_zakon_2027.fragmenty_str1.json'
gfr=pdf('GFR_91154_26_zastavena_plocha.pdf')
epo=cl((Z/'EPO_DNEDP6.html').read_text('utf8')); readme=(root/'jadro/README.md').read_text('utf8')
D=[('R1','Vzor přiznání 2027 nese starou definici zastavěné plochy',[(vzor,'Plochy lodžií a arkýřů se započítávají'),(frag(S26,9519107),'plochy lodžií a arkýřů se započítávají'),(frag(S27,1254563013),'plochy balkonů a arkýřů se nezapočítávají'),(gfr,'plochy balkonů a arkýřů se nezapočítávají'),(frag(A,1254561351),'odstavec 1 se pro zdaňovací období započaté ode dne dokončení stavby nepoužije')]),
('R2','§ 11d odst. 1 písm. a) zaokrouhluje plochu „na celé koruny“',[(frag(A,2385777),'na celé koruny nahoru'),(frag(A,2385757),'na celé koruny nebo')]),
('R3','Zvýšení daně § 11a: vzor zaokrouhluje zvlášť, zákon až součet',[(vzor,'a částky 3,50 Kč. Zaokrouhlete na celé Kč nahoru'),(vzor,'snížený o výši nároku na osvobození na řádku 321. Výsledek zaokrouhlete na celé Kč nahoru'),(frag(A,[k for k,v in [(x['id'],x['eli']) for x in json.loads((Z/A).read_text('utf8'))['seznam']] if v and v.endswith('par_11d/odst_3/pism_a')][0]),'před inflačním koeficientem za tento výpočtový list zaokrouhlené na celé koruny nahoru')]),
('R4','README modelu odkazuje pod popiskem 12/2025 na vyhlášku 11/2024',[(readme,'SPPGSHO2FHERZ7TG'),(readme,'12/2025')]),
('R5','EPO DNEDP6 nese starou definici',[(epo,'arkýřů se započítávají')])]
rows=[]
for i,n,cs in D:
    for text,q in cs:
        if q.lower() not in text.lower(): raise SystemExit(f'{i}: citát nenalezen: {q}')
        rows.append([i,n,q,'citát ověřen v archivu'])
if len(re.findall('arkýř',vzor))!=2 or '19c' in vzor: raise SystemExit('R1: vzor 2027 se změnil')
rows.append(['R1','vzor 2027 § 19c nezmiňuje','','ověřeno v celém PDF'])
# e-Sbírka vydává pod datem 2027 text vyhlášky z roku 2026; novou přílohu má jen v PDF
T=lambda f:[cl(x.get('xhtml')) for x in json.loads((Z/f).read_text('utf8'))['seznam']]
if T(F)!=T('388_2025_formular_2026.fragmenty.json'): raise SystemExit('text vyhlášky 388/2025 k roku 2027 už se liší, zkontrolovat')
# sazby 2025 = 2027: kalibrace P6 používá výnos 2025
E=load('338_1992_zneni_2025-01-01.fragmenty.json'); sazby=re.compile(r'par_(5|6|10|11|11a|11c|11d|11f|12|12ab)(/|$)')
if {k:v[2] for k,v in E.items() if sazby.search(k)}!={k:v[2] for k,v in L.items() if sazby.search(k)}: raise SystemExit('sazby 2025 a 2027 se liší')
w('rozpory.csv',['id','rozpor','citát','stav'],rows); print('rozpory',len(D))
