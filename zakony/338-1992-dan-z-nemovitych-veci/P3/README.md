<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: vede každý průchod řízením k výsledku?

**Žádná slepá ulička, smyčka ani nedosažitelný stav. Model má tři slabá místa:** osvobozenému podílu může přičíst 90 Kč, nepozná chybějící údaj o stáří stavby a lhůty vyhlášek hlavní výpočet sám nekontroluje.

## Nalezené problémy

| Problém | Rozsah | Nález |
| --- | --- | --- |
| Zcela osvobozenému podílu při volbě `separate` model vyměří 90 Kč. § 15 odst. 4 takový podíl z minima vyjímá. | 172 z 15 876 podání | [N5](../README.md#co-upravit-v-modelu) |
| Stavba bez údajů o dokončení a užívání se tváří stejně jako stavba užívaná až po 1. 1. 2027. | 11 z 120 kontrol § 19c | [N8](../README.md#co-upravit-v-modelu) |
| Lhůty vyhlášek, kategorie obce a inflační koeficient mají v modelu vlastní funkce, hlavní výpočet je ale nevolá. | vlastnost modelu | [N10](../README.md#co-upravit-v-modelu) |

Příklad k N5: pozemky mají daň 90 Kč a podíl na stavbě je zcela osvobozený. Model předepíše 180 Kč, podle zákona to má být 90 Kč. Všech 172 případů je v [`odchylky.csv`](odchylky.csv).

## Procesní trasy

Trasa je jeden průchod řízením od začátku do konce. Každý přechod má odkaz na ustanovení, ze kterého plyne.

| Proces | Přechodů | Tras |
| --- | ---: | ---: |
| Poplatník: od 1. ledna po zaplacení daně | 38 | 80 |
| Obec: od záměru po použitelný koeficient | 18 | 9 |
| Stavba: která definice zastavěné plochy platí (§ 19c) | 9 | 5 |
| **Celkem** | **65** | **94** |

## Kontrola modelu na podáních

| Výsledek | Podání |
| --- | ---: |
| Model a zákon dávají totéž | 1 764 |
| Nepřípustnou volbu odmítly obě strany | 13 940 |
| Model přidal 90 Kč (N5) | 172 |
| **Celkem** | **15 876** |

Lhůty a hranice se ověřovaly zvlášť, všechny vyšly shodně: 120 kontrol § 19c, 42 lhůt vyhlášek a opatření, 40 inflačních koeficientů a 44 kategorií obcí.

## Meze

- Proces je přepis § 13a, 15, 16a, 16b a 19c. Navazující kroky podle daňového řádu (opravná a dodatečná přiznání, odvolání, vymáhání) v něm nejsou.
- Zvláštní lhůty podle § 13a jsou jen v procesním popisu, výpočetní model je nemá.

## Soubory

| Soubor | Co v něm je |
|---|---|
| [`prechody.csv`](prechody.csv) | 65 přechodů s podmínkou, lhůtou a oporou v zákoně |
| [`pruchody.csv`](pruchody.csv) | všech 94 tras |
| [`odchylky.csv`](odchylky.csv) | podání, kde model počítá jinak než zákon |
| [`vysledek_procesu.json`](vysledek_procesu.json), [`vysledek_pruchodu.json`](vysledek_pruchodu.json) | souhrnné počty |
| [`proces.py`](proces.py) | vytvoří trasy a hledá slepé uličky |
| [`pruchody.py`](pruchody.py), [`Pruchody.lean`](Pruchody.lean) | porovnají podání s modelem |

---

[Zpět na závěrečnou zprávu](../README.md)
