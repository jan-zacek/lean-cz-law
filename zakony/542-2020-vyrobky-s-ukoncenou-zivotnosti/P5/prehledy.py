"""P5: složí přehledy P0 až P4 a oddíl „Výsledky podle úrovní“ v README zákona. python -X utf8 P5/prehledy.py
Popis je ve společném nastroje/prehledy_zakona.py. Nálezy v README jsou psané ručně, skript je nemění."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.dont_write_bytecode=True; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from prehledy_zakona import hlavni
e=json.loads((ROOT/'P2/predpisy_eu.json').read_text('utf8'))
hlavni(ROOT,navic=f'| [Srovnání s předpisy EU](P2/predpisy_eu.csv) | {e["radku"]} pravidel proti {e["predpisu"]} předpisům EU, shodných je {e["zavery"]["shoda"]} | N1 až N8, N11 |',meze={
 'P0':['Předpisy EU mají v `zakony/` vlastní složky. Jsou uložené jako text vytažený z úředního HTML, rozhodující je podoba v Úředním věstníku.','Oba soubory `PSP10_tisk_58` jsou návrh, který neplatí. Slouží jen k tomu, aby bylo vidět, co chystaná novela opraví.'],
 'P1':['Nálezy kontrola odkazů sama najít nemohla, vznikly čtením a porovnáním s předpisy EU.','Tři upozornění na číslování příloh jsou označení sloupců, řádků a kódů činností, ne chyby.'],
 'P2':['Srovnání s předpisy EU ověřuje [`predpisy_eu.py`](predpisy_eu.py): slova zákona i předpisu EU musí stát na uvedeném místě. Závěr, zda se shodují, psal jazykový model po přečtení obou textů.','Přestupky rozebírá kontrola přímo z textu § 121 až 126 a porovnává je s modelem oběma směry.'],
 'P3':['Tabulka nemá povolení zařízení ke zpracování, změny zápisu v Seznamu výrobců ani řízení o přestupcích.','Začátek a konec lhůt podle správního a daňového řádu se nepočítá.'],
 'P4':['Věty o předpisech EU mluví jen o číslech a datech přepsaných do modelu, ne o celých předpisech.','Kauce se v modelu porovnává s náklady na dosud neodebrané výrobky. Jak tyto náklady odhadnout, zákon neurčuje.']})
