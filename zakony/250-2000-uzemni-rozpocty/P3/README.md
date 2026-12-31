<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**3 řízení jsou zapsaná jako tabulka 30 přechodů, slepá ulička v ní není.** Program prošel 27 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Porušení rozpočtové kázně

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| kontrolní zjištění | výzva k nápravě | méně závažná podmínka, náprava je možná | – | § 22 odst. 6 |
| kontrolní zjištění | výzva k vrácení | náprava není možná | – | § 22 odst. 6 |
| výzva k nápravě | **konec:** kázeň porušena není | příjemce nápravu provedl | – | § 22 odst. 6 |
| výzva k nápravě | řízení o odvodu | příjemce výzvě nevyhověl | – | § 22 odst. 6, § 22 odst. 9 |
| výzva k vrácení | **konec:** kázeň porušena není | příjemce peníze vrátil | – | § 22 odst. 6 |
| výzva k vrácení | řízení o odvodu | příjemce výzvě nevyhověl | – | § 22 odst. 6, § 22 odst. 9 |
| řízení o odvodu | **konec:** odvod se neuloží | odvody u téže dotace do 1 000 Kč | – | § 22 odst. 7 |
| řízení o odvodu | **konec:** odvod už nelze uložit | uplynula lhůta | do 10 let od 1. ledna roku po porušení | § 22 odst. 13 |
| řízení o odvodu | platební výměr | úřad odvod uloží | – | § 22 odst. 9 |
| platební výměr | odvolání | porušitel nesouhlasí | – | § 22 odst. 10 |
| odvolání | **konec:** řízení zastaveno | rozhodnutí je v rozporu s předpisy | – | § 22 odst. 10 |
| odvolání | řízení o odvodu | věc se vrací úřadu | – | § 22 odst. 10 |
| odvolání | pravomocný odvod | odvolání zamítnuto | – | § 22 odst. 10 |
| platební výměr | pravomocný odvod | odvolání nepodáno | – | § 22 odst. 15 |
| pravomocný odvod | žádost o prominutí | důvody hodné zvláštního zřetele | nejpozději do 1 roku od právní moci | § 22 odst. 14, § 22 odst. 15 |
| pravomocný odvod | **konec:** odvod a penále se platí | žádost nepodána | – | § 22 odst. 4, § 22 odst. 8 |
| žádost o prominutí | **konec:** prominuto zcela nebo zčásti | poskytovatel vyhoví | – | § 22 odst. 14 |
| žádost o prominutí | **konec:** odvod a penále se platí | poskytovatel nevyhoví | – | § 22 odst. 4, § 22 odst. 14 |

## Dotace z programu

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| zveřejnění programu | podání žádosti | začala běžet lhůta pro žádosti | nejpozději 30 dnů před jejím počátkem | § 10c odst. 1, § 10c odst. 2 písm. f) |
| podání žádosti | **konec:** žádosti nevyhověno | poskytovatel nevyhoví | – | § 10a odst. 4 |
| podání žádosti | uzavřená smlouva | poskytovatel vyhoví | – | § 10a odst. 3 |
| uzavřená smlouva | **konec:** smlouva zveřejněna | dotace nad 50 000 Kč | do 30 dnů od uzavření, nejméně po dobu 3 let | § 10d odst. 1 |
| uzavřená smlouva | **konec:** smlouva se nezveřejňuje | dotace do 50 000 Kč | – | § 10d odst. 1 |

## Rozpočet

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| návrh rozpočtu zveřejněn | projednání v zastupitelstvu | – | nejméně 15 dnů před projednáváním | § 11 odst. 3 |
| projednání v zastupitelstvu | rozpočet schválen | – | – | § 11 odst. 4 |
| projednání v zastupitelstvu | rozpočtové provizorium | rozpočet neschválen před 1. lednem | – | § 13 odst. 1 |
| rozpočtové provizorium | rozpočet schválen | – | – | § 13 odst. 5 |
| rozpočet schválen | návrh závěrečného účtu zveřejněn | rozpočet zveřejněn, rok skončil, hospodaření přezkoumáno | rozpočet zveřejnit do 30 dnů, závěrečný účet nejméně 15 dnů předem | § 11 odst. 4, § 17 odst. 4, § 17 odst. 6 |
| návrh závěrečného účtu zveřejněn | **konec:** souhlas bez výhrad | – | – | § 17 odst. 7 písm. a) |
| návrh závěrečného účtu zveřejněn | **konec:** souhlas s výhradami a opatření k nápravě | – | – | § 17 odst. 7 písm. b) |

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 36 lhůt a dob v 13 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 30 dnů (15×), 15 dnů (7×), 1 roku (4×), 3 let (3×), 6 měsíců (2×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
