"""Spustí kontroly P1, P2 a P4 znovu a porovná je s uloženými výsledky. Čísla v README musí odpovídat výsledkům.
python -X utf8 overit.py <lean> <prázdná pracovní složka> [--ulozit]"""
import json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root=Path(__file__).resolve().parent; lean,tmp=sys.argv[1],Path(sys.argv[2]).resolve(); ulozit='--ulozit' in sys.argv[3:]
if tmp.exists() and any(tmp.iterdir()): raise SystemExit('Pracovní složka musí být prázdná.')
sys.dont_write_bytecode=True; sys.path.insert(0,str(root/'P2')); import kontrola
P4=root/'P4'; o=tmp/'P4'; (o/'VerejneZakazky').mkdir(parents=True); MOD=['RezimZakazky','ZmenaZavazku']; env=dict(os.environ,LEAN_PATH=str(o))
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
    t=(P4/f'VerejneZakazky/{m}.lean').read_text('utf8'); kod=re.sub(r'/-.*?-/|--[^\n]*','',t,flags=re.S)
    shoda(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|partial)\b',kod),'nedovolený obrat v '+m)
    vety+=[f"{re.search(r'^namespace (.+)$',t,re.M)[1].strip()}.{x}" for x in re.findall(r'^theorem (\w+)',t,re.M)]
with ThreadPoolExecutor(3) as ex:
    p1=ex.submit(subprocess.run,[sys.executable,'-B','-X','utf8',str(root/'P1/odkazy.py'),str(tmp/'P1')],capture_output=True,encoding='utf8')
    list(ex.map(lambda m:beh(*L,'-o',o/f'VerejneZakazky/{m}.olean',f'VerejneZakazky/{m}.lean'),MOD)); shoda(p1.result().returncode==0,'P1 '+p1.result().stderr[-1500:])
(o/'Axiomy.lean').write_text(''.join(f'import VerejneZakazky.{m}\n' for m in MOD)+''.join(f'#print axioms {v}\n' for v in vety),encoding='utf8')
cekam=list(kontrola.radky()); vstup=[';'.join(x.split(';')[:-kontrola.VYSLEDKU[x[0]]]) for x in cekam]
(o/'vstup.txt').write_text('\n'.join(vstup)+'\n',encoding='utf8',newline='\n')
with ThreadPoolExecutor(2) as ex: a,b=ex.submit(beh,*L,o/'Axiomy.lean'),ex.submit(beh,*L,'--run','PrehraniZakazky.lean',o/'vstup.txt'); ax,radky=a.result(),b.result().splitlines()
for v in vety:
    m=re.search(rf"'{re.escape(v)}' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",ax); shoda(m,'chybí výpis axiomů '+v)
    shoda({x.strip() for x in (m[2] or '').split(',') if x.strip()}<={'propext','Classical.choice','Quot.sound'},'axiomy '+v)
# Lean proti výpočtu z textu předpisů
shoda(len(radky)==len(cekam),f'počet řádků {len(radky)} a {len(cekam)}'); rozdily=[(x,y) for x,y in zip(cekam,radky) if x!=y]; shoda(not rozdily,f'{len(rozdily)} rozdílů, první {rozdily[:2]}')
poc=lambda p: sum(bool(re.match(p,x)) for x in cekam)
shoda(min(poc(r'R;.*;M;'),poc(r'R;.*;P;0$'),poc(r'R;.*;P;1$'),poc(r'R;.*;N;'),poc(r'V;.*;1$'),poc(r'V;.*;0$'),poc(r'M;.*;1$'),poc(r'M;.*;0$'),poc(r'N;[^;]*;[^;]*;1;'),poc(r'N;[^;]*;[^;]*;0;'))>200,'některý výsledek je ve vzorku málo zastoupený')
c=kontrola.cisla(); odk=[r.split(';') for r in (tmp/'P1/souhrn.csv').read_text('utf-8-sig').splitlines()[1:]]; zak=next(r for r in odk if r[0]=='134_2016_zneni_2027-01-01')
v=dict(vet=len(vety),porovnanych_radku=len(cekam),**c,odkazu=sum(int(r[1]) for r in odk if r[0]!='134_2016_zneni_2025-04-03'),odkazu_v_zakone=int(zak[1]),odkazu_bez_cile=sum(int(r[5]) for r in odk if r[0]!='134_2016_zneni_2025-04-03'))
(tmp/'vysledek.json').write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
SOUBORY={'P1/souhrn.csv':'P1/souhrn.csv','P1/bez_cile.csv':'P1/bez_cile.csv','P1/znacky_esbirky.csv':'P1/znacky_esbirky.csv','vysledek.json':'vysledek.json'}
if ulozit:
    for s,d in SOUBORY.items(): shutil.copy(tmp/s,root/d)
norm=lambda p: p.read_bytes().replace(b'\r\n',b'\n') if p.exists() else None
ruzne=[d for s,d in SOUBORY.items() if norm(tmp/s)!=norm(root/d)]
# README jsou psaná ručně, čísla v nich hlídá tato kontrola
f=lambda n: f'{n:,}'.replace(',',' '); kc=lambda n: f(n)+' Kč'
def chybejici(p,texty):
    R=p.read_text('utf8').replace('\xa0',' ') if p.exists() else ''
    return [f'{p.parent.name}: {x}' for x in texty if x not in R]
chybi=chybejici(root/'README.md',[f"{v['vet']} vět",f"{f(v['porovnanych_radku'])} případů",f"{f(v['odkazu'])} odkazů",f"{v['odkazu_bez_cile']} odkaz bez cíle",kc(c['maly_dodavky_sluzby']),kc(c['maly_stavby']),kc(c['limit_ustredni']),kc(c['limit_ostatni']),kc(c['limit_stavby']),kc(c['strop_zpr'])])
Zk=root.parents[1]/'zakony'
chybi+=chybejici(Zk/'134-2016-zadavani-verejnych-zakazek/README.md',[f"{f(v['odkazu_v_zakone'])} odkazů",kc(c['odstup_ustredni']),kc(c['zlom_stavby']-1),kc(c['castka_casti_dodavky']),kc(c['maly_dodavky_sluzby']),kc(c['limit_stavby'])])
chybi+=chybejici(Zk/'172-2016-financni-limity-verejnych-zakazek/README.md',[kc(c['limit_sektor_obrana']),kc(c['limit_socialni']),kc(c['limit_ustredni']),kc(c['odstup_ustredni'])])
print(json.dumps(dict(vse_ok=not ruzne and not chybi,rozdilne_soubory=ruzne,v_readme_nesedi=chybi,**v),ensure_ascii=False)); sys.exit(bool(ruzne or chybi))
