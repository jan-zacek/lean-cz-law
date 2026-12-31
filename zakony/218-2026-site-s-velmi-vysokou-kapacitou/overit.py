"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Vlastní model zákon nemá, cesta k Leanu je tu kvůli jednotnému volání. Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT)
