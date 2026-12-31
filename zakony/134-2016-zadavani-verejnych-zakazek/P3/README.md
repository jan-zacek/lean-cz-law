<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**2 řízení jsou zapsaná jako tabulka 19 přechodů, slepá ulička v ní není.** Program prošel 15 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Obrana dodavatele

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| úkon zadavatele | námitky | – | do 15 dnů | § 242 odst. 1, § 242 odst. 2 |
| úkon zadavatele | **konec:** právo podat námitky zaniklo | lhůta uplynula nebo se dodavatel práva vzdal | – | § 243, § 242 odst. 1 |
| námitky | **konec:** námitkám vyhověno | – | do 15 dnů od doručení | § 245 odst. 1 |
| námitky | námitky odmítnuty | – | do 15 dnů od doručení | § 245 odst. 1, § 245 odst. 2 |
| námitky | zadavatel nerozhodl | – | – | § 245 odst. 5 |
| námitky odmítnuty | návrh Úřadu | – | do 10 dnů od obdržení rozhodnutí | § 251 odst. 2 |
| námitky odmítnuty | **konec:** smlouvu lze uzavřít | návrh nepodán včas | – | § 246 odst. 1 písm. c) |
| zadavatel nerozhodl | návrh Úřadu | – | do 25 dnů ode dne odeslání námitek | § 251 odst. 3 |
| zadavatel nerozhodl | **konec:** návrh by byl opožděný | návrh nepodán včas | – | § 257 písm. e) |
| návrh Úřadu | řízení u Úřadu | kauce složená | kauce ve lhůtě pro návrh, smlouvu nelze uzavřít 60 dnů | § 255 odst. 1, § 246 odst. 1 písm. d) |
| návrh Úřadu | **konec:** řízení zastaveno | kauce nesložená nebo vada návrhu | – | § 257 písm. c) |
| řízení u Úřadu | **konec:** návrh vzat zpět | propadá 35 % kauce, nejméně 30 000 Kč | – | § 255 odst. 4 |
| řízení u Úřadu | **konec:** návrh zamítnut, kauce propadla | – | – | § 255 odst. 3 písm. a) |
| řízení u Úřadu | **konec:** návrhu vyhověno, kauce se vrací | – | do 1 měsíce od právní moci | § 255 odst. 6 |

## Zákaz plnění smlouvy

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| smlouva uzavřená v rozporu se zákonem | návrh na zákaz plnění | – | do 30 dnů od oznámení, nejpozději do 6 měsíců od uzavření | § 254 odst. 3 |
| smlouva uzavřená v rozporu se zákonem | **konec:** návrh už nelze podat | lhůta uplynula | – | § 254 odst. 3 |
| návrh na zákaz plnění | řízení o zákazu plnění | zadavatel poslal dokumentaci, kauce 200 000 Kč | do 10 dnů od doručení návrhu | § 254 odst. 5, § 255 odst. 1 |
| řízení o zákazu plnění | **konec:** řízení zastaveno | závazek už byl splněn | – | § 257 písm. l) |
| řízení o zákazu plnění | **konec:** rozhodnutí o zákazu plnění | – | – | § 254 odst. 1 |

Další průchody jsou v situaci [zadání veřejné zakázky](../../../situace/zadani-verejne-zakazky/).

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 165 lhůt a dob v 78 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 30 dnů (20×), 12 měsíců (12×), 10 dnů (11×), 5 pracovních dnů (11×), 15 dnů (10×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
