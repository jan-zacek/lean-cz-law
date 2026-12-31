<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 4 z 6 ustanovení.** Nález z výpočtu tu není.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 1 až 3 | každý den let 2025 až 2050 → den v týdnu, svátek, pracovní den a posun na nejbližší pracovní den | 9 496 | 0 |
| § 2 | rok 1900 až 2199 → datum Velikonoc | 300 | 0 |
| § 4 odst. 1 | měsíc a den → zda je to významný den | 366 | 0 |

Celkem 10 162 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 4 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 0 |
| neporovnáno, posuzuje člověk | 2 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 13. 5. 2026. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.
- Datum Velikonoc zákon neurčuje. Model i kontrola ho počítají pravidlem gregoriánského kalendáře, každý jiným zápisem.

---

[Zpět na hodnocení zákona](../README.md)
