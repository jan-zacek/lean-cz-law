"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='e548746d5dab6a44204346934ef97869debc315c8c87b2b24583ce7f2f3323b9',moduly=['Zakon134'],vety='Vety134',prehrani='Prehrani134',zneni='2027-01-01')
