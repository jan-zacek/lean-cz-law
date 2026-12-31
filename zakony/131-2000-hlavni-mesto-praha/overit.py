"""Spustí všechny kontroly zákona. python -X utf8 overit.py <lean> <prázdná složka> [--ulozit]
Co se kontroluje, popisuje společný skript nastroje/overit_zakon.py. README je psané ručně, čísla v něm hlídá funkce v_readme."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from overit_zakon import hlavni
f=lambda n: f'{n:,}'.replace(',',' ')
def v_readme(v):
    c=v['cisla']
    if c['rada_trva_a_neusnese_se']!=[6,8] or c['zbytkove_castky_u_dvojic']!=['ucast:2500000000']: return ['nálezy N1 a N2 vyšly z textu jinak']
    return [f"{v['vet']} vět",f"{f(v['porovnanych_radku'])} výsledků",f"{c['hranic']} různých částek",f"{c['jednani']} druhů jednání",f"aspoň {c['nejmensi_zmc_pro_devet']} členů"]
hlavni(ROOT,otisk='20c77113bf2cc3b8a8f828669c5a0a08a510ba412b0bae0f532d4863ed120198',moduly=['HlavniMestoPraha/Organy','HlavniMestoPraha/Rozhodovani','HlavniMestoPraha'],vety='VetyPraha',prehrani='PrehraniPraha',zneni='2027-01-01',v_readme=v_readme)
