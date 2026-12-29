"""P3 – procesní model přiznání, předpisů obce a § 19c. Každý přechod má oporu v zákoně.
Vypíše stavy, přechody, všechny průchody a kontroly. python proces.py"""
import csv, json, re, html
from pathlib import Path
here=Path(__file__).resolve().parent; Z=here.parent/'P0/zdroje/338_1992_zneni_2027-01-01.fragmenty.json'
elis={re.sub(r'^.*?/(par_.*)$',r'\1',x['eli']):x['id'] for x in json.loads(Z.read_text('utf8'))['seznam'] if x.get('eli') and 'par_' in x['eli']}
T=[ # proces, z, do, podmínka, opora (fragment), lhůta
# A – poplatník
('A','A0 stav k 1. 1.','A1 beze změny okolností','žádná změna proti minulému období','par_13a/odst_1',''),
('A','A0 stav k 1. 1.','A2 změna jen parametrů','sazba, cena, koeficienty, vznik nebo zánik osvobození, místní příslušnost','par_13a/odst_2',''),
('A','A0 stav k 1. 1.','A3 jiná změna nebo první přiznání','změna vlastníka, výměry, užívání','par_13a/odst_1',''),
('A','A0 stav k 1. 1.','A4 vklad do 31. 12. nerozhodnut','návrh na vklad podán, nerozhodnuto','par_13a/odst_11',''),
('A','A0 stav k 1. 1.','A5 dražba, vlastnictví do 31. 12. nepřešlo','','par_13a/odst_12',''),
('A','A1 beze změny okolností','A20 daň vyměřena bez přiznání','výše poslední známé daně','par_13a/odst_1','31. 1.'),
('A','A2 změna jen parametrů','A20 daň vyměřena bez přiznání','upravená poslední známá daň','par_13a/odst_2','31. 1.'),
('A','A3 jiná změna nebo první přiznání','A10 běží lhůta pro přiznání','','par_13a/odst_1','31. 1.'),
('A','A3 jiná změna nebo první přiznání','A11 lhůta prodloužena úmrtím','poplatník zemřel ve lhůtě','par_13a/odst_3','31. 1. + 2 měsíce'),
('A','A4 vklad do 31. 12. nerozhodnut','A12 lhůta po zápisu vkladu','','par_13a/odst_11','konec 3. měsíce po měsíci zápisu'),
('A','A5 dražba, vlastnictví do 31. 12. nepřešlo','A12 lhůta po zápisu vkladu','','par_13a/odst_12','konec 3. měsíce'),
]
for l in ('A10 běží lhůta pro přiznání','A11 lhůta prodloužena úmrtím','A12 lhůta po zápisu vkladu'):
    T+=[('A',l,'A13 přiznání výlučného vlastníka','jediný poplatník','par_13a/odst_1',''),
        ('A',l,'A14 společné přiznání za všechny','podal jeden, je společným zástupcem','par_13a/odst_4',''),
        ('A',l,'A16 nikdo nepodal','žádný z poplatníků nepodal','par_13a/odst_8','')]
T+=[('A','A10 běží lhůta pro přiznání','A15 samostatné přiznání za podíl','aspoň jeden podal za svůj podíl do 31. 1.','par_13a/odst_5','31. 1.'),
('A','A15 samostatné přiznání za podíl','A17 ostatní spoluvlastníci musí podat za svůj podíl','','par_13a/odst_5',''),
('A','A17 ostatní spoluvlastníci musí podat za svůj podíl','A18 samostatná větev s minimem','podíl není zcela osvobozen','par_15/odst_4',''),
('A','A17 ostatní spoluvlastníci musí podat za svůj podíl','A21 výpočet úhrnu','všechny podíly zcela osvobozeny','par_15/odst_4',''),
('A','A18 samostatná větev s minimem','A21 výpočet úhrnu','méně než 90 Kč se zvedá na 90 Kč, zvlášť pozemky a stavby','par_15/odst_4',''),
('A','A16 nikdo nepodal','A19 daň z moci úřední podle podílů','bez předchozí výzvy','par_13a/odst_8',''),
('A','A19 daň z moci úřední podle podílů','A18 samostatná větev s minimem','podíl není zcela osvobozen','par_15/odst_4',''),
('A','A19 daň z moci úřední podle podílů','A21 výpočet úhrnu','podíly zcela osvobozeny','par_15/odst_4',''),
('A','A13 přiznání výlučného vlastníka','A21 výpočet úhrnu','','par_11e/odst_1',''),
('A','A14 společné přiznání za všechny','A21 výpočet úhrnu','','par_11e/odst_1',''),
('A','A20 daň vyměřena bez přiznání','A21 výpočet úhrnu','','par_11e/odst_1',''),
('A','A21 výpočet úhrnu','A30 stanoveno, nepředepsáno [konec]','úhrn u jednoho správce < 50 Kč','par_15/odst_3',''),
('A','A21 výpočet úhrnu','A31 jedna splátka','50 až 5 000 Kč, nebo volba zaplatit najednou','par_15/odst_2','31. 5.'),
('A','A21 výpočet úhrnu','A32 dvě splátky','více než 5 000 Kč, ostatní poplatníci','par_15/odst_1/pism_b','31. 5. a 30. 11.'),
('A','A21 výpočet úhrnu','A33 dvě splátky zemědělce','více než 5 000 Kč, zemědělská výroba','par_15/odst_1/pism_a','31. 8. a 30. 11.'),
('A','A31 jedna splátka','A40 zaplaceno [konec]','','par_15/odst_2',''),
('A','A32 dvě splátky','A40 zaplaceno [konec]','','par_15/odst_1/pism_b',''),
('A','A33 dvě splátky zemědělce','A40 zaplaceno [konec]','','par_15/odst_1/pism_a',''),
# B – obec
('B','B0 záměr obce','B1 obecně závazná vyhláška','obec, katastr, městská část, skupina','par_12/odst_1/pism_a',''),
('B','B0 záměr obce','B2 opatření obecné povahy','vymezené nemovité věci','par_12/odst_1/pism_b',''),
('B','B1 obecně závazná vyhláška','B3 platnost do 1. 10.','','par_16a/odst_1','1. 10. předchozího roku'),
('B','B1 obecně závazná vyhláška','B4 platnost po 1. 10.','','par_16a/odst_1',''),
('B','B4 platnost po 1. 10.','B5 náprava do 17. 12.','po výzvě nebo pozastavení','par_16a/odst_2','17. 12. předchozího roku'),
('B','B4 platnost po 1. 10.','B90 pro období se nepřihlíží [konec]','bez nápravného režimu','par_16a/odst_1',''),
('B','B3 platnost do 1. 10.','B6 kontrola účinnosti','','par_16a/odst_3','1. 1.'),
('B','B5 náprava do 17. 12.','B6 kontrola účinnosti','','par_16a/odst_3','1. 1.'),
('B','B6 kontrola účinnosti','B90 pro období se nepřihlíží [konec]','účinnost po 1. 1.','par_16a/odst_3',''),
('B','B6 kontrola účinnosti','B10 koeficient použitelný','účinnost nejpozději 1. 1.','par_16a/odst_3',''),
('B','B2 opatření obecné povahy','B7 označení podle § 12e','','par_12a/odst_2',''),
('B','B2 opatření obecné povahy','B90 pro období se nepřihlíží [konec]','věc není řádně označena','par_12a/odst_2',''),
('B','B7 označení podle § 12e','B8 stejnopis zaslán do 30. 6.','elektronicky','par_16b/odst_1','30. 6. předchozího roku'),
('B','B7 označení podle § 12e','B90 pro období se nepřihlíží [konec]','zasláno po 30. 6.','par_16b/odst_1',''),
('B','B8 stejnopis zaslán do 30. 6.','B10 koeficient použitelný','účinnost nejpozději 1. 1.','par_16b/odst_2','1. 1.'),
('B','B8 stejnopis zaslán do 30. 6.','B90 pro období se nepřihlíží [konec]','účinnost po 1. 1.','par_16b/odst_2',''),
('B','B10 koeficient použitelný','B11 přednost při souběhu','','par_12/odst_5',''),
('B','B11 přednost při souběhu','B12 vstupuje do výpočtu listu [konec]','','par_11d/odst_5',''),
# C – § 19c
('C','C0 stavba v základu daně','C1 dokončena podle dosavadních předpisů','právní moc kolaudace nebo obdobný úkon','par_19c/odst_2','před 1. 1. 2027'),
('C','C0 stavba v základu daně','C2 nedokončena, ale užívána před 1. 1. 2027','','par_19c/odst_1','před 1. 1. 2027'),
('C','C0 stavba v základu daně','C3 novostavba dokončená i užívaná od 1. 1. 2027','','par_10/odst_2',''),
('C','C1 dokončena podle dosavadních předpisů','C10 stará definice (arkýř se počítá)','bez pozdější změny','par_19c/odst_1',''),
('C','C2 nedokončena, ale užívána před 1. 1. 2027','C10 stará definice (arkýř se počítá)','do dokončení','par_19c/odst_1',''),
('C','C10 stará definice (arkýř se počítá)','C11 dokončení nebo změna podle nového práva','','par_19c/odst_4',''),
('C','C10 stará definice (arkýř se počítá)','C21 trvale stará definice [konec]','ke změně nedojde','par_19c/odst_1',''),
('C','C11 dokončení nebo změna podle nového práva','C20 nová definice, celá stavba [konec]','od období započatého dnem dokončení nebo později','par_19c/odst_4','1. 1. následující po dokončení'),
('C','C3 novostavba dokončená i užívaná od 1. 1. 2027','C20 nová definice, celá stavba [konec]','','par_10/odst_2','')]
chyby=[]; G={}
for t in T:
    if t[4] not in elis: chyby.append(('opora chybí v zákoně',t[4]))
    G.setdefault(t[1],[]).append(t)
stavy=sorted({s for t in T for s in t[1:3]}); start=[s for s in stavy if s[1:3].strip()=='0']
cesty=[]
def jdi(s,p,o):
    if s.endswith('[konec]'): cesty.append((p+[s],o)); return
    if s not in G: chyby.append(('slepá ulička',s)); return
    for t in G[s]:
        if t[2] in p: chyby.append(('cyklus',t[1]+' → '+t[2])); continue
        jdi(t[2],p+[s],o+['§ '+t[4].replace('par_','').replace('/odst_',' odst. ').replace('/pism_',' písm. ')])
for s in start: jdi(s,[],[])
for s in stavy:
    if not any(s in c for c,_ in cesty): chyby.append(('nedosažitelný stav',s))
def w(n,h,r):
    with open(here/n,'w',newline='',encoding='utf-8-sig') as f: c=csv.writer(f,delimiter=';'); c.writerow(h); c.writerows(r)
w('prechody.csv',['proces','z','do','podmínka','opora','lhůta','fragment'],[(*t,elis.get(t[4],'')) for t in T])
w('pruchody.csv',['č.','proces','cesta','opora'],[(i,c[0][0],' → '.join(c),' | '.join(o)) for i,(c,o) in enumerate(cesty,1)])
r=dict(stavu=len(stavy),prechodu=len(T),pruchodu=len(cesty),podle_procesu={k:sum(c[0][0]==k for c,_ in cesty) for k in 'ABC'},chyby=chyby)
(here/'vysledek_procesu.json').write_text(json.dumps(r,ensure_ascii=False,indent=1),encoding='utf8'); print(json.dumps(r,ensure_ascii=False))
