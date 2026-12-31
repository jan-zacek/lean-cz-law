"""P2 a P3: soupis toho, co se v zákoně dá počítat. Popis je ve společném nastroje/pokryti_zakona.py.
python -X utf8 P2/pokryti.py [výstupní složka]"""
import sys
from pathlib import Path
TU=Path(__file__).resolve().parent; sys.dont_write_bytecode=True; sys.path.insert(0,str(TU.parents[2]/'nastroje'))
import pokryti_zakona
pokryti_zakona.hlavni(TU,sys.argv[1] if len(sys.argv)>1 else None,zneni='2027-01-01')
