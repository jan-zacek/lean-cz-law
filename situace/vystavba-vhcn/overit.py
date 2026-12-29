"""Spustí kontroly P1–P4 znovu a porovná je s uloženými výsledky.
python -X utf8 overit.py <lean> <prázdná pracovní složka> [--ulozit]
Vše vzniká v pracovní složce. S volbou --ulozit se výsledky přepíšou i v repozitáři, jinak se rozdíl hlásí jako chyba."""
import json, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root=Path(__file__).resolve().parent; lean,tmp=sys.argv[1],Path(sys.argv[2]).resolve(); ulozit='--ulozit' in sys.argv[3:]
if tmp.exists() and any(tmp.iterdir()): raise SystemExit('Pracovní složka musí být prázdná.')
tmp.mkdir(parents=True,exist_ok=True); t0=time.time()
def py(n,*a):
    p=subprocess.run([sys.executable,'-B','-X','utf8',str(root/n),*map(str,a)],capture_output=True,encoding='utf8'); return n,p.returncode,p.stdout+p.stderr
def rada(*kroky):
    v=[]
    for k in kroky:
        v.append(py(*k))
        if v[-1][1]: break
    return v
with ThreadPoolExecutor(3) as ex:
    f=[ex.submit(rada,('P1/graf.py',tmp/'P1'),('P1/vazby.py',tmp/'P1')),ex.submit(rada,('P2/kontrola.py',tmp/'P2')),ex.submit(rada,('P3/proces.py',tmp/'P3'),('P3/pruchody.py',tmp/'P3'))]
    v=[x for q in f for x in q.result()]
if not any(k for _,k,_ in v): v+=rada(('P4/over.py',lean,tmp))
for n,k,o in v: print(('OK    ' if not k else 'CHYBA ')+n); k and print(o[-2000:])
if any(k for _,k,_ in v): raise SystemExit(1)
# Ukládají se jen menší výsledky. Úplné tabulky vzniknou v pracovní složce.
SOUBORY=['P1/souhrn.csv','P1/predpisy.csv','P1/duplicity.csv','P1/kontrola.csv','P1/zmena_dostupnosti.csv','P1/casove_signaly.csv','P1/testy.csv','P1/testy_revize.csv',
 'P2/vysledky.csv','P2/pravidla.csv','P2/vysledek.json','P3/stavy.csv','P3/prechody.csv','P3/publikace.csv','P3/stopa.csv','P3/kalendar.csv','P3/souhrn.csv','P3/vysledek_procesu.json','P3/vysledek_pruchodu.json','P4/vysledek.json']
norm=lambda p: json.loads(p.read_text('utf8')) if p.suffix=='.json' else p.read_bytes().replace(b'\r\n',b'\n')
if ulozit:
    for s in SOUBORY: shutil.copy(tmp/s,root/s)
if ulozit and py('P5/prehledy.py')[1]: raise SystemExit(py('P5/prehledy.py')[2])
rozdily=[s for s in SOUBORY if not (root/s).exists() or norm(tmp/s)!=norm(root/s)]
p4=json.loads((tmp/'P4/vysledek.json').read_text('utf8')); s=dict(vse_ok=not rozdily,rozdily=rozdily,vet=p4['vet'],shodne_radky_lean_python=p4['shodne_celkem'],sekund=round(time.time()-t0))
print(json.dumps(s,ensure_ascii=False)); sys.exit(bool(rozdily))
