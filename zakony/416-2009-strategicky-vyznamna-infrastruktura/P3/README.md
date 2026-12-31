<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**2 řízení jsou zapsaná jako tabulka 12 přechodů, slepá ulička v ní není.** Program prošel 8 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Získání pozemku

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| cena podle posudku | návrh smlouvy doručen | posudek platí 3 roky, u stavebních pozemků 1 rok | do 3 let, nebo do 1 roku | § 3b odst. 4, § 3 odst. 2 |
| návrh smlouvy doručen | smlouva uzavřena | – | – | § 3a |
| smlouva uzavřena | **konec:** stavba zahájena | – | do 5 let | § 3a |
| smlouva uzavřena | **konec:** právo na vrácení | stavba nezačala včas | do 5 let | § 3a |
| návrh smlouvy doručen | žádost o vyvlastnění | smlouva nebyla uzavřena, přestože se o ní jednalo | 60 dnů od doručení, jednat nejméně 30 dnů předem | § 3 odst. 6 |
| cena podle posudku | žádost o vyvlastnění | vlastníkovi se nedaří doručit | – | § 3 odst. 4 |
| žádost o vyvlastnění | **konec:** vyvlastněno | stavba musí začít včas | nejvýš 4 roky od právní moci | § 3c |
| žádost o vyvlastnění | **konec:** žaloba proti vyvlastnění | soud může přiznat odkladný účinek | – | § 4 |

## Projekt společného zájmu

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| oznámení projektu | společné jednání | oznámení je úplné | do 30 dnů | § 5b odst. 1 |
| společné jednání | posouzení zralosti | dotčené orgány se vyjádřily, nebo se má za to, že souhlasí | do 15 dnů | § 5b odst. 2 |
| posouzení zralosti | **konec:** projekt je zralý, následuje žádost | – | do 3 měsíců od oznámení | § 5b odst. 3 |
| posouzení zralosti | **konec:** projekt nelze přijmout | – | – | § 5b odst. 3 |

Další průchody jsou v situaci [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/).

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 44 lhůt a dob v 18 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 30 dnů (9×), 60 dnů (7×), 10 dnů (3×), 15 dnů (3×), 12 měsíců (2×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
