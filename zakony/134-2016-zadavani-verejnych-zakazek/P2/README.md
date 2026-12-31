<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 11 z 294 ustanovení.** Nález z výpočtu tu není.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 255 odst. 1, 2 a 4 | druh návrhu a cena → kauce a co propadne při zpětvzetí | 613 | 0 |
| § 41 odst. 2 | aukce, předpokládaná hodnota a jistota → zda je v mezi | 600 | 0 |
| § 245 odst. 1 a § 251 odst. 3 | dny doručování námitek → poslední dny lhůt a co zbývá při nečinnosti | 31 | 0 |
| § 251 odst. 2 | den doručení rozhodnutí → poslední den pro návrh | 31 | 0 |

Celkem 1 275 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## V životních situacích

- [zadání veřejné zakázky](../../../situace/zadani-verejne-zakazky/): režim zakázky podle hodnoty (§ 18 odst. 3, § 24 až 27, § 52) a změny závazku (§ 222)

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 11 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 81 |
| neporovnáno, posuzuje člověk | 202 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
