"""P5: složí přehledy P0 až P4 a oddíl „Výsledky podle úrovní“ v README zákona. python -X utf8 P5/prehledy.py
Popis je ve společném nastroje/prehledy_zakona.py. Nálezy v README jsou psané ručně, skript je nemění."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.dont_write_bytecode=True; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from prehledy_zakona import hlavni
n=json.loads((ROOT/'P1/novela.json').read_text('utf8'))
hlavni(ROOT,meze={
 'P0':['Úřední formuláře (přiznání, kontrolní hlášení, přihláška k registraci) v archivu nejsou.','Novela č. 215/2026 Sb. je uložená u [svého zákona](../../215-2026-novela-stavebniho-zakona/).'],
 'P1':[f'Promítnutí novel ověřuje [`novela.py`](novela.py): {n["bodu"]} bodů, chyb {n["chyb"]}. Novely míří na {n["zmenenych_ustanoveni"]} ustanovení a jinde se obě znění neliší. Přesné místo vloženého slova skript nehlídá.','Věcnou správnost cíle posoudil u odkazů do jiných paragrafů jazykový model podle výpisu odkazu a začátku cílového textu, ne právník. Odkazy uvnitř téhož paragrafu takto prošlé nejsou.'],
 'P2':['Model se neporovnával s úředním formulářem.','Do modelu vstupuje obrat, sazba i součty plnění jako hotová čísla. Co do nich patří, posuzuje člověk.'],
 'P3':['Vracení daně, skupina, identifikovaná osoba, režim pro malé podniky a režim jednoho správního místa tabulka nemá.','Posun konce lhůty na pracovní den upravuje daňový řád, který v archivu není. Výpočty s ním nepočítají.'],
 'P4':['Že lhůta tří měsíců končí dnem stejného čísla a v kratším měsíci jeho posledním dnem, je předpoklad modelu. Zákon o dani z přidané hodnoty to neříká.']})
