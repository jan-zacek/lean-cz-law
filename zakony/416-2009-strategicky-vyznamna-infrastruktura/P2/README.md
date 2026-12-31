<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 3 z 42 ustanovení.** Nález z výpočtu tu není.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 3b odst. 1 a 4 | druh věci a cena podle posudku → kupní cena a platnost posudku | 600 | 0 |
| § 3b odst. 5 | úplata za věcné břemeno | 1 | 0 |
| § 3 odst. 6 | den doručení návrhu a den jednání → první den pro žádost | 600 | 0 |

Celkem 1 201 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## V životních situacích

- [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/): přípolož bez povolení podle § 2i a zdvojený odstavec v § 2n

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 3 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 19 |
| neporovnáno, posuzuje člověk | 20 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
