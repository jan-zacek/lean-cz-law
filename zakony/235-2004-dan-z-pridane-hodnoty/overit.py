"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py. Navíc běží kontrola promítnutí novel a čísla příkladů v README."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
def v_readme(v):
    c=v['cisla']; return [*c['umrti_20_3'],*c['umrti_10_1'],c['lhuta_94'],f"nejvýš {c['nejvetsi_rozdil']} dnů",f"{c['dnu_b_delsi']} dnů",f"{c['dnu_b_kratsi']} dnů",f"zbylé {c['dnu_stejne']} dny",f"o {c['rozdil_20_3']} dnů"]
hlavni(ROOT,otisk='801ae0b4910cf2c38d7bd3a818f2b4086e8cdc6d3ef715496d1d7d5b4f870487',moduly=['Zakon235'],vety='Vety235',prehrani='Prehrani235',zneni='2027-01-01',
       skripty=[('P1/novela.py','P1')],vysledky=['P1/novela.json'],v_readme=v_readme)
