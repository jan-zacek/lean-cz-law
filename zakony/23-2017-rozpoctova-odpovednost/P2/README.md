<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 5 z 37 ustanovení.** K výpočtu a významu patří N1, N2.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 13 až 16 | dluh, odečty, HDP a krizový stav → brzda, opatření a povinnost podle § 16 | 2 400 | 0 |
| § 14 | měsíc vyhlášení → začátek opatření | 72 | 0 |

Celkem 2 472 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## V životních situacích

- [hospodaření obce](../../../situace/hospodareni-obce/): dluhový limit a povinné snížení dluhu podle § 17

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 5 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 11 |
| neporovnáno, posuzuje člověk | 21 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 29. 8. 2026. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
