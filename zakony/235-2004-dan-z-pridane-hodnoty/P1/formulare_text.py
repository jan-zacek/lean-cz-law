"""Text úředních vzorů přiznání a kontrolního hlášení z PDF v P0/zdroje. Používají ho P1/formulare.py a P2/formulare.py. Potřebuje PyMuPDF."""
import re
from pathlib import Path
import fitz
Z=Path(__file__).resolve().parents[1]
F={'přiznání':'254_2026_priloha_01_priznani.pdf','kontrolní hlášení':'254_2026_priloha_12_kontrolni_hlaseni.pdf'}
STRANY={k:[re.sub(r'\s+',' ',p.get_text()) for p in fitz.open(Z/'P0/zdroje'/f)] for k,f in F.items()}
CELE={k:re.sub(r'\s+',' ',' '.join(s)) for k,s in STRANY.items()}
