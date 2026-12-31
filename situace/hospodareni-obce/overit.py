"""Spustí kontroly P1, P2 a P4 znovu a porovná je s uloženými výsledky. Čísla v README musí odpovídat výsledkům.
python -X utf8 overit.py <lean> <prázdná pracovní složka> [--ulozit]"""
import json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root=Path(__file__).resolve().parent; lean,tmp=sys.argv[1],Path(sys.argv[2]).resolve(); ulozit='--ulozit' in sys.argv[3:]
if tmp.exists() and any(tmp.iterdir()): raise SystemExit('Pracovní složka musí být prázdná.')
sys.dont_write_bytecode=True; sys.path.insert(0,str(root/'P2')); import kontrola
P4=root/'P4'; o=tmp/'P4'; (o/'HospodareniObce').mkdir(parents=True); MOD=['DluhObce','RozdeleniDani']; env=dict(os.environ,LEAN_PATH=str(o))
def shoda(x,co):
    if not x: raise SystemExit('Neshoda: '+co)
def beh(*a):
    r=subprocess.run([*map(str,a)],cwd=P4,env=env,capture_output=True,encoding='utf8')
    if r.returncode: raise SystemExit((r.stdout+r.stderr)[:5000])
    return r.stdout
L=(lean,'-DwarningAsError=true')
# Důkazy: přeložit, zakázané obraty, axiomy
vety=[]
for m in MOD:
    t=(P4/f'HospodareniObce/{m}.lean').read_text('utf8'); kod=re.sub(r'/-.*?-/|--[^\n]*','',t,flags=re.S)
    shoda(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|partial)\b',kod),'nedovolený obrat v '+m)
    vety+=[f"{re.search(r'^namespace (.+)$',t,re.M)[1].strip()}.{x}" for x in re.findall(r'^theorem (\w+)',t,re.M)]
with ThreadPoolExecutor(3) as ex:
    p1=ex.submit(subprocess.run,[sys.executable,'-B','-X','utf8',str(root/'P1/odkazy.py'),str(tmp/'P1')],capture_output=True,encoding='utf8')
    list(ex.map(lambda m:beh(*L,'-o',o/f'HospodareniObce/{m}.olean',f'HospodareniObce/{m}.lean'),MOD)); shoda(p1.result().returncode==0,'P1 '+p1.result().stderr[-1500:])
(o/'Axiomy.lean').write_text(''.join(f'import HospodareniObce.{m}\n' for m in MOD)+''.join(f'#print axioms {v}\n' for v in vety),encoding='utf8')
cekam=list(kontrola.radky()); vstup=[';'.join(x.split(';')[:-1]) if x[0] in 'DN' else x[0] for x in cekam]
(o/'vstup.txt').write_text('\n'.join(vstup)+'\n',encoding='utf8',newline='\n')
with ThreadPoolExecutor(2) as ex: a,b=ex.submit(beh,*L,o/'Axiomy.lean'),ex.submit(beh,*L,'--run','PrehraniObce.lean',o/'vstup.txt'); ax,radky=a.result(),b.result().splitlines()
for v in vety:
    m=re.search(rf"'{re.escape(v)}' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",ax); shoda(m,'chybí výpis axiomů '+v)
    shoda({x.strip() for x in (m[2] or '').split(',') if x.strip()}<={'propext','Classical.choice','Quot.sound'},'axiomy '+v)
# Lean proti výpočtu z textu zákona
shoda(len(radky)==len(cekam),f'počet řádků {len(radky)} a {len(cekam)}'); rozdily=[(x,y) for x,y in zip(cekam,radky) if x!=y]; shoda(not rozdily,f'{len(rozdily)} rozdílů, první {rozdily[:2]}')
c=kontrola.cisla(); shoda(c.pop('vahy_mest_stejne'),'váhy v § 4 odst. 2 a 5')
pozast=sum(x[0]=='D' and not x.endswith(';0') for x in cekam); shoda(pozast>500,'málo případů s pozastavením')
odk=[r.split(';') for r in (tmp/'P1/souhrn.csv').read_text('utf-8-sig').splitlines()[1:]]
v=dict(vet=len(vety),porovnanych_radku=len(cekam),pripadu_s_pozastavenim=pozast,**c,odkazu=sum(int(r[1]) for r in odk),odkazu_neurceno=sum(int(r[4]) for r in odk),odkazu_bez_cile=sum(int(r[5]) for r in odk))
(tmp/'vysledek.json').write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
SOUBORY={'P1/souhrn.csv':'P1/souhrn.csv','P1/bez_cile.csv':'P1/bez_cile.csv','vysledek.json':'vysledek.json'}
if ulozit:
    for s,d in SOUBORY.items(): shutil.copy(tmp/s,root/d)
norm=lambda p: p.read_bytes().replace(b'\r\n',b'\n') if p.exists() else None
ruzne=[d for s,d in SOUBORY.items() if norm(tmp/s)!=norm(root/d)]
# README je psané ručně, čísla v něm hlídá tato kontrola
R=(root/'README.md').read_text('utf8').replace('\xa0',' ') if (root/'README.md').exists() else ''; f=lambda n: f'{n:,}'.replace(',',' ')
chybi=[k for k,x in {'vet':f"{v['vet']} vět",'porovnanych_radku':f"{f(v['porovnanych_radku'])} výsledků",'pripadu_s_pozastavenim':f"{f(pozast)} případech",'roky_na_polovinu':f"za {v['roky_na_polovinu']} let",
 'zbytek_po_10_letech':f"{f(v['zbytek_po_10_letech'])} Kč",'odkazu':f"{f(v['odkazu'])} odkazů",'odkazu_neurceno':f"{v['odkazu_neurceno']} program neurčil",'odkazu_bez_cile':f"{v['odkazu_bez_cile']} odkazy bez cíle",'lhuta':f"{v['nejkratsi_lhuta']} až {v['nejdelsi_lhuta']} dnů"}.items() if x not in R]
kc=lambda x: f'{x:,.2f}'.replace(',',' ').replace('.',',').replace(',00','')+' Kč'
pz=kontrola.pozastaveno(65_000_000,400_000_000,65_000_000-249_999,400_000_000,False); po=kontrola.sazba*kontrola.rozdil(65_000_000,400_000_000)
ZAK={'243-2000-rozpoctove-urceni-dani':[kc(float(pz)),kc(float(po))]+['0'+str(float(x)).replace('.',',')[1:].ljust(5,'0') for x in kontrola.obce_vahy+kontrola.kraje_vahy],'23-2017-rozpoctova-odpovednost':[kc(float(po)),f"za {v['roky_na_polovinu']} let",kc(v['zbytek_po_10_letech'])],'218-2000-rozpoctova-pravidla':[f"{v['nejkratsi_lhuta']} až {v['nejdelsi_lhuta']} dnů"],'250-2000-uzemni-rozpocty':[],'90-1995-jednaci-rad-snemovny':[]}
for z,texty in ZAK.items():
    q=(root.parents[1]/'zakony'/z/'README.md').read_text('utf8').replace('\xa0',' '); r=next(r for r in odk if r[0].startswith('_'.join(z.split('-')[:2])+'_'))
    chybi+=[f'{z}: {x}' for x in [*texty,f'{r[1]} odkaz'] if x not in q]
# P6: čísla o skutečných obcích v textech musí odpovídat souhrnům
Q=json.loads((root/'P6/obce.json').read_text('utf8')); az=lambda x: f'{x[0]} až {x[1]}' if x[0]!=x[1] else str(x[0]); N=Q['nesplnily']; r25=N['2025']
nespl=lambda y: f"{N[y]['urad']} | {az(N[y]['podle_splatek'])} | {az(N[y]['podle_cisteho_snizeni'])} |"
nad=f"asi {Q['obce_nad_limitem']['2025']['urad']} obcí"; obe=f"u {az(Q['splatky_stacily_ciste_snizeni_ne_2025'])} obcí"
trvani=[f"{Q['stale_nad_2019_2025']} obcí",f" {Q['z_toho_kazdy_rok_dost_snizily']} pokaždé snížilo",f"Z {Q['nad_limitem_2019']} obcí nad limitem",f"pod limitem {Q['z_toho_pod_limitem_2025']}",f"Z {Q['nove_nad_limitem_2020_2025']} nových překročení"]
if Q['chybelo_mene_nez_1000_kc_2020_2025']!=1 or Q['neshod_modelu']: chybi.append('P6: jediný případ pod 1 000 Kč nebo shoda modelu')
P6={'situace/hospodareni-obce/P6':[*(f"| {y} | {az(x['nas_vypocet'])} | {x['urad']} | "+(nespl(y) if y in N else '') for y,x in Q['obce_nad_limitem'].items()),*trvani,obe,f"{nad} z {f(Q['obci_v_monitoringu_2025'])}",f"v {Q['nesplneni_podle_cisteho_snizeni_2020_2025']} případech",
  f"jich bylo {Q['z_toho_bez_rustu_dluhu']}, ve {Q['z_toho_vypadl_nejsilnejsi_rok']} z nich",f"by jich {Q['bez_rustu_prijmu_by_zustalo_nad']} z nich",f"Z {Q['nad_limitem_2025_s_uctem_459']} obcí nad limitem včetně účtu 459 jich má {Q['z_toho_do_2000_obyvatel']} ",f"{f(Q['dvojic_let_v_modelu'])} skutečných dvojic"],
 'situace/hospodareni-obce':[nad,f"nesplnilo {az(r25['podle_cisteho_snizeni'])} obcí, ministerstvo jich napočítalo {r25['urad']}"],
 'zakony/23-2017-rozpoctova-odpovednost':[*(f'| {y} | {nespl(y)}' for y in N),*trvani,obe,f"asi o {Q['propocet_pozastaveni_2025_mil_kc']} milionů Kč",f"nastalo {Q['z_toho_bez_rustu_dluhu']}"]}
for z,texty in P6.items():
    q=(root.parents[1]/z/'README.md').read_text('utf8').replace('\xa0',' '); chybi+=[f'{z}: {x}' for x in texty if x not in q]
print(json.dumps(dict(vse_ok=not ruzne and not chybi,rozdilne_soubory=ruzne,v_readme_nesedi=chybi,**v),ensure_ascii=False)); sys.exit(bool(ruzne or chybi))
