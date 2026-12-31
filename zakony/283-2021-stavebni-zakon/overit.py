"""Spustí kontroly zákona znovu a porovná je s uloženými výsledky.
python -X utf8 overit.py <lean> <prázdná pracovní složka> [--ulozit]
Zákon nemá vlastní model, cesta k Leanu se proto nepoužije. Je tu kvůli jednotnému volání ze společného běhu.
S volbou --ulozit se výsledky přepíšou i v repozitáři, jinak se rozdíl hlásí jako chyba."""
import json, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parent; tmp=Path(sys.argv[2]).resolve(); ulozit='--ulozit' in sys.argv[3:]
if tmp.exists() and any(tmp.iterdir()): raise SystemExit('Pracovní složka musí být prázdná.')
tmp.mkdir(parents=True,exist_ok=True)
KROKY=[('P1/odkazy.py','P1'),('P1/novela.py','P1'),('P1/precislovani.py','P1'),('P2/pokryti.py','P2')]
SOUBORY=['P1/stavba.csv','P1/esbirka_bez_cile.csv','P1/cteni_bez_cile.csv','P1/znacky_bez_udaje_o_cili.csv','P1/precislovani.csv','P1/precislovani.json','P1/souhrn.json','P1/novela_nesedi.csv','P1/novela.json','P2/pokryti.csv','P2/pokryti.json',('P2/lhuty.csv','P3/lhuty.csv')]
chyby=[]
for skript,kam in KROKY:
    p=subprocess.run([sys.executable,'-B','-X','utf8',str(root/skript),str(tmp/kam)],capture_output=True,encoding='utf8')
    print(('OK    ' if not p.returncode else 'CHYBA ')+skript)
    if p.returncode: chyby.append(skript); print((p.stdout+p.stderr)[-2000:])
lisi=[]
for s in SOUBORY:
    novy,stary=(s,s) if isinstance(s,str) else s
    a=(tmp/novy).read_bytes().replace(b'\r\n',b'\n') if (tmp/novy).exists() else None; b=(root/stary).read_bytes().replace(b'\r\n',b'\n') if (root/stary).exists() else None
    if a is not None and a!=b:
        if ulozit: (root/stary).parent.mkdir(exist_ok=True); (root/stary).write_bytes(a)
        else: lisi.append(stary)
S=J=json.loads((tmp/'P1/souhrn.json').read_text('utf8')) if (tmp/'P1/souhrn.json').exists() else {}
v=dict(vse_ok=not chyby and not lisi,chyby=chyby,lisi_se_od_ulozenych=lisi,nevysvetlene=[] if S.get('neposouzeno')==0 else ['P1: řádky bez posouzení'],preskoceno=[],posouzeno=S.get('posouzeno'))
(root/'overeni.json').write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf8'); print(json.dumps(v,ensure_ascii=False,indent=1)); sys.exit(not v['vse_ok'])
