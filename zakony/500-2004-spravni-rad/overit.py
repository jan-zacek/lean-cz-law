"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='8850506ac65392e0dd393305fc6d5b02f070a96cbb6916fccc574cf8f125dcb2',moduly=['Zakon500'],vety='Vety500',prehrani='Prehrani500',zneni='2025-07-01',zavislosti=[('245-2000-statni-svatky/jadro','Zakon245'),('245-2000-statni-svatky/P4','Vety245')])
