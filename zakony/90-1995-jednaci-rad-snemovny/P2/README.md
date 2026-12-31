<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 3 z 157 ustanovení.** K výpočtu a významu patří N1.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| příloha č. 2 čl. 5 bod 5 | počet míst a členové klubů → rozdělení | 1 287 | 0 |
| § 70 odst. 1 až 4 | přítomní a hlasy pro → zda je Sněmovna schopná se usnášet a která většina je splněná | 779 | 0 |
| § 91 odst. 2 | zkrácení a námitka → zda to jde | 126 | 0 |
| § 91 odst. 3 | prodloužení, souhlas navrhovatele, předchozí zkrácení → zda to jde | 240 | 0 |

Celkem 2 432 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 3 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 37 |
| neporovnáno, posuzuje člověk | 117 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 15. 9. 2026. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
