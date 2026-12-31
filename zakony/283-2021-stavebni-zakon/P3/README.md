<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**3 řízení jsou zapsaná jako tabulka 23 přechodů, slepá ulička v ní není.** Program prošel 18 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Povolení záměru

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| žádost o povolení | **konec:** žádost odložena | chybí dokumentace | – | § 185 odst. 3 |
| žádost o povolení | výzva k odstranění vad | žádost má vady | do 10 dnů od zahájení | § 185 odst. 2 |
| výzva k odstranění vad | **konec:** řízení zastaveno | vady trvají | – | § 185 odst. 4 |
| výzva k odstranění vad | bezvadná žádost | vady odstraněny, lhůta běží znovu od začátku | – | § 196 odst. 4 |
| žádost o povolení | bezvadná žádost | – | – | § 188 odst. 1 |
| bezvadná žádost | vyrozumění účastníků | – | do 10 dnů | § 188 odst. 1 |
| vyrozumění účastníků | námitky | – | 10 dnů od doručení výzvy, nebo při ústním jednání | § 188 odst. 1, § 190 odst. 1 |
| vyrozumění účastníků | posouzení záměru | námitky nepodány | – | § 193 odst. 1 |
| námitky | posouzení záměru | – | – | § 190 odst. 5, § 193 odst. 1 |
| posouzení záměru | **konec:** záměr povolen | v souladu s požadavky | 30 dnů u jednoduché stavby, jinak 60 dnů, prodloužit lze až o 30 dnů nebo až o 60 dnů | § 197 odst. 1, § 196 odst. 1, § 196 odst. 2 |
| posouzení záměru | **konec:** žádost zamítnuta | v rozporu s požadavky | stejné lhůty | § 196 odst. 1 |

## Kolaudace

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| stavba dokončena | **konec:** užívání po oznámení | kolaudační rozhodnutí není potřeba | – | § 230 odst. 2, § 230 odst. 3 |
| stavba dokončena | žádost o kolaudaci | stavba kolaudaci vyžaduje | – | § 230 odst. 1 |
| žádost o kolaudaci | závěrečná prohlídka | – | do 15 dnů od úplné žádosti | § 234 odst. 1 |
| žádost o kolaudaci | **konec:** kolaudační rozhodnutí | bez prohlídky | do 15 dnů od žádosti | § 235 odst. 4 |
| závěrečná prohlídka | **konec:** kolaudační rozhodnutí | – | 15 dnů od prohlídky | § 235 odst. 1 |
| závěrečná prohlídka | **konec:** užívání nepovoleno | stavba není v souladu s povolením | – | § 235 odst. 1, § 233 odst. 1 |

## Platnost povolení

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| povolení v právní moci | stavba zahájena v době platnosti | – | 2 roky, dopravní a technická infrastruktura 4 roky, nejdéle 7 let | § 198 odst. 1 |
| povolení v právní moci | žádost o prodloužení | podaná před uplynutím | o další 2 roky, u vyhrazených staveb o dalších 5 let | § 198 odst. 4 |
| povolení v právní moci | **konec:** povolení zaniklo | stavba nezačala a žádost nepřišla, nebo stavebník upustil | – | § 198 odst. 1, § 198 odst. 2 |
| žádost o prodloužení | stavba zahájena v době platnosti | prodlouženo | – | § 198 odst. 4 |
| žádost o prodloužení | **konec:** povolení zaniklo | neprodlouženo | – | § 198 odst. 4 |
| stavba zahájena v době platnosti | **konec:** stavba dokončena | – | 10 let od právní moci, u veřejně prospěšných a vyhrazených bez omezení | § 198 odst. 1, § 198 odst. 3 |

Další průchody jsou v situaci [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/).

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 155 lhůt a dob v 82 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 30 dnů (35×), 15 dnů (15×), 10 let (12×), 3 měsíců (10×), 6 let (7×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.
- Řízení o odstranění stavby, změně v užívání, územní plánování a řízení s posouzením vlivů na životní prostředí tabulka neobsahuje.

---

[Zpět na hodnocení zákona](../README.md)
