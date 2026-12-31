<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**3 řízení jsou zapsaná jako tabulka 23 přechodů, slepá ulička v ní není.** Program prošel 22 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Žádost a odvolání

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| žádost došla úřadu | zjevně nepřípustná žádost | – | – | § 44 odst. 1, § 45 odst. 3 |
| zjevně nepřípustná žádost | **konec:** řízení zastaveno | – | – | § 45 odst. 3, § 66 odst. 1 písm. b) |
| žádost došla úřadu | výzva k odstranění vad | žádost má vady, řízení lze přerušit | – | § 45 odst. 2, § 64 odst. 1 písm. a) |
| výzva k odstranění vad | **konec:** řízení zastaveno | podstatné vady trvají | – | § 66 odst. 1 písm. c) |
| výzva k odstranění vad | rozhodování | vady odstraněny | – | § 71 odst. 1 |
| žádost došla úřadu | rozhodování | žádost je bez vad | – | § 71 odst. 1 |
| rozhodování | rozhodnutí oznámeno | – | do 30 dnů, k tomu až 30 dnů | § 71 odst. 3 |
| rozhodnutí oznámeno | **konec:** právní moc | odvolání nepodáno nebo se ho účastník vzdal | – | § 73 odst. 1, § 81 odst. 2 |
| rozhodnutí oznámeno | odvolání | včas | 15 dnů, při vadném poučení nejpozději 90 dnů | § 83 |
| rozhodnutí oznámeno | odvolání opomenutého | rozhodnutí mu nebylo oznámeno | do 30 dnů, nejpozději do 1 roku | § 84 odst. 1 |
| odvolání opomenutého | spis u odvolacího orgánu | – | do 30 dnů | § 88 odst. 1 |
| odvolání | spis u odvolacího orgánu | – | do 30 dnů, u opožděného do 10 dnů | § 88 odst. 1 |
| spis u odvolacího orgánu | **konec:** zrušeno a zastaveno | – | lhůty podle § 71 | § 90 odst. 1 písm. a), § 90 odst. 6 |
| spis u odvolacího orgánu | rozhodování | zrušeno a vráceno | – | § 90 odst. 1 písm. b) |
| spis u odvolacího orgánu | **konec:** rozhodnutí změněno | – | – | § 90 odst. 1 písm. c) |
| spis u odvolacího orgánu | **konec:** odvolání zamítnuto | – | – | § 90 odst. 5 |

## Nečinnost

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| lhůta pro rozhodnutí uplynula | žádost o opatření proti nečinnosti | podá účastník, nebo se úřad dozví sám | – | § 80 odst. 1, § 80 odst. 3 |
| žádost o opatření proti nečinnosti | **konec:** příkaz rozhodnout | – | – | § 80 odst. 4 písm. a) |
| žádost o opatření proti nečinnosti | **konec:** věc převzata | – | – | § 80 odst. 4 písm. b) |
| žádost o opatření proti nečinnosti | **konec:** pověřen jiný úřad | – | – | § 80 odst. 4 písm. c) |
| žádost o opatření proti nečinnosti | **konec:** lhůta prodloužena | – | – | § 80 odst. 4 písm. d) |

## Přezkumné řízení

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| důvod přezkumu zjištěn | **konec:** přezkum zahájen | – | do 2 měsíců od zjištění, nejpozději do 1 roku od právní moci | § 96 odst. 1 |
| důvod přezkumu zjištěn | **konec:** přezkum už zahájit nelze | lhůta uplynula | – | § 96 odst. 1 |

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 60 lhůt a dob v 39 ustanoveních znění od 1. 7. 2025, u každé i okolní text. Nejčastější: 30 dnů (18×), 15 dnů (13×), 10 dnů (5×), 1 roku (4×), 5 dnů (4×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
