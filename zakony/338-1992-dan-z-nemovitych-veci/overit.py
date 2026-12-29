"""Spustí kontroly P1–P4 a P6 znovu. python -X utf8 overit.py <lean> <prázdná pracovní složka> [složka s daty P6]
P1 a kalibrace P6 potřebují podklady, které v repozitáři nejsou. Bez nich se přeskočí a výpis to řekne.
Jádro se nemění: skript hlídá jeho otisk a původní verify.py pouští nad kopií."""
import hashlib, json, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root=Path(__file__).resolve().parent; lean,tmp,data=sys.argv[1],Path(sys.argv[2]).resolve(),sys.argv[3] if len(sys.argv)>3 else None
if tmp.exists() and any(tmp.iterdir()): raise SystemExit('Pracovní složka musí být prázdná.')
tmp.mkdir(parents=True,exist_ok=True); t0=time.time()
JADRO='0c87977349ef22e538113db09337d7bc062b7f433b9a052e80c484ad34cf0783'
assert hashlib.sha256((root/'jadro/CzechPropertyTax.lean').read_bytes()).hexdigest()==JADRO,'jádro bylo změněno'
import csv; chybi=[]
for r in csv.DictReader((root/'P0/manifest.csv').read_text('utf-8-sig').splitlines(),delimiter=';'):
    if not (root/'P0/zdroje'/r['soubor']).exists(): chybi.append(r['soubor']); continue
    assert hashlib.sha256((root/'P0/zdroje'/r['soubor']).read_bytes()).hexdigest()==r['sha256'],r['soubor']
P1=not {'zakonyprolidi_338_1992_2027-01-01.html','EPO_DNEDP6.html','GFR_91154_26_zastavena_plocha.pdf'}&set(chybi)
preskoceno=([] if P1 else ['P1/reference.py'])+([] if data else ['P6/kalibrace.py'])
def py(n,*a,env=None):
    p=subprocess.run([sys.executable,'-X','utf8',str(root/n),*map(str,a)],capture_output=True,encoding='utf8',env=env); return n,p.returncode,p.stdout+p.stderr
v=[py('P4/over.py',lean,tmp)]                       # přeloží jádro, ostatní na něj navazují
kopie=tmp/'puvodni'; shutil.copytree(root/'jadro',kopie); (kopie/'verified.json').unlink(); (kopie/'lean-output.txt').unlink()
v419=(kopie/'verify.py').read_text('utf8')          # původní skript trvá na 4.19.0, v kopii se mění jen tyto dva řádky
for a,b in (("require('version 4.19.0,' in version, version)","pass"),("opts = ['-DwarningAsError=true']","opts = ['-DwarningAsError=true','-Dlinter.deprecated=false']")):
    assert v419.count(a)==1,a; v419=v419.replace(a,b)
(kopie/'verify.py').write_text(v419,encoding='utf8')
import os
def puvodni(): p=subprocess.run([sys.executable,'-X','utf8',str(kopie/'verify.py')],capture_output=True,encoding='utf8',env=dict(os.environ,LEAN=lean)); return 'jadro/verify.py',p.returncode,p.stdout+p.stderr
with ThreadPoolExecutor(3) as ex:
    f=[ex.submit(py,'P2/mrizka.py',lean,tmp,5000),ex.submit(puvodni),ex.submit(lambda:[*([py('P1/reference.py')] if P1 else []),py('P1/odkazy.py'),py('P3/proces.py'),py('P3/pruchody.py',lean,tmp),py('P6/domacnosti.py',lean,tmp),*([py('P6/kalibrace.py',data)] if data else [])])]
    v+=[f[0].result(),f[1].result(),*f[2].result()]
for n in preskoceno: print('PŘESKOČENO '+n)
for n,k,o in v: print(('OK    ' if not k else 'CHYBA ')+n); k and print(o[-1500:])
J=lambda p: json.loads((root/p).read_text('utf8')); p2,p3,p4=J('P2/vysledek.json'),J('P3/vysledek_pruchodu.json'),J('P4/vysledek.json')
nev=[k for k in p2['souhrn'] if 'NEVY' in k]+[k for k in p3['podani'] if 'NEVY' in k]+p3['vady']
# verze Leanu mění platformu v názvu a volbu mezi třemi povolenými axiomy (ty hlídá verify.py), výsledky a seznam vět musí sedět
bez=lambda d: {k:list(v) if k=='proofs' else v for k,v in d.items() if k not in ('lean','without_axioms')}
puv=bez(json.loads((kopie/'verified.json').read_text('utf8')))==bez(J('jadro/verified.json')) if (kopie/'verified.json').exists() else False
s=dict(vse_ok=not any(k for _,k,_ in v) and not nev and puv,preskoceno=preskoceno,zdroje_mimo_repozitar=chybi,nevysvetlene=nev,puvodni_zprava_shodna=puv,sekund=round(time.time()-t0),p2=p2['souhrn'],p3=p3['podani'],p4_vet=p4['vet'])
(root/'overeni.json').write_text(json.dumps(s,ensure_ascii=False,indent=1),encoding='utf8'); print(json.dumps(s,ensure_ascii=False,indent=1)); sys.exit(not s['vse_ok'])
