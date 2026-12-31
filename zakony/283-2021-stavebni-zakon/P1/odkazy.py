"""P1: stavba textu a odkazy zákona. Popis a vlastní kontrola jsou ve společném nastroje/odkazy_zakona.py.
python -X utf8 P1/odkazy.py [výstupní složka]"""
import sys
from pathlib import Path
TU=Path(__file__).resolve().parent; sys.dont_write_bytecode=True; sys.path.insert(0,str(TU.parents[2]/'nastroje'))
import odkazy_zakona
odkazy_zakona.hlavni(TU,sys.argv[1] if len(sys.argv)>1 else None)
