"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py. Navíc běží srovnání s předpisy EU a hlídají se čísla příkladů v README."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
def v_readme(v):
    c=v['cisla']; u=c['ucinnost']; p=c['pokuty']; k=lambda x: f'{x:,}'.replace(',',' '); t=lambda x: f'{x/1000:,.2f}'.replace(',',' ').replace('.',',').rstrip('0').rstrip(',')
    if not c['podstat']==c['sazeb']==c['uradu']: raise SystemExit('přestupek nemá právě jednu sazbu a jeden úřad')
    if c['urady']!={'l':2,'q':2,'h':4}: raise SystemExit('nález N9: úřady se změnily')
    return [f"{c['mezera_dnu']} dnů",*(f'| {n} | {u[x][0]} % | {u[x][1]} % | {u[x][2]} % |' for n,x in (('olověné','o'),('niklkadmiové','n'),('lithiové','l'),('ostatní','j'))),
            f"| klesá: 120, 100 a 100 t, letos 40 t | {t(c['klesa'][0])} t | {t(c['klesa'][1])} t |",f"| roste: 40, 100 a 100 t, letos 120 t | {t(c['roste'][0])} t | {t(c['roste'][1])} t |",
            f"přílohy č. 2 je {c['cil']} %",f"{c['sber'][2027]} % do 31. prosince 2027",f"odebrat {t(c['panely'])} t",f"stačí {t(c['novacek'][0])} t",f"musí odebrat {t(c['novacek'][1])} t",f"nejméně {c['kauce']} % ročních nákladů",
            f"pokuta do {k(p['N1'])} Kč",f"pokutou do {k(p['N6'])} Kč",f"ale pokuta do {k(p['N10'])} Kč",f"všech {c['podstat']} skutkových podstat"]
hlavni(ROOT,otisk='46f93ba87e0f6583f8a38337b3acd92cdd758c795889cfba8a2ba79f0d78ccfc',moduly=['Zakon542'],vety='Vety542',prehrani='Prehrani542',zneni='2025-07-01',skripty=[('P2/predpisy_eu.py','P2')],vysledky=['P2/predpisy_eu.json'],v_readme=v_readme)
