"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='cd6c70900493a4912badd8a94861ee9699251765f075263a0caae53a578a8192',moduly=['Zakon416'],vety='Vety416',prehrani='Prehrani416',zneni='2027-01-01')
