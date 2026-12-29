"""Ověří citáty, na kterých stojí nálezy N1 až N3, a odkazy vzoru přiznání na zákon. Čte předpisy uložené v P0/zdroje.
Potřebuje PyMuPDF. Porovnání zdrojů je v reference.py, to vyžaduje i zdroje mimo repozitář."""
import csv, html, json, re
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
import odkazy as O
radky=[]
for m in O.PAR.finditer(vzor):
    if re.match(r'[^.;]{0,45}?(daňového řádu|občansk|stavebního zákona|katastrálního|zákona č\.)',vzor[m.end():m.end()+60]): continue
    for c in O.cile_par(m): radky.append([m.group(0),O.nazev(*c),'ok' if O.existuje(*c) else 'NENALEZENO',vzor[max(0,m.start()-90):m.end()+60]])
with open(Path(__file__).resolve().parent/'odkazy_vzoru.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';'); w.writerow(['odkaz','cíl','stav','okolí']); w.writerows(radky)
chyb=[r for r in radky if r[2]!='ok']
for r in chyb: print('NENALEZENO',r)
print('odkazy vzoru přiznání, cílů:',len(radky)); raise SystemExit(bool(chyb))
