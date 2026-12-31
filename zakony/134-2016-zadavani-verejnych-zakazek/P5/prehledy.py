"""P5: složí přehledy P0 až P4 a oddíl „Výsledky podle úrovní“ v README zákona. python -X utf8 P5/prehledy.py
Popis je ve společném nastroje/prehledy_zakona.py. Nálezy v README jsou psané ručně, skript je nemění."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.dont_write_bytecode=True; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from prehledy_zakona import hlavni
hlavni(ROOT,
       situace=[('zadání veřejné zakázky', 'zadani-verejne-zakazky', 'režim zakázky podle hodnoty (§ 18 odst. 3, § 24 až 27, § 52) a změny závazku (§ 222)')])
