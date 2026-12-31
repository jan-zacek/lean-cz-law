<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**3 řízení jsou zapsaná jako tabulka 39 přechodů, slepá ulička v ní není.** Program prošel 32 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Registrace plátce

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| překročený obrat | přihláška k registraci | obrat v roce překročí 2 000 000 Kč | 10 pracovních dnů ode dne překročení | § 94 odst. 1, § 6 odst. 1 |
| přihláška k registraci | prověření údajů | přihláška do 30. září, osoba nechce být plátcem hned | – | § 97b odst. 1 |
| přihláška k registraci | plátce | obrat překročí 2 536 500 Kč nebo osoba chce být plátcem hned | – | § 6 odst. 2 |
| přihláška k registraci | plátce | přihláška po 30. září, plátcem od 1. ledna | – | § 6 odst. 1 |
| prověření údajů | rozhodnutí o registraci | podmínky jsou splněné, rozhoduje se od 1. do 31. prosince | 30 dnů na prověření | § 97b odst. 1, § 97b odst. 4 |
| prověření údajů | **konec:** není plátcem | podmínky splněné nejsou | – | § 97b odst. 1 |
| rozhodnutí o registraci | plátce | 1. ledna, nebo dřív, když obrat mezitím překročí vyšší mez | – | § 6 odst. 1, § 97b odst. 5 |
| plátce | rozhodnutí o zrušení na žádost | po roce, obrat loni ani letos nepřesáhl 2 000 000 Kč | – | § 106 odst. 4, § 107b odst. 1 |
| plátce | rozhodnutí o zrušení z moci úřední | například konec činnosti nebo závažné porušení povinností | – | § 106 odst. 1, § 106 odst. 3 |
| rozhodnutí o zrušení na žádost | **konec:** registrace zrušena | den po oznámení, opravný prostředek není | – | § 107b odst. 2, § 107b odst. 3 |
| rozhodnutí o zrušení z moci úřední | **konec:** registrace zrušena | právní moc, odvolání má odkladný účinek | – | § 106 odst. 7, § 106 odst. 8 |

## Kontrolní hlášení

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| povinnost podat hlášení | podané hlášení | včas | 25 dnů po skončení měsíce u právnické osoby | § 101c, § 101e odst. 1 |
| povinnost podat hlášení | pokuta ze zákona | pozdě, ale bez výzvy: 1 000 Kč | – | § 101h odst. 1 |
| povinnost podat hlášení | výzva k podání | hlášení chybí | – | § 101g odst. 1 |
| výzva k podání | **konec:** bez pokuty | povinnost nevznikla a plátce to sdělí | 5 dnů od oznámení výzvy | § 101g odst. 1, § 101h odst. 1 |
| výzva k podání | pokuta ze zákona | podá v náhradní lhůtě 10 000 Kč, nepodá 50 000 Kč | 5 dnů od oznámení výzvy | § 101g odst. 1, § 101h odst. 1 |
| podané hlášení | **konec:** bez pokuty | úřad nemá pochybnosti | – | § 101g odst. 2 |
| podané hlášení | výzva k opravě údajů | pochybnosti o správnosti nebo úplnosti | – | § 101g odst. 2 |
| výzva k opravě údajů | **konec:** bez pokuty | plátce odpoví následným hlášením | 17 dnů od dodání do datové schránky, jinak 5 pracovních dnů | § 101g odst. 3 |
| výzva k opravě údajů | pokuta ze zákona | plátce neodpoví: 30 000 Kč | – | § 101h odst. 1 |
| pokuta ze zákona | **konec:** bez pokuty | první prodlení v roce podle písmene a) nebo b) | – | § 101j |
| pokuta ze zákona | **konec:** povinnost zanikla | platební výměr nebyl vydán včas | 6 měsíců ode dne porušení | § 101i odst. 3 |
| pokuta ze zákona | platební výměr | úřad o povinnosti platit rozhodne | – | § 101h odst. 5 |
| platební výměr | **konec:** pokuta zaplacena | právní moc výměru | 15 dnů od právní moci | § 101h odst. 6 |
| platební výměr | žádost o prominutí | pokuta podle písmene b) až d) | 3 měsíců od právní moci výměru | § 101k odst. 1, § 101k odst. 3 |
| žádost o prominutí | **konec:** pokuta prominuta | zcela nebo zčásti, důvod lze ospravedlnit | – | § 101k odst. 2 |
| žádost o prominutí | **konec:** pokuta zaplacena | žádosti se nevyhoví | – | § 101k odst. 2, § 101k odst. 4 |

## Nespolehlivý plátce

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| závažné porušení povinností | rozhodnutí o nespolehlivosti | registraci z tohoto důvodu zrušit nelze | – | § 106a odst. 1 |
| závažné porušení povinností | nespolehlivá osoba | registrace se zruší z moci úřední | – | § 106aa odst. 4 |
| rozhodnutí o nespolehlivosti | odvolání | plátce se odvolá | 15 dnů ode dne doručení | § 106a odst. 2 |
| rozhodnutí o nespolehlivosti | nespolehlivý plátce | plátce se neodvolá | 15 dnů ode dne doručení | § 106a odst. 2, § 106ac odst. 4 |
| odvolání | **konec:** plátce zůstává spolehlivý | odvolání uspěje | – | § 106a odst. 2 |
| odvolání | nespolehlivý plátce | odvolání neuspěje | – | § 106a odst. 2, § 106ac odst. 4 |
| nespolehlivý plátce | žádost o nápravu | rok od právní moci posledního rozhodnutí | 1 roku od právní moci | § 106ac odst. 1 |
| nespolehlivá osoba | žádost o nápravu | rok od právní moci posledního rozhodnutí | 1 roku od právní moci | § 106ac odst. 1 |
| žádost o nápravu | **konec:** už není nespolehlivý | rok bez závažného porušení | 1 roku | § 106ac odst. 3 |
| žádost o nápravu | zamítnutí žádosti | porušení pokračovalo | – | § 106ac odst. 1 |
| zamítnutí žádosti | opakovaná žádost | další rok od právní moci zamítnutí | 1 roku od právní moci | § 106ac odst. 1 |
| opakovaná žádost | **konec:** už není nespolehlivý | rok bez závažného porušení | 1 roku | § 106ac odst. 3 |

K procesu a lhůtám patří N3, N4.

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 136 lhůt a dob v 78 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 15 dnů (17×), 30 dnů (14×), 10 dnů (10×), 3 let (10×), 25 dnů (9×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.
- Vracení daně, skupina, identifikovaná osoba, režim pro malé podniky a režim jednoho správního místa tabulka nemá.
- Posun konce lhůty na pracovní den upravuje daňový řád, který v archivu není. Výpočty s ním nepočítají.

---

[Zpět na hodnocení zákona](../README.md)
