"""P5: složí přehledy P0 až P4 a oddíl „Výsledky podle úrovní“ v README zákona. python -X utf8 P5/prehledy.py
Popis je ve společném nastroje/prehledy_zakona.py. Nálezy v README jsou psané ručně, skript je nemění."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.dont_write_bytecode=True; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from prehledy_zakona import hlavni
n,f,g=(json.loads((ROOT/x).read_text('utf8')) for x in ('P1/novela.json','P1/formulare.json','P2/formulare.json')); c=lambda x: f'{x:,}'.replace(',',' ')
hlavni(ROOT,meze={
 'P0':['Vzory přiznání a kontrolního hlášení pro rok 2027 jsou uložené jako PDF, protože je e-Sbírka jinak nevydává. Přihláška k registraci v archivu není.','Důvodová zpráva a informace Finanční správy v repozitáři nejsou. Manifest má jen jejich adresu a otisk, kontrola otisků je vynechává.','Novela č. 215/2026 Sb. je uložená u [svého zákona](../../215-2026-novela-stavebniho-zakona/).'],
 'P1':[f'Odkazy na zákon v obou úředních vzorech čte [`formulare.py`](formulare.py): {f["ustanoveni"]} různých ustanovení, {f["bez_cile"]} bez cíle, posouzení je v [`posouzeni_formularu.csv`](posouzeni_formularu.csv). U {f["neovereno"]} odkazů na znění z dřívějších let se cíl neověřoval, znění v archivu není.',f'Promítnutí novel ověřuje [`novela.py`](novela.py): {n["bodu"]} bodů, chyb {n["chyb"]}. Novely míří na {n["zmenenych_ustanoveni"]} ustanovení a jinde se obě znění neliší. Přesné místo vloženého slova skript nehlídá.','Věcnou správnost cíle posoudil u odkazů do jiných paragrafů jazykový model podle výpisu odkazu a začátku cílového textu, ne právník. Odkazy uvnitř téhož paragrafu takto prošlé nejsou.'],
 'P2':[f'S úředními vzory porovnává zákon [`formulare.py`](formulare.py), výsledek po řádcích je v [`formulare.csv`](formulare.csv). Koeficient na řádku 53 se zkoušel v {c(g["koeficient_pripadu"])} případech, rozdílů {g["koeficient_rozdilu"]}. Závěr ke každému řádku psal jazykový model, skript ověřuje jen citáty a výpočet.','Do modelu vstupuje obrat, sazba i součty plnění jako hotová čísla. Co do nich patří, posuzuje člověk.'],
 'P3':['Vracení daně, skupina, identifikovaná osoba, režim pro malé podniky a režim jednoho správního místa tabulka nemá.','Posun konce lhůty na pracovní den upravuje daňový řád, který v archivu není. Výpočty s ním nepočítají.'],
 'P4':['Že lhůta tří měsíců končí dnem stejného čísla a v kratším měsíci jeho posledním dnem, je předpoklad modelu. Zákon o dani z přidané hodnoty to neříká.']})
