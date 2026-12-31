<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**7 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nález se o ně neopírá.

| Věta | Co říká |
| --- | --- |
| `meze_kauce` | Kauce je vždy od 50 000 Kč do 10 000 000 Kč. |
| `kdy_rozhoduje_cena` | Procento z ceny rozhoduje jen mezi 5 miliony a 1 miliardou Kč. |
| `propadne_nejvys_kauce` | Při zpětvzetí nikdy nepropadne víc, než kolik bylo složeno. |
| `nejnizsi_kauce_propadne_60_procent` | Skok, který ze zákona plyne: u nejnižší kauce 50 000 Kč propadne při zpětvzetí 30 000 Kč, tedy 60 %, ne 35 %. |
| `kdy_plati_35_procent` | Sazba 35 % platí teprve od ceny 8 571 429 Kč. Do ní propadá pevných 30 000 Kč. |
| `okno_pri_necinnosti` | Pozorování O3: když zadavatel mlčí, zbývá na návrh 10 dnů bez doby, po kterou se námitky doručovaly. |
| `elektronicky_bez_rozdilu` | Doručí-li se námitky týž den, má mlčením odmítnutý dodavatel stejně času jako ten, komu přišlo rozhodnutí poslední den. |

Věty jsou v [`Vety134.lean`](Vety134.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

Další věty o tomto zákoně jsou v situaci [zadání veřejné zakázky](../../../situace/zadani-verejne-zakazky/P4/).

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
