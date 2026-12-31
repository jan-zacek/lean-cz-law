"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='be906b86f086def38d1ec8829acf23e9309f98b602c533c33887137d7bfcd95c',moduly=['Zakon127'],vety='Vety127',prehrani='Prehrani127',zneni='2026-12-03')
