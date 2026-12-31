"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
f=lambda n: f'{n:,}'.replace(',',' ')
def v_readme(v): c=v['cisla']; return [f"{f(c['rozdeleni'])} rozdělení, místo přebývalo v {c['prebyva_misto']} z nich a klub neurčil ani jednou"] if not c['z_toho_urci_nejmensi_zbytek'] else ['N1 vyšel z textu jinak']
hlavni(ROOT,otisk='b0cc262500cff0e190fd2080fb7b8b6bc3aa7b4bbee8c2342a602369a72c3693',moduly=['Zakon90'],vety='Vety90',prehrani='Prehrani90',zneni='2026-09-15',v_readme=v_readme)
