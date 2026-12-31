<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**2 řízení jsou zapsaná jako tabulka 18 přechodů, slepá ulička v ní není.** Program prošel 10 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Autorizace

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| písemná žádost | **konec:** žádost zamítnuta | chybí podmínka nebo poplatek | – | § 16g odst. 2 |
| písemná žádost | zkouška | podmínky splněné, poplatek zaplacený | do 6 měsíců od žádosti | § 16g odst. 2 |
| zkouška | opakovaná zkouška | uchazeč neuspěl | do 6 měsíců od neúspěchu | § 16g odst. 3 |
| opakovaná zkouška | čekání na novou žádost | uchazeč znovu neuspěl nebo nepřišel | po uplynutí 2 let | § 16g odst. 3 |
| čekání na novou žádost | **konec:** nová žádost, postup začíná znovu | uplynuly dva roky | – | § 16g odst. 3 |
| čekání na novou žádost | **konec:** autorizace neudělena | uchazeč novou žádost nepodá | – | § 16g odst. 3 |
| zkouška | slib | uchazeč uspěl | nejpozději do jednoho měsíce | § 16f odst. 5 |
| opakovaná zkouška | slib | uchazeč uspěl | nejpozději do jednoho měsíce | § 16f odst. 5 |
| slib | **konec:** autorizace udělena a zapsána | – | – | § 16f odst. 6, § 16f odst. 7 |

## Zánik a návrat autorizace

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| platná autorizace | **konec:** autorizace zanikla | smrt nebo prohlášení za mrtvého | – | § 16i odst. 1 |
| platná autorizace | pozastavená autorizace | trest, disciplinární opatření nebo vlastní žádost | – | § 16i odst. 6, § 16i odst. 7 |
| pozastavená autorizace | **konec:** autorizace trvá | důvod pozastavení skončil | – | § 16i odst. 6 písm. c) |
| platná autorizace | odejmuto disciplinárně | – | – | § 16i odst. 2 písm. b) |
| platná autorizace | odejmuto pro opakovaný přestupek | další přestupek | do 5 let od právní moci předchozí pokuty | § 16i odst. 2 písm. e), § 17c |
| platná autorizace | odejmuto z jiného důvodu | omezená svéprávnost, nesprávné údaje, vzdání se | – | § 16i odst. 2 |
| odejmuto disciplinárně | **konec:** může žádat znovu | – | po uplynutí tří let | § 16i odst. 4 |
| odejmuto pro opakovaný přestupek | **konec:** může žádat znovu | – | po uplynutí pěti let | § 16i odst. 5 |
| odejmuto z jiného důvodu | **konec:** může žádat znovu | splní-li podmínky, zákon čekání nestanoví | – | § 16f odst. 3 |

Další průchody jsou v situaci [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/).

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 34 lhůt a dob v 19 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 5 let (9×), 30 dnů (5×), 3 let (3×), 6 měsíců (3×), 15 dnů (2×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
