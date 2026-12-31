<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 5 z 48 ustanovení.** Nález z výpočtu tu není.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 17a odst. 4 a 5 a § 17b odst. 3 | skupina přestupku, podnikatel, obrat a pokuta → zda je v mezi | 1 518 | 0 |
| § 17a odst. 6 a § 17b odst. 5 | skupina přestupku → promlčení v letech | 3 | 0 |
| § 16g odst. 3 a § 16i odst. 4 a 5 | důvod → za kolik let lze znovu žádat | 3 | 0 |

Celkem 1 524 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## V životních situacích

- [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/): údaje v digitální technické mapě podle § 4b

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 5 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 15 |
| neporovnáno, posuzuje člověk | 28 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
