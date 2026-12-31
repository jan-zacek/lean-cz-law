<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 12 z 137 ustanovení.** K výpočtu a významu patří N1, N2.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 88 odst. 2 | počet obyvatel → rozpětí počtu členů zastupitelstva | 318 | 0 |
| § 95 odst. 1 | počet zastupitelů a radních → zda je rada přípustná | 650 | 0 |
| § 62, § 70 odst. 2 a § 90 | všichni členové a hlasy pro → zda je usnesení přijaté | 2 055 | 0 |
| § 60 odst. 2 | všichni členové a žadatelé → zda stačí na svolání zasedání | 2 055 | 0 |
| § 96 odst. 1 | stanovený a skutečný počet radních → zda rada trvá a zda se může usnést | 40 | 0 |
| § 69 odst. 1 a § 71 | počet radních hlavního města → totéž | 12 | 0 |
| § 59 odst. 3 a § 68 odst. 2 a 3 | druh jednání a částka → kdo rozhoduje v hlavním městě | 3 888 | 0 |
| § 89 odst. 2 | druh jednání a částka → kdo rozhoduje v městské části | 3 888 | 0 |

Celkem 12 906 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 12 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 30 |
| neporovnáno, posuzuje člověk | 95 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
