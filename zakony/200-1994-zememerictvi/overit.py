"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='5c406749c5f9272efd3e421c0c1d74f834839e12a0d71c3d08cdcd301cbeee20',moduly=['Zakon200'],vety='Vety200',prehrani='Prehrani200',zneni='2027-01-01')
