"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py. Navíc běží kontrola promítnutí novely, porovnání seznamů odpadů ve vyhlášce, kódů s Katalogem odpadů a seznamem EU, pravidel s předpisy EU a čísla příkladů v README."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
def v_readme(v):
    c=v['cisla']; s=json.loads((ROOT/'P2/seznamy.json').read_text('utf8')); p=c['pokuty']; k=lambda x: f'{x:,}'.replace(',',' '); t,n,m,o=c['technologicky'],c['nebezpecny'],c['material'],c['obci_z_tuny']; slovy={10:'deset',24:'24'}
    if not c['podstat']==c['sazeb']==c['uradu']: raise SystemExit('přestupek nemá právě jednu sazbu a jeden úřad')
    return [f'| technologický a recyklovatelný | {k(t[0])} Kč/t | {k(t[1])} Kč/t | {k(t[2])} Kč/t |',f'| nebezpečný a recyklovatelný | {k(n[1])} Kč/t | {k(n[0])} Kč/t | {k(n[2])} Kč/t |',f'rozdíl {k(t[1]-t[0])} Kč',
            f'| {k(m[0])} Kč |',f'| {k(m[1])} Kč |',f'jde o {k(m[1]-m[0])} Kč za čtvrtletí',f'{o[0]} Kč v roce 2021, {o[1]} Kč v roce 2027 a {o[2]} Kč od roku 2029',f"limit {k(c['mnozstvi_obce'])} t a ušetří nejvýš {k(c['uspora_obce'])} Kč",f"všech {c['podstat']} skutkových podstat",
            f"liší o {k(c['rozdil_vyuzitelny_zbytkovy'])} Kč za tunu",f"Pokuta do {k(p['N1 fyzická osoba'])} Kč pro fyzickou osobu a do {k(p['N1 firma'])} Kč pro firmu",f"ale pokuta do {k(p['N2'])} Kč míří",f"písmeno e) s pokutou do {k(p['N6'])} Kč",f"potrestán pokutou do {k(p['N8'])} Kč",*c['radky_let'],f"je {s['recyklovatelnych']} recyklovatelných odpadů",f"je {s['technologickych']} technologických",f"řadí {slovy.get(s['v_obou_seznamech'],s['v_obou_seznamech'])} druhů",f"také {s['recyklovatelnych_nebezpecnych']} nebezpečných"]
hlavni(ROOT,otisk='15b8893bb80e95fcfefc346bc52a367884d34692175c1a09b0046997a87ff6ca',moduly=['Zakon541'],vety='Vety541',prehrani='Prehrani541',zneni='2027-01-01',skripty=[('P1/novela.py','P1'),('P2/seznamy.py','P2'),('P2/kody.py','P2'),('P2/predpisy_eu.py','P2')],vysledky=['P1/novela.json','P2/seznamy.json','P2/seznamy.csv','P2/kody.json','P2/kody.csv','P2/predpisy_eu.json'],v_readme=v_readme)
