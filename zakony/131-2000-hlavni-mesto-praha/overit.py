"""Spustí kontroly P1, P2 a P4 znovu a porovná je s uloženými výsledky. Čísla v README musí odpovídat výsledkům.
python -X utf8 overit.py <lean> <prázdná pracovní složka> [--ulozit]"""
import hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parent; lean,tmp=sys.argv[1],Path(sys.argv[2]).resolve(); ulozit='--ulozit' in sys.argv[3:]
if tmp.exists() and any(tmp.iterdir()): raise SystemExit('Pracovní složka musí být prázdná.')
sys.dont_write_bytecode=True; sys.path.insert(0,str(root/'P2')); import kontrola
J=root/'jadro'; P4=root/'P4'; o=tmp/'P4'; (o/'HlavniMestoPraha').mkdir(parents=True); MOD=['Organy','Rozhodovani']; env=dict(os.environ,LEAN_PATH=str(o))
OTISK_JADRA='3a3a4ee5df8711f235c936506ad1d88ecd1140ef66f8368062099ecd7e6c3e0b'
def shoda(x,co):
    if not x: raise SystemExit('Neshoda: '+co)
def beh(*a,cwd=J):
    r=subprocess.run([*map(str,a)],cwd=cwd,env=env,capture_output=True,encoding='utf8')
    if r.returncode: raise SystemExit((r.stdout+r.stderr)[:5000])
    return r.stdout
L=(lean,'-DwarningAsError=true')
# Jádro: otisk, zakázané obraty, překlad
otisk=hashlib.sha256(b''.join((J/f'HlavniMestoPraha/{m}.lean').read_bytes().replace(b'\r\n',b'\n') for m in MOD)).hexdigest()
if '--otisk' in sys.argv: print(otisk)
shoda(otisk==OTISK_JADRA,'jádro se změnilo, otisk '+otisk)
for p in [*(J/f'HlavniMestoPraha/{m}.lean' for m in MOD),P4/'VetyPraha.lean',P4/'PrehraniPraha.lean']:
    kod=re.sub(r'/-.*?-/|--[^\n]*','',p.read_text('utf8'),flags=re.S)
    shoda(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|partial)\b',kod),'nedovolený obrat v '+p.name)
for m in MOD: beh(*L,'-o',o/f'HlavniMestoPraha/{m}.olean',f'HlavniMestoPraha/{m}.lean')
beh(*L,'-o',o/'HlavniMestoPraha.olean','HlavniMestoPraha.lean'); beh(*L,'-o',o/'VetyPraha.olean','VetyPraha.lean',cwd=P4)
# Věty: jen standardní axiomy
t=(P4/'VetyPraha.lean').read_text('utf8'); vety=[f"Praha.Vety.{x}" for x in re.findall(r'^theorem (\w+)',t,re.M)]
(o/'Axiomy.lean').write_text('import VetyPraha\n'+''.join(f'#print axioms {v}\n' for v in vety),encoding='utf8'); ax=beh(*L,o/'Axiomy.lean',cwd=P4)
for v in vety:
    m=re.search(rf"'{re.escape(v)}' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",ax); shoda(m,'chybí výpis axiomů '+v)
    shoda({x.strip() for x in (m[2] or '').split(',') if x.strip()}<={'propext','Classical.choice','Quot.sound'},'axiomy '+v)
# Lean proti výpočtu z textu zákona
cekam=list(kontrola.radky()); pole=lambda x: {'Z':2,'F':3,'H':2}.get(x[0],3)
(o/'vstup.txt').write_text('\n'.join(';'.join(x.split(';')[:pole(x)]) for x in cekam)+'\n',encoding='utf8',newline='\n')
radky=beh(*L,'--run','PrehraniPraha.lean',o/'vstup.txt',cwd=P4).splitlines()
shoda(len(radky)==len(cekam),f'počet řádků {len(radky)} a {len(cekam)}'); rozdily=[(x,y) for x,y in zip(cekam,radky) if x!=y]; shoda(not rozdily,f'{len(rozdily)} rozdílů, první {rozdily[:2]}')
# P1: odkazy uvnitř zákona
r=subprocess.run([sys.executable,'-B','-X','utf8',str(root/'P1/odkazy.py'),str(tmp/'P1')],capture_output=True,encoding='utf8'); shoda(r.returncode==0,'P1 '+r.stderr[-1500:])
odk=(tmp/'P1/souhrn.csv').read_text('utf-8-sig').splitlines()[1].split(';')
c=kontrola.cisla()
v=dict(vet=len(vety),porovnanych_radku=len(cekam),**c,odkazu=int(odk[1]),odkazu_neurceno=int(odk[4]),odkazu_bez_cile=int(odk[5]))
(tmp/'overeni.json').write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
SOUBORY={'P1/souhrn.csv':'P1/souhrn.csv','P1/bez_cile.csv':'P1/bez_cile.csv','overeni.json':'overeni.json'}
if ulozit:
    for s,d in SOUBORY.items(): shutil.copy(tmp/s,root/d)
norm=lambda p: p.read_bytes().replace(b'\r\n',b'\n') if p.exists() else None
ruzne=[d for s,d in SOUBORY.items() if norm(tmp/s)!=norm(root/d)]
# README je psané ručně, čísla v něm hlídá tato kontrola
R=(root/'README.md').read_text('utf8').replace('\xa0',' ') if (root/'README.md').exists() else ''; f=lambda n: f'{n:,}'.replace(',',' ')
shoda(c['rada_trva_a_neusnese_se']==[6,8] and c['zbytkove_castky_u_dvojic']==['ucast:2500000000'],'nálezy N1 a N2 vyšly z textu jinak')
chybi=[k for k,x in {'vet':f"{v['vet']} vět",'porovnanych_radku':f"{f(v['porovnanych_radku'])} výsledků",'odkazu':f"{v['odkazu']} odkazů",'odkazu_neurceno':f"{v['odkazu_neurceno']} program neurčil",
 'odkazu_bez_cile':f"{v['odkazu_bez_cile']} odkazy bez cíle",'hranic':f"{v['hranic']} různých částek",'jednani':f"{v['jednani']} druhů jednání",'devet':f"aspoň {v['nejmensi_zmc_pro_devet']} členů"}.items() if x not in R]
print(json.dumps(dict(vse_ok=not ruzne and not chybi,rozdilne_soubory=ruzne,v_readme_nesedi=chybi,nevysvetlene=[],**v),ensure_ascii=False)); sys.exit(bool(ruzne or chybi))
