"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='d0b76d999598365876b4a192cf907e6bfd8139d75af5068bf9148ba534b90108',moduly=['Zakon250'],vety='Vety250',prehrani='Prehrani250',zneni='2027-01-01')
