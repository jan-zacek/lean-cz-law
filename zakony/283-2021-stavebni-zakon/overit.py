"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py. Navíc běží kontrola promítnutí novely a odkazů na přečíslovaná místa."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='761ba89cf9af10098d7203b48825c3ac199aeb474ff6d318858a301719aedcc4',moduly=['Zakon283'],vety='Vety283',prehrani='Prehrani283',zneni='2027-01-01',
       skripty=[('P1/novela.py','P1'),('P1/precislovani.py','P1')],vysledky=['P1/precislovani.csv','P1/precislovani.json','P1/novela_nesedi.csv','P1/novela.json'])
