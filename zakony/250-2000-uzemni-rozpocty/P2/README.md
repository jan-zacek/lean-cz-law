<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 4 z 53 ustanovení.** Nález z výpočtu tu není.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 22 odst. 7 | odvod v Kč → zda se uloží | 309 | 0 |
| § 22 odst. 8 | odvod v Kč a dny prodlení → penále a zda se uloží | 939 | 0 |
| § 22 odst. 13 | rok porušení → poslední rok pro uložení | 41 | 0 |
| § 13 odst. 4 | loňský rozpočet a měsíční výdaje → zda jsou v mezi | 600 | 0 |
| § 10d odst. 1 | výše dotace → zda se smlouva zveřejní | 309 | 0 |
| § 32 odst. 1 | výsledek a objem platů → nejvyšší příděl do fondu odměn | 300 | 0 |

Celkem 2 498 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 4 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 12 |
| neporovnáno, posuzuje člověk | 37 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
