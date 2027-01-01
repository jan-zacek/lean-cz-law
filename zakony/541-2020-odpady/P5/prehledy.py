"""P5: složí přehledy P0 až P4 a oddíl „Výsledky podle úrovní“ v README zákona. python -X utf8 P5/prehledy.py
Popis je ve společném nastroje/prehledy_zakona.py. Nálezy v README jsou psané ručně, skript je nemění."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.dont_write_bytecode=True; sys.path.insert(0,str(ROOT.parents[1]/'nastroje'))
from prehledy_zakona import hlavni
n,s=(json.loads((ROOT/x).read_text('utf8')) for x in ('P1/novela.json','P2/seznamy.json'))
hlavni(ROOT,navic=f'| [Seznamy odpadů ve vyhlášce](P2/seznamy.csv) | {s["recyklovatelnych"]} recyklovatelných a {s["technologickych"]} technologických odpadů, v obou seznamech je jich {s["v_obou_seznamech"]} | N3 |',meze={
 'P0':['Novela č. 215/2026 Sb. je uložená u [svého zákona](../../215-2026-novela-stavebniho-zakona/).','Nařízení EU jsou uložená jako text vytažený z úředního HTML. Rozhodující je podoba v Úředním věstníku.','Tištěná částka Sbírky z roku 2020 v archivu není, její stažení se nepodařilo.'],
 'P1':[f'Promítnutí novely ověřuje [`novela.py`](novela.py): {n["bodu"]} bodů, chyb {n["chyb"]}. Novela míří na {n["zmenenych_ustanoveni"]} paragrafů a jinde se obě znění neliší. Zákon č. 218/2025 Sb. takto ověřený není, z něj se četl celý článek CXXV a uložené jsou citáty.','Nálezy N8 a N11 kontrola odkazů sama najít nemohla, vznikly čtením.'],
 'P2':['Seznamy odpadů porovnává [`seznamy.py`](seznamy.py) podle katalogových čísel. Zda je konkrétní odpad uložený odděleně, jak technologický odpad vyžaduje, neposuzuje.','Přestupky rozebírá kontrola přímo z textu § 117 až 123 a porovnává je s modelem oběma směry: každá podstata ze zákona je v modelu a model žádnou nemá navíc.','Ve finanční záruce je kurz i částka za náhradní naložení s odpadem vstup. Částky z tabulky č. 1 přílohy č. 8 se zkoušejí jako hodnoty, přiřazení druhu odpadu k řádku tabulky model nemá.'],
 'P3':['Tabulka nemá řízení o přeshraniční přepravě, souhlasy obcí s rozšířenou působností ani změny povolení skládky mezi jejími fázemi.','Začátek a konec lhůt podle správního a daňového řádu se nepočítá, ty předpisy tu nejsou zapojené.'],
 'P4':['Věty o překryvu sazeb mluví o popisech v § 106 čtených doslova. Neříkají, který výklad je správný.','Lhůta tří pracovních dnů se v modelu počítá ode dne po doručení a pět dnů ode dne po odeslání.']})
