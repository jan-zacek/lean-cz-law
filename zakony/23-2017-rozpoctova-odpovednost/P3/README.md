<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**2 řízení jsou zapsaná jako tabulka 11 přechodů, slepá ulička v ní není.** Program prošel 7 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Dluhová brzda

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| vyhlášená výše zadlužení | **konec:** bez opatření | zadlužení po odečtech pod 55 % a dluh do 60 % HDP | – | § 14, § 16 |
| vyhlášená výše zadlužení | opatření podle § 14 | zadlužení aspoň 55 % | – | § 14 |
| vyhlášená výše zadlužení | návrh podle pravidel EU | dluh nad 60 % HDP, zadlužení po odečtech pod 55 % | – | § 16 |
| opatření podle § 14 | **konec:** opatření se neuplatní | nouzový stav, stav ohrožení státu nebo válečný stav | – | § 15 odst. 1 |
| opatření podle § 14 | **konec:** vyrovnané rozpočty | – | – | § 14 |
| návrh podle pravidel EU | **konec:** opatření ke snížení dluhu | – | – | § 16 |

## Dluh obce nebo kraje

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| rozvahový den | **konec:** dluh v mezi | nejvýš 60 % průměru příjmů za 4 roky | – | § 17 odst. 1 |
| rozvahový den | povinnost snížit dluh | dluh nad 60 % průměru příjmů | v následujícím kalendářním roce | § 17 odst. 2 |
| povinnost snížit dluh | **konec:** povinnost splněna | dluh se snížil o předepsanou část | – | § 17 odst. 2 |
| povinnost snížit dluh | pozastavení převodu daní | dluh se nesnížil a je dál nad 60 % | – | § 17 odst. 3 |
| pozastavení převodu daní | **konec:** další postup je v jiném zákoně | – | – | § 17 odst. 3 |

Další průchody jsou v situaci [hospodaření obce](../../../situace/hospodareni-obce/).

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 19 lhůt a dob v 11 ustanoveních znění od 29. 8. 2026, u každé i okolní text. Nejčastější: 2 měsíců (3×), 5 let (2×), 6 let (2×), 6 měsíců (2×), 1 měsíce (1×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
