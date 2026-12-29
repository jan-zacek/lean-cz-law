<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam a kombinace: počítá model totéž co zákon a úřední formulář?

**Model počítá daň za výpočtový list přesně jako elektronické přiznání (EPO), ve všech 105 503 přijatých případech. Od doslovného znění zákona se v 730 případech liší výsledná daň**, vždy kvůli zaokrouhlení zvýšení daně za podnikání (§ 11a).

## Nalezené problémy

| Problém | Rozsah | Nález |
| --- | --- | --- |
| Vzor přiznání i EPO zaokrouhlují zvýšení daně zvlášť, zákon až součet. | 1 207 případů | [N3](../README.md#n3-zaokrouhlení-zvýšení-daně-za-podnikání) |
| EPO má na plochu pro zvýšení (ř. 318) jen dvě desetinná místa. Zákon ani vzor to nežádají, model postupuje jako EPO. | 104 případů | [N4](../README.md#co-upravit-v-modelu) |
| Dům s příslušenstvím nebo garáž-budova s garáží-jednotkou projdou na jednom listu, vzor to nedovoluje. | věty v [P4](../P4/) | [N6](../README.md#co-upravit-v-modelu) |
| Zemědělskou jednotku s prostorem pro jiné podnikání model odmítne, zákon pro ni zvýšení zná. | věta v [P4](../P4/) | [N7](../README.md#co-upravit-v-modelu) |
| Nárok na osvobození vyšší než daň model hlásí jako chybu. | 2 478 případů | [N9](../README.md#co-upravit-v-modelu) |

## Jak se porovnávalo

Každý případ spočítal model v Leanu a zvlášť tři výpočty v Pythonu napsané podle textu předpisů: podle zákona, podle vzoru přiznání a podle EPO. Případy jsou náhodné kombinace druhů nemovitostí, výměr, podílů, koeficientů a osvobození. K tomu přibylo všech 768 souběhů místních koeficientů.

| Výsledek | Případů |
| --- | ---: |
| Model, zákon, vzor i EPO dávají totéž | 104 192 |
| Model jako EPO a vzor, zákon jinak | 1 207 |
| Model jako EPO, zákon i vzor jinak | 79 |
| Model jako EPO a zákon, vzor jinak | 25 |
| Odmítl model i kontrolní výpočet: různé sazby na jednom listu | 14 323 |
| Odmítl jen model: osvobození vyšší než daň | 2 478 |
| **Celkem** | **122 304** |

## Jak velké jsou rozdíly proti zákonu

Liší se 1 286 případů. U 556 z nich je jiný jen mezisoučet a výsledná daň vyjde stejně.

| Výsledná daň podle modelu proti zákonu | Případů |
| --- | ---: |
| vyšší o 1 Kč | 315 |
| vyšší o 2 až 5 Kč | 356 |
| vyšší o 6 až 10 Kč | 34 |
| stejná, jiný jen mezisoučet | 556 |
| nižší o 1 až 7 Kč | 25 |

Příklad: list s daní 51 850 Kč podle modelu i vzoru má podle zákona vyjít 51 840 Kč.

## Pokrytí zákona

| Stav | Skupin ustanovení |
| --- | ---: |
| modelováno | 16 |
| vstup | 8 |
| chybí | 4 |
| částečně | 3 |
| mimo výpočet | 1 |

Celou tabulku má [`pokryti.csv`](pokryti.csv). Výběr toho, co model nepokrývá, je v [závěrečné zprávě](../README.md#co-jádro-nepokrývá).

## Meze

- Počty popisují testovací mřížku, ne četnost ve skutečnosti.
- Kontrolní výpočty psal stejný autor (Claude) jako tuto zprávu. Společnou chybu ve výkladu porovnání neodhalí.
- Zaokrouhlení řádku 318 přibylo do výpočtu podle EPO až po prvních neshodách. U 104 dotčených případů proto shoda s EPO není nezávislý důkaz.

## Soubory

| Soubor | Co v něm je |
|---|---|
| [`vysledek.json`](vysledek.json) | počty případů a rozdělení rozdílů |
| [`rozdily_zakon_vzor.csv`](rozdily_zakon_vzor.csv) | 400 ukázek: 200 případů s největším a 200 s nejmenším rozdílem |
| [`pokryti.csv`](pokryti.csv) | co ze zákona model počítá, co je vstup a co chybí |
| [`spocitej.py`](spocitej.py) | orientační výpočet daně z běžných údajů, bez osvobození |
| [`zakon.py`](zakon.py) | výpočet podle zákona, vzoru a EPO |
| [`mrizka.py`](mrizka.py) | vytvoří případy a porovná je |
| [`Davka.lean`](Davka.lean) | pouští model nad souborem případů |

Zápis případu v posledním sloupci ukázek: typ (L pozemek, B budova nebo U jednotka na začátku stavby); kategorie obce 0 až 6; zvýšení o kategorii; místní koeficient obce, katastru, městské části, skupiny a z opatření obecné povahy; přednost při souběhu; podíl (čitatel; jmenovatel); osvobození v haléřích; inflační koeficient. Koeficienty jsou v desetinách, pomlčka znamená, že údaj není.

---

[Zpět na závěrečnou zprávu](../README.md)
