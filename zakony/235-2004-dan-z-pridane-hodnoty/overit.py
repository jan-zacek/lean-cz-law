"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py. Navíc běží kontrola promítnutí novel, porovnání s úředními vzory přiznání a kontrolního hlášení a čísla příkladů v README."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
def v_readme(v):
    c=v['cisla']; g=json.loads((ROOT/'P2/formulare.json').read_text('utf8')); q=g['priklad']; k=lambda x: f'{x:,}'.replace(',',' ')
    vzory=[f"{k(q['pred_registraci'])} Kč",f"| {q['koef_vzor']} % | {k(q['odpocet_vzor'])} Kč |",f"| {q['koef_se_zapoctenim']} % | {k(q['odpocet_se_zapoctenim'])} Kč |",f"jde o {k(q['odpocet_vzor']-q['odpocet_se_zapoctenim'])} Kč",f"{k(g['koeficient_pripadu'])} případů bez rozdílu",f"{k(g['roku'])} modelových let",f"{g['oprava_porizeni']['vzor']} % místo {g['oprava_porizeni']['zakon']} %"]
    return [*vzory,*c['umrti_20_3'],*c['umrti_10_1'],c['lhuta_94'],f"nejvýš {c['nejvetsi_rozdil']} dnů",f"{c['dnu_b_delsi']} dnů",f"{c['dnu_b_kratsi']} dnů",f"Zbylé {c['dnu_stejne']} dny",f"o {c['rozdil_20_3']} dnů"]
hlavni(ROOT,otisk='801ae0b4910cf2c38d7bd3a818f2b4086e8cdc6d3ef715496d1d7d5b4f870487',moduly=['Zakon235'],vety='Vety235',prehrani='Prehrani235',zneni='2027-01-01',
       skripty=[('P1/novela.py','P1'),('P1/formulare.py','P1'),('P2/formulare.py','P2')],vysledky=['P1/novela.json','P1/formulare.json','P1/odkazy_formularu.csv','P2/formulare.json','P2/formulare.csv'],v_readme=v_readme)
