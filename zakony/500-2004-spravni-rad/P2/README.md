<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 6 z 183 ustanovení.** Nález z výpočtu tu není.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 40 odst. 1 písm. b) a c) | den a počet měsíců → konec lhůty před posunem a po něm | 1 461 | 0 |
| § 71 odst. 3 | zahájení a přidané dny → poslední den pro rozhodnutí | 1 461 | 0 |
| § 83 | oznámení → konec odvolací lhůty, i při vadném poučení | 1 461 | 0 |
| § 83 odst. 2 | oznámení a oprava → konec odvolací lhůty | 1 461 | 0 |
| § 84 odst. 1 | kdy se dozvěděl a kdy bylo oznámeno poslednímu → konec lhůty | 1 461 | 0 |
| § 88 odst. 1 | doručení odvolání → předání spisu | 1 461 | 0 |
| § 96 odst. 1 | zjištění důvodu a právní moc → konec lhůty pro přezkum | 1 461 | 0 |

Celkem 10 227 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 6 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 37 |
| neporovnáno, posuzuje člověk | 140 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 7. 2025. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.
- Kontrolní výpočet bere svátky z textu zákona o státních svátcích, ne z jeho modelu.

---

[Zpět na hodnocení zákona](../README.md)
