"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='33d5bc3a9286f6350ae2ffbc465738635211df99c5098c93cee40d4244b6a4df',moduly=['Zakon23'],vety='Vety23',prehrani='Prehrani23',zneni='2026-08-29')
