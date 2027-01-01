"""P2: srovnání zákona s předpisy EU. python -X utf8 predpisy_eu.py [výstupní složka]. Popis je v nastroje/srovnani_eu.py."""
import sys
from pathlib import Path
TU=Path(__file__).resolve().parent; sys.dont_write_bytecode=True; sys.path.insert(0,str(TU.parents[2]/"nastroje"))
from srovnani_eu import hlavni
hlavni(TU,'2027-01-01')
