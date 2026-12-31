<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 7 z 346 ustanovení.** Nález z výpočtu tu není.

## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
| příloha č. 1 odst. 1 písm. a) bod 1, příloha č. 2 odst. 1 písm. n) a odst. 2 písm. h) | účel a rozměry stavby u domu → drobná, jednoduchá, nebo podle těchto položek neurčeno | 2 856 | 0 |
| § 196 odst. 1 a 2 | druh stavby a důvod prodloužení → nejdelší lhůta pro rozhodnutí | 6 | 0 |
| § 198 odst. 1 | druh stavby a doba určená úřadem → platnost povolení | 26 | 0 |
| § 198 odst. 1 a 3 | doba na dokončení zahájené stavby | 2 | 0 |
| § 198 odst. 4 | nejdelší jedno prodloužení platnosti | 2 | 0 |

Celkem 2 892 porovnaných případů, rozdílů 0. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

## V životních situacích

- [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/): drobné stavby sítí bez povolení, lhůty pro rozhodnutí, zrychlené řízení a povolení uplynutím lhůty (§ 171, 196, 212 a 212a)

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 7 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 89 |
| neporovnáno, posuzuje člověk | 250 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.
- Z příloh č. 1 až 3 model počítá jen stavbu u domu. Ostatní položky drobných, jednoduchých a vyhrazených staveb porovnané nejsou.
- Co je podkroví, zázemí stavby nebo podnikání, posuzuje člověk.

---

[Zpět na hodnocení zákona](../README.md)
