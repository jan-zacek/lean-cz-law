<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 3 z 214 ustanovení.** Nález z výpočtu tu není.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 118 odst. 26 | skupina přestupku, obrat a pokuta → zda je v mezi | 1 386 | 0 |
| § 63b odst. 1 | sjednané měsíce → zda platí doba určitá | 61 | 0 |
| § 63b odst. 8 | konec do 3 měsíců, zbývající platby a úhrada → zda je v mezi | 1 800 | 0 |
| § 63b odst. 7 | hodnota zařízení a zbývající cena → nejvyšší úhrada | 300 | 0 |
| § 34 odst. 11 | náhrada za den → zda ji zákon dovoluje | 7 | 0 |

Celkem 3 554 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 3 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 72 |
| neporovnáno, posuzuje člověk | 139 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 3. 12. 2026. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
