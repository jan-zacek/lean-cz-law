"""Ověří citáty, na kterých stojí nálezy N1 až N3, přímo v předpisech uložených v P0/zdroje. Potřebuje PyMuPDF.
Úplná kontrola odkazů je v reference.py, ta vyžaduje i zdroje mimo repozitář."""
import html, json, re
from pathlib import Path
import fitz
Z=Path(__file__).resolve().parents[1]/'P0/zdroje'
cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or ''))).strip()
def frag(f,kde): 
    r=[cl(x.get('xhtml')) for x in json.loads((Z/f).read_text('utf8'))['seznam'] if kde(x)]
    assert len(r)==1,(f,len(r)); return r[0]
vzor=cl(' '.join(p.get_text() for p in fitz.open(Z/'206_2026_priloha_vzor_2027.pdf')))
Zak='338_1992_zneni_2027-01-01.fragmenty.json'; St='283_2021_stavebni_zakon_%s.fragmenty_str1.json'
par=lambda s: (lambda x: (x.get('eli') or '').endswith(s)); cis=lambda i: (lambda x: x['id']==i)
D=[('N1','vzor přiznání 2027',vzor,'Plochy lodžií a arkýřů se započítávají'),
 ('N1','stavební zákon do 31. 12. 2026',frag(St%2026,cis(9519107)),'plochy lodžií a arkýřů se započítávají'),
 ('N1','stavební zákon od 1. 1. 2027',frag(St%2027,cis(1254563013)),'plochy balkonů a arkýřů se nezapočítávají'),
 ('N1','§ 19c zákona 338/1992',frag(Zak,cis(1254561351)),'odstavec 1 se pro zdaňovací období započaté ode dne dokončení stavby nepoužije'),
 ('N2','§ 11d odst. 1 písm. a)',frag(Zak,cis(2385777)),'na celé koruny nahoru'),
 ('N2','§ 11c pro srovnání',frag(Zak,cis(2385757)),'na celé koruny nebo'),
 ('N3','vzor přiznání, zvýšení zvlášť',vzor,'a částky 3,50 Kč. Zaokrouhlete na celé Kč nahoru'),
 ('N3','§ 11d odst. 3 písm. a), součet',frag(Zak,par('par_11d/odst_3/pism_a')),'před inflačním koeficientem za tento výpočtový list zaokrouhlené na celé koruny nahoru')]
for n,kde,text,q in D:
    if q.lower() not in text.lower(): raise SystemExit(f'{n}: v „{kde}“ chybí citát: {q}')
    print('OK',n,kde)
if '19c' in vzor: raise SystemExit('N1: vzor už § 19c zmiňuje, nález přehodnotit')
print('OK N1 vzor přiznání § 19c nezmiňuje')
