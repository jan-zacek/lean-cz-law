<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 24 z 152 ustanovení.** K výpočtu a významu patří N3, N4, N7, N9.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| § 60 písm. a), § 77 písm. i), § 93 písm. c), příloha č. 2 | druh, rok, uvedeno na trh letos a ve třech předchozích letech, odebráno → nejmenší povinná hmotnost a zda je splněna | 750 | 0 |
| nařízení (EU) 2023/1542 čl. 59 odst. 3, příloha XI | rok a uvedeno na trh → cíl a nejmenší povinná hmotnost | 180 | 0 |
| § 65 odst. 1 písm. c) | rok, panely a ostatní elektrozařízení → nejmenší povinná hmotnost | 150 | 0 |
| příloha č. 3 | skupina elektrozařízení → využití a recyklace | 6 | 0 |
| příloha č. 7 | rok → využití a recyklace pneumatik | 10 | 0 |
| § 109 odst. 3 | hmotnost vozidel, využito, recyklováno → splněno | 80 | 0 |
| příloha č. 5, nařízení (EU) 2023/1542 příloha XII část B | rok a složení baterie → účinnost recyklace podle zákona a podle nařízení | 44 | 0 |
| § 72 odst. 1, § 31 odst. 1, směrnice 2012/19/EU čl. 12 odst. 1 | den uvedení panelu na trh → kdo platí | 242 | 0 |
| § 31 odst. 1 | kauce a roční náklady → zda stačí | 80 | 0 |
| § 32 odst. 2 | kauce, čerpaná částka a zbývající náklady → zda lze čerpat | 120 | 0 |
| § 35 odst. 2 písm. e) | forma a kapitál → splněno | 32 | 0 |
| § 35 odst. 2 písm. h) | bod → tuny na společníka | 5 | 0 |
| § 35 odst. 2 písm. c) | podíly společníků → splněno | 9 | 0 |
| § 48 odst. 4 | řada období → zda je chybějící rezerva přípustná | 126 | 0 |
| § 48 odst. 3 | rezerva a náklady → zda je dosažená | 50 | 0 |
| § 65 odst. 2 písm. a), § 85 odst. 2 písm. a) | obyvatelé → místa pro elektrozařízení a baterie | 6 | 0 |
| § 85 odst. 2 písm. d) | kusy a gramy → nárok prodejny | 16 | 0 |
| § 114 až 116 | stupeň EURO, osvobození, dřívější poplatek → Kč | 28 | 0 |
| § 121 až 126 | přestupek → horní hranice pokuty a příslušný úřad | 73 | 0 |
| § 121 až 125 | počet skutkových podstat | 1 | 0 |

Celkem 2 008 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 24 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 33 |
| neporovnáno, posuzuje člověk | 95 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 7. 2025. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.
- Srovnání s předpisy EU ověřuje [`predpisy_eu.py`](predpisy_eu.py): slova zákona i předpisu EU musí stát na uvedeném místě. Závěr, zda se shodují, psal jazykový model po přečtení obou textů.
- Přestupky rozebírá kontrola přímo z textu § 121 až 126 a porovnává je s modelem oběma směry.

---

[Zpět na hodnocení zákona](../README.md)
