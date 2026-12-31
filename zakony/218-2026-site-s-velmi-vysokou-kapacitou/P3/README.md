<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**1 řízení je zapsané jako tabulka 11 přechodů, slepá ulička v ní není.** Program prošel 9 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Povolení uplynutím lhůty

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| žádost podaná | výzva k odstranění vad | žádost má vady | do 20 pracovních dnů | § 9 odst. 1 |
| žádost podaná | bezvadná žádost | bez vad, nebo úřad výzvu včas nevypravil | – | § 9 odst. 2 |
| výzva k odstranění vad | bezvadná žádost | vady odstraněny | do 20 pracovních dnů od doručení výzvy | § 9 odst. 1, § 10 odst. 1 |
| výzva k odstranění vad | **konec:** řízení zastaveno podle správního řádu | vady trvají, následek je v § 66 správního řádu | – | § 9 odst. 1 |
| bezvadná žádost | **konec:** úřad rozhodl | – | do 60 dnů, prodloužit až o 60 dnů | § 10 |
| bezvadná žádost | záměr povolen uplynutím lhůty | úřad nerozhodl | – | § 11 odst. 1 |
| záměr povolen uplynutím lhůty | osvědčení zveřejněno | – | do 5 pracovních dnů, na desce nejméně 15 dnů | § 11 odst. 2 |
| osvědčení zveřejněno | **konec:** povolení trvá | podnět nepodán, přezkum z moci úřední není přípustný | – | § 11 odst. 3 |
| osvědčení zveřejněno | podnět k přezkumu | – | do 15 dnů od zveřejnění | § 11 odst. 4 |
| podnět k přezkumu | **konec:** povolení trvá | podmínky byly splněny, nebo uplynuly 2 měsíce | 2 měsíců od konce lhůty | § 11 odst. 5 |
| podnět k přezkumu | **konec:** záměr se nepovažuje za povolený, věc se vrací | – | – | § 11 odst. 3 |

K procesu a lhůtám patří N1.

Další průchody jsou v situaci [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/).

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 15 lhůt a dob v 8 ustanoveních znění od 3. 12. 2026, u každé i okolní text. Nejčastější: 1 měsíce (2×), 12 měsíců (2×), 15 dnů (2×), 20 pracovních dnů (2×), 60 dnů (2×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
