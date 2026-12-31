<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**2 řízení jsou zapsaná jako tabulka 11 přechodů, slepá ulička v ní není.** Program prošel 6 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Převod daní

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| daňový příjem určený příjemci | **konec:** převedeno | částka nad 500 Kč | nejméně jednou měsíčně | § 6 odst. 1 |
| daňový příjem určený příjemci | čeká na další měsíc | částka do 500 Kč | – | § 6 odst. 1 |
| čeká na další měsíc | **konec:** převedeno | nejpozději v posledním měsíci roku | – | § 6 odst. 2 |

## Pozastavení převodu daní

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| dluh nesnížen a dál nad 60 % | výjimka nebo dodatečné snížení | snížení by bylo nevýhodné, omezilo by výkon působnosti, nebo přišlo po výzvě | – | § 6a odst. 1 |
| výjimka nebo dodatečné snížení | **konec:** převod se nepozastaví | – | – | § 6a odst. 1 |
| dluh nesnížen a dál nad 60 % | převod pozastaven | 5 % z rozdílu mezi dluhem a mezí | – | § 6a odst. 1, § 6a odst. 3 |
| převod pozastaven | pozastavení zrušeno z moci úřední | dluh klesl do meze | – | § 6b odst. 1 |
| pozastavení zrušeno z moci úřední | **konec:** peníze převedeny | – | do 14 dnů | § 6b odst. 2 |
| převod pozastaven | žádost o zrušení k úhradě dluhu | – | – | § 6c odst. 1 |
| žádost o zrušení k úhradě dluhu | **konec:** pozastavení zrušeno, peníze jdou na dluh | – | lhůtu zákon nestanoví | § 6c odst. 3 |
| žádost o zrušení k úhradě dluhu | **konec:** pozastavení trvá | ministerstvo nevyhoví | lhůtu zákon nestanoví | § 6c odst. 1 |

Další průchody jsou v situaci [hospodaření obce](../../../situace/hospodareni-obce/).

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 6 lhůt a dob v 3 ustanoveních znění od 1. 1. 2028, u každé i okolní text. Nejčastější: 14 dnů (2×), 90 dnů (2×), 1 měsíce (1×), 10 pracovních dnů (1×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
