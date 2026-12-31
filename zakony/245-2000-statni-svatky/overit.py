"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='c51508e4aa3707b9d00f66a6493d2914becd5605ec07954adc4e70c4fc096baa',moduly=['Zakon245'],vety='Vety245',prehrani='Prehrani245',zneni='2026-05-13')
