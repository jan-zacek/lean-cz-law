<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: lhůty v zákoně

**155 lhůt a dob v 82 ustanoveních znění od 1. 1. 2027.** Jako proces jsou zapsané jen průchody zrychleným řízením v [situaci výstavba sítí](../../../situace/vystavba-vhcn/P3/), kde kontrola slepou uličku nenašla.

[`lhuty.csv`](lhuty.csv) uvádí u každé lhůty ustanovení, délku, jednotku a okolní text. Nejčastější: 30 dnů (35×), 15 dnů (15×), 10 let (12×), 3 měsíců (10×), 6 let (7×). Soupis skládá [`../P2/pokryti.py`](../P2/pokryti.py).

## Meze

- Soupis neříká, od kdy lhůta běží ani co nastane po jejím uplynutí. To je práce pro tabulku přechodů, která pro celý zákon neexistuje.
- Lhůta zapsaná slovy („do jednoho roku“) v soupisu chybí.


---

[Zpět na hodnocení zákona](../README.md)
