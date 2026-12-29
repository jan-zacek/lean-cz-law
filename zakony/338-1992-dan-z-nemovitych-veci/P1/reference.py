"""P1 – referenční integrita. 1) vnitřní odkazy zákona, 2) odkazy modelu na zákon, 3) rozdíl znění 2026/2027,
4) shoda úředního textu se zakonyprolidi.cz, 5) hledané rozpory mezi zdroji. Čte jen P0/zdroje a jadro."""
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
def key(k):   # norma/cast_2/par_4/odst_1/pism_h/bod_2 -> ('4','1','h','2')
    m=re.search(r'par_(\w+?)(?:/odst_(\w+?))?(?:/pism_(\w+?))?(?:/bod_(\w+))?$',k); return m and tuple(m.groups())
idx={key(k):v for k,v in L.items() if key(k)}
# písmena uvedená uvnitř tabulek (§ 6 odst. 1 a 2, § 11 odst. 1) nejsou samostatné fragmenty
for k,(i,ty,x) in list(L.items()):
    m=re.search(r'par_(\w+)/odst_(\w+)/frag_',k)
    if m and ty=='Tabulka':
        for a in re.findall(r'(?<![a-zá-ž])([a-z])\)',x): idx.setdefault((m[1],m[2],a,None),(i,ty,x))
def w(name,head,rows):
    with open(out/name,'w',newline='',encoding='utf-8-sig') as f:
        c=csv.writer(f,delimiter=';'); c.writerow(head); c.writerows(rows)
# 1) vnitřní odkazy
ref=re.compile(r'§ (\d+[a-z]{0,2})(?: odst\. (\d+))?(?: písm\. ([a-z]{1,2})\))?(?: bodu? (\d+))?')
rows=[]
for k,(i,t,x) in L.items():
    kk=key(k)
    if not kk or not x: continue
    for m in ref.finditer(x):
        tail=x[m.end():m.end()+70]
        ext=re.match(r'[^.;]{0,45}?(zákona|zákoníku|řádu|stavebního|vyhlášk|občansk|o rozpočtovém|katastr)',tail)
        own=re.match(r'\s*(tohoto zákona)',tail)
        g=m.groups()
        if ext and not own: stav='jiný předpis (ručně)'
        else:
            stav='ok' if g in idx or (g[1] and not g[2] and (g[0],g[1],None,None) in idx) else 'NENALEZENO'
            if stav!='ok' and g[1] is None and (g[0],'1',g[2],g[3]) in idx: stav='ok'
        rows.append(['§ '+kk[0]+(f' odst. {kk[1]}' if kk[1] else '')+(f' písm. {kk[2]})' if kk[2] else ''),i,m.group(0),stav,x[max(0,m.start()-50):m.end()+50]])
w('odkazy_zakona.csv',['v ustanovení','fragment','odkaz','stav','okolí'],rows)
from collections import Counter; print('vnitřní odkazy',Counter(r[3] for r in rows)); [print('  ',r[0],r[2],'|',r[4]) for r in rows if r[3]=='NENALEZENO']
# 2) odkazy modelu
rows=[]
for f in ('jadro/CzechPropertyTax.lean','jadro/README.md'):
    for n,line in enumerate((root/f).read_text('utf8').splitlines(),1):
        for m in re.finditer(r'§ (\d+[a-z]{0,2})(?: odst\. (\d+))?',line):
            v=idx.get((m[1],m[2],None,None)); rows.append([f,n,m.group(0),v[0] if v else '', 'ok' if v else 'NENALEZENO',(v[2] if v else line)[:110]])
w('odkazy_modelu.csv',['soubor','řádek','odkaz','fragment','stav','text'],rows); print('odkazy modelu',Counter(r[4] for r in rows),[r[:3] for r in rows if r[4]!='ok'])
# 3) 2026 -> 2027
rows=[]
for k in sorted(set(L)|set(L6),key=lambda k:(list(L).index(k) if k in L else 9999)):
    a=L6.get(k,('','',''))[2]; b=L.get(k,('','',''))[2]
    if a!=b: rows.append([k,'nové' if not a else 'zrušené' if not b else 'změněné',a,b])
w('zmeny_2026_2027.csv',['fragment','druh','2026','2027'],rows); print('změny 2026→2027',len(rows)); [print('  ',r[0][-45:],r[1],'|',r[3][:230] or r[2][:120]) for r in rows]
# 4) shoda se zakonyprolidi
zp=cl(re.sub(r'(?is)<(script|style).*?</\1>','',(Z/'zakonyprolidi_338_1992_2027-01-01.html').read_text('utf8'))); nz=re.sub(r'[\W_]+','',zp).lower()
miss=[]; n=0
for k,(i,t,x) in L.items():
    if len(x)>12:
        n+=1; body=re.sub(r'[\W_]+','',re.sub(r'^(\(\d+\)|[a-z]{1,2}\)|\d+\.)\s*','',x)).lower()
        if body not in nz: miss.append([k,i,x])
w('neshoda_uredni_vs_sekundarni.csv',['fragment','id','úřední text'],miss); print('porovnáno',n,'neshod',len(miss)); [print('  ',m[0][-40:],m[2][:160]) for m in miss[:12]]

# 5) rozpory mezi zdroji – každý citát skript hledá v archivu, chybějící citát shodí běh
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
# odkazy vzoru 2027 na zákon 338/1992
fr=[]
for m in re.finditer(r'§ (\d+[a-z]{0,2})(?: odst\. (\d+))?(?: písm\. ([a-z]{1,2})\))?',vzor):
    tail=vzor[m.end():m.end()+60]
    if re.match(r'[^.;]{0,45}?(daňového řádu|občansk|stavebního zákona|katastrálního|zákona č\.)',tail): continue
    a,b,c=m.groups(); ok=(a,b,c,None) in idx or (b is None and c and (a,'1',c,None) in idx)
    fr.append([m.group(0),'ok' if ok else 'NENALEZENO',vzor[max(0,m.start()-90):m.end()+60]])
w('odkazy_vzoru.csv',['odkaz','stav','okolí'],fr); print('odkazy vzoru 2027',Counter(x[1] for x in fr)); [print('  ',x[0],'|',x[2]) for x in fr if x[1]!='ok']
w('rozpory.csv',['id','rozpor','citát','stav'],rows); print('rozpory',len(D))
