<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 4 z 112 ustanovení.** K výpočtu a významu patří N1.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 44a odst. 6 a 9 | vyplacená dotace a odvod v Kč → odvod po omezení a zda se uloží | 926 | 0 |
| § 44a odst. 10 | odvod v Kč a dny prodlení → penále a zda se vyměří | 934 | 0 |
| § 9 odst. 3 | poslední rozpočet, měsíce a čerpání → zda je v mezi | 600 | 0 |
| § 27 odst. 1 | výdaje a rezerva → zda rezerva stačí | 600 | 0 |
| § 31 odst. 1 a 4 | poslední rozpočet a měsíce provizoria → překročení podle dvou výkladů | 100 | 0 |

Celkem 3 160 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 4 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 17 |
| neporovnáno, posuzuje člověk | 91 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.
- Nález N1 srovnává dva výklady. Který platí, výpočet neříká.

---

[Zpět na hodnocení zákona](../README.md)
