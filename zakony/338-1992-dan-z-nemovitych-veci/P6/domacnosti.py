"""P6 – ukázka: sedm modelových poplatníků, čtyři scénáře, výpočet dělá výhradně jádro v Lean (přes P2/Davka.lean).
Ilustrace dopadu na typy, ne statistika. python domacnosti.py <lean.exe> <pracovní složka>"""
import csv, os, subprocess, sys
from pathlib import Path
here=Path(__file__).resolve().parent; lean,tmp=sys.argv[1],Path(sys.argv[2])
B=lambda k,pl,fl='',nb=0:f'B:{k}:{pl}:{pl}:1:1:-:0:{nb}:{fl}'
U=lambda k,pl:f'U:{k}:{pl}:-:-:1:1:0:0'
# (název, kategorie obce 0–6, místní koeficient obce v desetinách, stavby, pozemky (skupina, cena v hal., plocha v setinách m²))
T=[('Byt 82 m², Praha 4',6,15,[U(0,8200)],[]),
('Byt 60 m², město 6–10 tis. obyvatel, MK 1',2,None,[U(0,6000)],[]),
('Dům 120 m² s patrem, dvůr 400 m², zahrada 500 m², obec 1–6 tis., MK 1,5',1,15,[B(0,12000,'10000')],[(9,0,40000),(0,1118,50000)]),
('Dům 100 m², dvůr 300 m², obec do 1 tis., MK 1',0,None,[B(0,10000)],[(9,0,30000)]),
('Chata 50 m², pozemek 400 m², obec do 1 tis., MK 1',0,None,[B(2,5000)],[(9,0,40000)]),
('Provozovna 300 m² se dvěma dalšími patry, město 25–50 tis., MK 1,5',4,15,[B(7,30000,'30000+30000')],[(4,0,50000)]),
('Zemědělec, 100 ha orné půdy (cena 11,18 Kč/m²), obec do 1 tis., MK 1',0,None,[],[(0,1118,100000000)])]
SC=[('Dnes (IK 1,0)',10,0),('IK 1,1',11,0),('Obec zvedne MK o 0,5',10,5),('Obojí',11,5)]
radky=[]; kde=[]
for ti,(n,o,mk,st,po) in enumerate(T):
    for si,(s,ik,d) in enumerate(SC):
        m=mk if not d else (mk or 10)+d; m='-' if m is None else m
        for x in st: radky.append(f'B;{o};0;{m};-;-;-;-;0;1;1;0;{ik};2028;{x}'); kde.append((ti,si))
        for g,c,p in po: radky.append(f'L;{o};0;{m};-;-;-;-;0;1;1;0;{ik};{g};{c};{p}'); kde.append((ti,si))
(tmp/'d.txt').write_text('\n'.join(radky),encoding='utf8',newline='\n')
r=subprocess.run([lean,'--run','Davka.lean',str(tmp/'d.txt'),str(tmp/'do.txt')],cwd=here.parent/'P2',env=dict(os.environ,LEAN_PATH=str(tmp)),capture_output=True,encoding='utf8')
if r.returncode: raise SystemExit(r.stdout+r.stderr)
S={}
for k,v in zip(kde,(tmp/'do.txt').read_text('utf8').splitlines()):
    assert v[0]!='E',v; S[k]=S.get(k,0)+int(v.split()[-1])
with open(here/'modelovi_poplatnici.csv','w',newline='',encoding='utf-8-sig') as h:
    w=csv.writer(h,delimiter=';'); w.writerow(['poplatník',*[s[0]+' (Kč)' for s in SC]])
    for ti,t in enumerate(T): row=[S[ti,i] for i in range(4)]; w.writerow([t[0],*row]); print(t[0],row)
