"""P6 – kontrola na skutečných datech. python kalibrace.py <složka se staženými daty, viz vstupy v kalibrace.json>
Ověřuje: 1) výnos položky 1511 v rozpočtech obcí 2025, 2) zda změna sazeb od 2024 vysvětlí růst proti daňové statistice 2023,
3) mechanické scénáře bez reakce poplatníků. Žádný výstup není prognóza."""
import csv, io, json, sys, zipfile, hashlib
from collections import defaultdict
from pathlib import Path
D=Path(sys.argv[1]); here=Path(__file__).resolve().parent
def radky(z,f):
    with zipfile.ZipFile(D/z) as Z, Z.open(f) as h: yield from csv.reader(io.TextIOWrapper(h,'utf8'),delimiter=';')
num=lambda s: float(s.strip().replace(',','.') or 0)
# 1) výnos podle obcí
# Praha: výkaz města je konsolidovaný a obsahuje i městské části, ty se proto do úhrnu nepřičítají, jen vypisují.
vyn=defaultdict(float); rozp=defaultdict(float); mc=defaultdict(float)
for z,f in (('2025_12_Data_CSUIS_FINM.zip','FINM201_2025012.csv'),('2025_12_Data_CSUIS_FINMMC.zip','FINM201_MC_2025012.csv')):
    it=radky(z,f); next(it)
    for r in it:
        if r[9]=='1511':
            if '_MC_' in f: mc[r[3]]+=num(r[12])
            else: vyn[r[3]]+=num(r[12]); rozp[r[3]]+=num(r[11])
info={}
with open(D/'CIS_UCJED.CSV',encoding='utf8',newline='') as h:
    it=csv.reader(h,delimiter=';'); H=next(it); ix=lambda s: next(i for i,x in enumerate(H) if s in x)
    iu,ido,ip,it_,im=ix('ZC_UCJED Ú'),ix('DATETO'),ix('ZC_POCOB'),ix('TXTXL'),ix('CITY_1')
    for r in it:
        if (r[iu] in vyn or r[iu] in mc) and (r[iu] not in info or r[ido]>info[r[iu]][0]): info[r[iu]]=(r[ido],int(num(r[ip])),r[it_],r[im])
praha=next(v for u,v in vyn.items() if 'HLAVNÍ MĚSTO PRAHA' in info[u][2].upper())
assert abs(sum(mc.values())-praha)<1e6,'městské části nesedí s výkazem Prahy'
celkem=sum(vyn.values()); PAS=[(0,1000,'do 1 000'),(1000,6000,'1 001–6 000'),(6000,10000,'6 001–10 000'),(10000,25000,'10 001–25 000'),(25000,50000,'25 001–50 000'),(50000,10**9,'nad 50 000 bez Prahy')]
sk=defaultdict(lambda:[0,0,0.0])
for u,v in vyn.items():
    p=info.get(u,('',0,'',''))[1]; n=info.get(u,('','','',''))[2].upper()
    k='Praha' if 'HLAVNÍ MĚSTO PRAHA' in n or p>10**6 else 'bez údaje o obyvatelích' if not p else next(t for a,b,t in PAS if a<p<=b)
    sk[k][0]+=1; sk[k][1]+=p; sk[k][2]+=v
# 2) změna sazeb 2023 -> 2024+ ; poměry z archivu P0 (znění 2021–2023 proti znění 2027)
S23={}
with open(D/'Danova_statistika_DNV.csv',encoding='utf8') as h:
    roky=defaultdict(float)
    for r in csv.DictReader(h):
        roky[r['Rok']]+=float(r['Daň'])/1e6
        if r['Rok']=='2023': S23[r['Druh nemovité věci'].split(' - ')[0]]=float(r['Daň'])/1e6
P={'A':1.35/.75,'B':.45/.25,'C':.45/.25,'D':None,'E':.35/.20,'F':3.5/2,'G':.35/.20,'X':1.8/1,'Y':9/5,'H':3.5/2,'I':3.5/2,'J':11/6,'K':3.5/2,
   'L':14.5/8,'M-O':18/10,'P':11/6,'R':3.5/2,'S-U':18/10,'V':14.5/8,'Z':3.5/2}
P['D']=.35/.25  # rybníky: procento z ceny nahrazeno pevnou sazbou, podíl na výnosu zanedbatelný
mech={k:v*P[k] for k,v in S23.items()}; m=sum(mech.values())
# 3) scénáře nad strukturou 2023 přepočtenou na úhrn 2025
uhrn=celkem/1e9; skut={k:v/m*uhrn for k,v in mech.items()}
zem=skut['A']+skut['B']; pod=sum(skut[k] for k in ('X','Y','M-O','S-U')); STAT=1-.2593-.1023
ik=(uhrn-zem)*.1; ikp=pod*.1
out=dict(vynos_1511_2025_mld=round(uhrn,3),praha_mestske_casti_mil={info[u][2]:round(v/1e6,1) for u,v in sorted(mc.items(),key=lambda x:-x[1])[:8]},obci=len(vyn),
 rozpocet_po_zmenach_2025_mld=round(sum(rozp.values())/1e9,3),
 skupiny={k:dict(obci=a,obyvatel=b,vynos_mld=round(c/1e9,3),na_obyvatele_Kc=round(c/b) if b else None) for k,(a,b,c) in sorted(sk.items(),key=lambda t:-t[1][2])},
 statistika_mld={k:round(v,3) for k,v in roky.items()},
 mechanicky_z_2023_mld=round(m,3),rust_sazeb=round(m/roky['2023'],3),skutecny_rust=round(uhrn/roky['2023'],3),nevysvetleno_mld=round(uhrn-m,3),nevysvetleno_proc=round((uhrn/m-1)*100,1),
 odhad_struktury_2025_mld={k:round(v,2) for k,v in skut.items()},
 scenar_IK_1_1=dict(obce_mld=round(ik,3),z_toho_podnikatele_mld=round(ikp,3),stat_primo_mld=0,stat_neprimo_dan_z_prijmu_mld=round(-ikp*.21*STAT,3),obce_kraje_neprimo_mld=round(-ikp*.21*(1-STAT),3)),
 vstupy={f:hashlib.sha256((D/f).read_bytes()).hexdigest() for f in ('Danova_statistika_DNV.csv','2025_12_Data_CSUIS_FINM.zip','2025_12_Data_CSUIS_FINMMC.zip','CIS_UCJED.CSV')})
(here/'kalibrace.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf8')
with open(here/'vynos_podle_obci_2025.csv','w',newline='',encoding='utf-8-sig') as h:
    w=csv.writer(h,delimiter=';'); w.writerow(['účetní jednotka','název','obyvatel','výnos 1511 v Kč','Kč na obyvatele'])
    for u,v in sorted(vyn.items(),key=lambda t:-t[1]): i=info.get(u,('',0,'','')); w.writerow([u,i[2],i[1],round(v),round(v/i[1]) if i[1] else ''])
print(json.dumps({k:v for k,v in out.items() if k!='vstupy'},ensure_ascii=False,indent=1)); print([(info[u][2],info[u][1],round(v/1e6)) for u,v in sorted(vyn.items(),key=lambda t:-t[1])[:6]])
