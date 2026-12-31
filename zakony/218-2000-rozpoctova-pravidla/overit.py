"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
hlavni(ROOT,otisk='a1ee9060b0f7d7618df2db3e06bd94bf912802f7deb98442cf9225ff209a46a8',moduly=['Zakon218'],vety='Vety218',prehrani='Prehrani218',zneni='2027-01-01',zavislosti=[('250-2000-uzemni-rozpocty/jadro','Zakon250')])
