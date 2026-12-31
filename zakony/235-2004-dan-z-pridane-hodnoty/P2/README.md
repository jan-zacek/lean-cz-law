<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 13 z 358 ustanovení.** K výpočtu a významu patří N2, N5, N6, N8.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 6 odst. 1 a 2 | obrat a zda osoba chce být plátcem hned → od kdy je plátcem | 316 | 0 |
| § 37 písm. a), § 47 odst. 1 | sazba a základ → daň | 412 | 0 |
| § 37 písm. b), § 47 odst. 1 | sazba a úplata s daní → daň | 412 | 0 |
| § 46 odst. 1 písm. i) | částka, měsíce po splatnosti, roční souhrn a počet výzev → zda lze opravit základ daně | 816 | 0 |
| § 74b odst. 3 | měsíc splatnosti a zdaňovací období → měsíc, do jehož konce zaplatit | 72 | 0 |
| § 75 odst. 3, § 76 odst. 3 | část a celek → procento zaokrouhlené nahoru | 400 | 0 |
| § 75 odst. 5 | odhad a skutečnost → zda se odpočet opraví | 2 121 | 0 |
| § 76 odst. 3 a 5 | plnění s nárokem a osvobozená → koeficient | 874 | 0 |
| § 78 odst. 3, § 78a, § 78d odst. 2 | druh majetku, daň, změna využití a rok → roční a jednorázová úprava | 500 | 0 |
| § 101h odst. 1 a 2, § 101j | důvod, snížení a vyloučení → pokuta | 16 | 0 |
| § 101b odst. 4 | den úmrtí → rozdíl obou lhůt ve dnech a zda platí podmínka | 911 | 0 |

Celkem 6 850 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 13 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 90 |
| neporovnáno, posuzuje člověk | 255 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.
- S úředními vzory porovnává zákon [`formulare.py`](formulare.py), výsledek po řádcích je v [`formulare.csv`](formulare.csv). Závěr ke každému řádku a zařazení plnění do řádků psal jazykový model podle pokynů. Skript ověřuje citáty a to, že vzorce na řádcích 53 a 63 dávají při tomto zařazení totéž co § 76. Chybu v zařazení by neodhalil.
- Počet porovnaných ustanovení se týká jen modelu, porovnání se vzory v něm není.
- Do modelu vstupuje obrat, sazba i součty plnění jako hotová čísla. Co do nich patří, posuzuje člověk.

---

[Zpět na hodnocení zákona](../README.md)
