<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**2 řízení jsou zapsaná jako tabulka 16 přechodů, slepá ulička v ní není.** Program prošel 8 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Reklamace a spor

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| vada služby nebo vyúčtování | reklamace | – | nejpozději do 2 měsíců | § 64 odst. 8, § 64 odst. 9 |
| vada služby nebo vyúčtování | **konec:** právo zaniklo | reklamace nepodána včas | – | § 64 odst. 9 |
| reklamace | reklamaci vyhověno | – | do 1 měsíce, se zahraničím do 2 měsíců | § 64 odst. 10 |
| reklamaci vyhověno | **konec:** rozdíl vrácen | – | do 1 měsíce od vyřízení | § 64 odst. 11 |
| reklamace | nevyhověno nebo bez odpovědi | – | do 1 měsíce, se zahraničím do 2 měsíců | § 64 odst. 10, § 129 odst. 3 |
| nevyhověno nebo bez odpovědi | námitka u Úřadu | – | do 1 měsíce | § 129 odst. 3 |
| nevyhověno nebo bez odpovědi | **konec:** právo zaniklo | námitka nepodána včas | – | § 129 odst. 3 |
| námitka u Úřadu | rozhodnutí Úřadu | – | 4 měsíce, ve složitých případech 6 měsíců, u spotřebitele 90 dnů, nebo 180 dnů | § 129 odst. 1 |
| rozhodnutí Úřadu | **konec:** spor rozhodnut | rozklad nepodán | – | § 129 odst. 1 |
| rozhodnutí Úřadu | rozklad | – | – | § 129 odst. 1 |
| rozklad | **konec:** spor rozhodnut | – | stejná lhůta jako v prvním stupni | § 129 odst. 1 |

## Ukončení smlouvy

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| smlouva na dobu určitou | změna podmínek nebo jiný zákonný důvod | – | – | § 63b odst. 7 |
| změna podmínek nebo jiný zákonný důvod | **konec:** bez úhrady | kromě ponechaného dotovaného zařízení | – | § 63b odst. 7 |
| smlouva na dobu určitou | ukončení z jiného důvodu | – | – | § 63b odst. 8 |
| ukončení z jiného důvodu | **konec:** úhrada nejvýš dvacetina zbývajících plateb | skončí brzy po uzavření | do 3 měsíců od uzavření | § 63b odst. 8 |
| ukončení z jiného důvodu | **konec:** bez úhrady | skončí později | – | § 63b odst. 8 |

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 177 lhůt a dob v 69 ustanoveních znění od 3. 12. 2026, u každé i okolní text. Nejčastější: 1 měsíce (21×), 6 měsíců (19×), 2 měsíců (13×), 1 měsíc (10×), 12 měsíců (10×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
