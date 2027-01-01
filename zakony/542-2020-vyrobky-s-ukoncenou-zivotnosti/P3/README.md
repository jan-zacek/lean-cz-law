<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**5 řízení je zapsaných jako tabulka 34 přechodů, slepá ulička v ní není.** Program prošel 19 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Zápis do Seznamu výrobců

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| výrobek uvedený na trh | návrh na zápis | výrobce plní povinnosti sám | – | § 21 odst. 1 |
| výrobek uvedený na trh | **konec:** zapsáno kolektivním systémem | všechny výrobky jsou v kolektivním systému | 30 dnů | § 21 odst. 5 |
| návrh na zápis | výzva k doplnění | návrh nemá náležitosti | 15 pracovních dnů | § 22 odst. 2 |
| návrh na zápis | zápis | návrh má všechny náležitosti | 30 dnů | § 22 odst. 1 |
| návrh na zápis | **konec:** rozhodnutí o neprovedení zápisu | chybí pověření zástupce | – | § 22 odst. 3 |
| výzva k doplnění | návrh na zápis | navrhovatel doplní | – | § 22 odst. 2 |
| výzva k doplnění | zápis | navrhovatel nedoplní | – | § 22 odst. 2 |
| zápis | **konec:** oznámení o zápisu | – | 15 dnů | § 22 odst. 1 |

## Kauce

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| výrobek před uvedením na trh | složená kauce | výrobce plní povinnosti sám | – | § 31 odst. 1 |
| složená kauce | žádost o čerpání | výrobce poslal roční zprávu | – | § 32 odst. 2, § 32 odst. 3 |
| žádost o čerpání | **konec:** souhlas s čerpáním, zbytek kauce trvá | zbytek kauce stačí na všechny dosud neodebrané výrobky | – | § 32 odst. 2 |
| žádost o čerpání | **konec:** souhlas neudělen, kauce trvá | zbytek kauce nestačí, souhlas se neudělí | – | § 32 odst. 1 |
| složená kauce | **konec:** převod kolektivnímu systému | výrobce vstoupí do kolektivního systému | – | § 33 odst. 3 |
| složená kauce | **konec:** vrácení výrobci | výrobce skončí a prokáže splnění povinností | – | § 33 odst. 5 |
| složená kauce | **konec:** příjem Státního fondu životního prostředí | výrobce povinnost nesplní ani na výzvu | – | § 33 odst. 4 |
| složená kauce | **konec:** příjem Státního fondu životního prostředí | výrobce zanikne bez nástupce | – | § 33 odst. 6 |

## Oprávnění kolektivního systému

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| žádost o oprávnění | **konec:** zamítnutí | žadatel neprokáže podmínky | 60 dnů | § 37 odst. 1 |
| žádost o oprávnění | platné oprávnění | podmínky jsou splněné | 60 dnů | § 37 odst. 1 |
| platné oprávnění | uložená náprava | ministerstvo zjistí nedostatek | – | § 54 odst. 2, § 54 odst. 4 |
| uložená náprava | platné oprávnění | nedostatek je odstraněný | – | § 54 odst. 2 |
| uložená náprava | řízení o zrušení | náprava se neprovede | – | § 55 odst. 2 |
| platné oprávnění | řízení o zrušení | provozovatel končí a oznámil to předem | 6 měsíců | § 55 odst. 6 |
| řízení o zrušení | zaniklé oprávnění | vyjádření Ministerstva průmyslu a obchodu, nebo marná lhůta | 15 dnů | § 55 odst. 3, § 55 odst. 1 písm. e) |
| zaniklé oprávnění | převedené peníze | – | 180 dnů | § 56 odst. 2 |
| převedené peníze | **konec:** návrh na výmaz | ministerstvo vydá osvědčení | – | § 56 odst. 4 |

## Odstavené vozidlo

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| odstavené vozidlo | zveřejněná výzva | – | – | § 105 odst. 1 |
| zveřejněná výzva | **konec:** vlastník vozidlo odstranil | – | – | § 105 odst. 1 |
| zveřejněná výzva | **konec:** předáno ke sběru vozidel | marná lhůta | 1 měsíce | § 105 odst. 3 |

## Emisní poplatek

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| žádost o zápis vozidla | **konec:** bez poplatku | vozidlo splňuje EURO 3 nebo je osvobozené | – | § 115 odst. 1 |
| žádost o zápis vozidla | **konec:** řízení o zápisu zastaveno | poplatek není zaplacený | – | § 119 odst. 2 |
| žádost o zápis vozidla | zaplacený poplatek | – | – | § 119 odst. 1 |
| zaplacený poplatek | **konec:** zápis vozidla | – | – | § 119 odst. 4 |
| zaplacený poplatek | žádost o zánik povinnosti | vozidlo získá doklad o historické původnosti | 1 roku | § 120 odst. 2 |
| žádost o zánik povinnosti | **konec:** vrácený přeplatek | – | 30 dnů | § 120 odst. 4 |

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 54 lhůt a dob v 34 ustanoveních znění od 1. 7. 2025, u každé i okolní text. Nejčastější: 30 dnů (12×), 6 měsíců (6×), 1 roku (3×), 15 dnů (3×), 180 dnů (3×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.
- Tabulka nemá povolení zařízení ke zpracování, změny zápisu v Seznamu výrobců ani řízení o přestupcích.
- Začátek a konec lhůt podle správního a daňového řádu se nepočítá.

---

[Zpět na hodnocení zákona](../README.md)
